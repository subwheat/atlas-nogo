# Phases du premier terme (voir PARIS_PHASES.md). Usage : python3 phases.py H departs_H.csv sortie.npy [pas]
import sys, csv
from math import isqrt
from multiprocessing import Pool
import numpy as np

def add(P, Q, n2, M, p):
    # addition affine sur y^2 = x^3 - n2 x modulo M (= p ou p^2) ; None si le resultat est a l'infini modulo p
    x1, y1 = P; x2, y2 = Q
    s = (y1 + y2) % M
    if s % p:
        l = (x1*x1 + x1*x2 + x2*x2 - n2) * pow(s, -1, M) % M
    else:
        t = (x2 - x1) % M
        if t % p == 0: return None
        l = (y2 - y1) * pow(t, -1, M) % M
    x3 = (l*l - x1 - x2) % M
    return (x3, (l*(x1 - x3) - y1) % M)

def mult(k, S, n2, M, p):
    # k.S par doublements ; None si un intermediaire (ou le resultat) est a l'infini modulo p
    R = S
    for b in bin(k)[3:]:
        R = add(R, R, n2, M, p)
        if R is None: return None
        if b == '1':
            R = add(R, S, n2, M, p)
            if R is None: return None
    return R

def mult_sur(k, S, n2, M, p):
    # k.S (suppose affine modulo p) en evitant les intermediaires a l'infini
    R = mult(k, S, n2, M, p)
    j = 1
    while R is None and j < 60:
        A = mult(k // 2 - j, S, n2, M, p); B = mult(k - (k // 2 - j), S, n2, M, p)
        if A is not None and B is not None: R = add(A, B, n2, M, p)
        j += 1
    return R

def lucasU(k, z, M):
    # (U_k, U_{k+1}) pour P = z, Q = 1, modulo M
    u0, u1 = 0, 1
    for b in bin(k)[2:]:
        u0, u1 = u0 * (2*u1 - z*u0) % M, (u1*u1 - u0*u0) % M
        if b == '1': u0, u1 = u1, (z*u1 - u0) % M
    return u0

def facteurs(m):
    fs = []; f = 2
    while f*f <= m:
        if m % f == 0:
            fs.append(f)
            while m % f == 0: m //= f
        f += 1
    if m > 1: fs.append(m)
    return fs

def sqfree(m):
    s, f = 1, 2
    while f*f <= m:
        e = 0
        while m % f == 0: m //= f; e += 1
        if e % 2: s *= f
        f += 1
    return s * m

def travail(arg):
    p, DEPS = arg
    M = p*p; out = []; deg = 0
    if p % 4 == 3: cands = [p + 1]
    else:
        a = next(a for a in range(1, isqrt(p) + 1) if isqrt(p - a*a)**2 == p - a*a); b = isqrt(p - a*a)
        cands = [p + 1 - 2*a, p + 1 + 2*a, p + 1 - 2*b, p + 1 + 2*b]
    fc = {L: facteurs(L) for L in cands}; fpm = {p - 1: facteurs(p - 1), p + 1: facteurs(p + 1)}
    for idx, (c, d, u, w, n) in enumerate(DEPS):
        if (2*n*c*d*u*w) % p == 0: continue
        z0 = 2*d * pow(c, -1, M) % M; zp = z0 % p
        k = p - 1 if pow((zp*zp - 4) % p, (p - 1)//2, p) == 1 else p + 1
        r = k
        for q in fpm[k]:
            while r % q == 0 and lucasU(r // q, zp, p) == 0: r //= q
        if r < 5: continue
        n2 = n*n % M; x = c*c - d*d
        S = (n*x * pow(d*d, -1, M) % M, n*n*u*c*w * pow(d**3, -1, M) % M)
        Sp = (S[0] % p, S[1] % p); n2p = n2 % p
        N = 0
        for L in cands:
            A = mult(L - 1, Sp, n2p, p, p)
            if A is not None and A[0] == Sp[0] and (A[1] + Sp[1]) % p == 0:
                N = L
                for q in fc[L]:
                    while N % q == 0:
                        B = mult(N // q - 1, Sp, n2p, p, p) if N // q > 1 else None
                        if N // q > 1 and B is not None and B[0] == Sp[0] and (B[1] + Sp[1]) % p == 0: N //= q
                        else: break
                break
        if N < 5: deg += 1; continue
        Pi = N if N % 2 == 0 else 2*N
        P1 = mult_sur(1 + Pi, S, n2, M, p)
        if P1 is None or P1[0] % p != Sp[0] or P1[1] % p != Sp[1]: deg += 1; continue
        s1 = (P1[0] * pow(n, -1, M) + 1) % M
        rho = c * pow(d, -1, M) % M
        rho = (rho - (rho*rho - s1) * pow(2*rho, -1, M)) % M
        z1 = 2 * pow(rho, -1, M) % M
        U0 = lucasU(r, z0, M); U1 = lucasU(r, z1, M)
        assert U0 % p == 0 and U1 % p == 0
        a0 = U0 // p; pente = (U1 // p - a0) % p
        if pente == 0: deg += 1; continue
        out.append((idx, p, r, (-a0 * pow(pente, -1, p)) % p, Pi))
    return out, deg

if __name__ == '__main__':
    H = int(sys.argv[1]); pas = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    DEPS = []
    for row in csv.DictReader(open(sys.argv[2])):
        c, d = int(row['c']), int(row['d'])
        u = isqrt((c*c - 2*d*d)//7); D = sqfree(c*c - d*d); w = isqrt((c*c - d*d)//D)
        DEPS.append((c, d, u, w, 7*D))
    crible = bytearray([1]) * (H + 1); crible[0:2] = b'\0\0'
    for i in range(2, isqrt(H) + 1):
        if crible[i]: crible[i*i::i] = bytearray(len(crible[i*i::i]))
    P = [q for q in range(H//8 + 1, H + 1) if crible[q]][::pas]
    with Pool(4) as pool: res = pool.map(travail, [(q, DEPS) for q in P], chunksize=8)
    rows = [t for o, _ in res for t in o]; deg = sum(g for _, g in res)
    np.save(sys.argv[3], np.array(rows, dtype=np.int64))
    print(f"H = {H} : {len(DEPS)} departs, {len(P)} premiers, {len(rows)} essais, {deg} cas degeneres ecartes")
