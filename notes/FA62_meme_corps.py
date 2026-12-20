# Controle : deux points globaux S, S' de la meme courbe E_n partagent la fonction locale gamma.
# Si m0.S = eps * m0'.S' modulo p (eps = +-1), alors m*(m0).e(S) = eps * m'*(m0').e(S') modulo p,
# ou m* est la position (modulo p) du vrai accord dans la classe et e le quotient de Fermat elliptique.
import sys
from math import isqrt
def add(P, Q, n2, M, p):
    x1, y1 = P; x2, y2 = Q
    s = (y1 + y2) % M
    if s % p: l = (x1*x1 + x1*x2 + x2*x2 - n2) * pow(s, -1, M) % M
    else:
        t = (x2 - x1) % M
        if t % p == 0: raise ZeroDivisionError
        l = (y2 - y1) * pow(t, -1, M) % M
    x3 = (l*l - x1 - x2) % M
    return (x3, (l*(x1 - x3) - y1) % M)
def avance(P, mcur, total, T, n2, M, p, N):
    while total:
        a = min(N - 1, total)
        if (mcur + a) % N == 0: a -= 1
        P = add(P, T[a], n2, M, p); mcur += a; total -= a
    return P
def lucasU(k, z, M):
    u0, u1 = 0, 1
    for b in bin(k)[2:]:
        u0, u1 = u0 * (2*u1 - z*u0) % M, (u1*u1 - u0*u0) % M
        if b == '1': u0, u1 = u1, (z*u1 - u0) % M
    return u0
def rang(z, p):
    u0, u1, k = 0, 1, 1
    while u1 % p: u0, u1, k = u1, (z*u1 - u0) % p, k + 1
    return k
def racine(a, p, M, r0=None):
    r = r0 if r0 is not None else next(t for t in range(1, p) if (t*t - a) % p == 0)
    return (r - (r*r - a) * pow(2*r, -1, M)) % M
def donnees(c, d, n, D, p):
    # renvoie e(S) et le dictionnaire {point modulo p : m* . e(S)} sur les classes non degenerees
    M = p*p; n2 = n*n % M
    u = isqrt((c*c - 2*d*d)//7); w = isqrt((c*c - d*d)//D)
    S = (n*(c*c - d*d) * pow(d*d, -1, M) % M, n*n*u*c*w * pow(d**3, -1, M) % M)
    # ordre de S modulo p, table des multiples modulo p^2
    T = [None, S]; N = None
    while True:
        try: T.append(add(T[-1], S, n2, M, p))
        except ZeroDivisionError: N = len(T); break
    if N < 5: return None
    Pi = N if N % 2 == 0 else 2*N
    L = 1 + sum(1 + (0 if (x**3 - n*n*x) % p == 0 else (1 if pow((x**3 - n*n*x) % p, (p - 1)//2, p) == 1 else -1)) for x in range(p))
    if L % p == 0 or L % N: return None
    B = avance(S, 1, L - 2, T, n2, M, p, N)            # (L-1).S = -S modulo p
    t = (B[0] - S[0]) * pow((B[1] - S[1]) % M, -1, M) % M
    assert t % p == 0
    e = (t // p) * pow(L, -1, p) % p
    if e == 0: return None
    out = {}
    for m0 in range(1, Pi, 2):
        if m0 % N == 0: continue
        P0 = T[m0] if m0 < N else avance(S, 1, m0 - 1, T, n2, M, p, N)
        s0 = (P0[0] * pow(n, -1, M) + 1) % M
        if P0[1] % p == 0 or s0 % p == 0: continue
        rho0 = racine(s0, p, M); z0 = 2 * pow(rho0, -1, M) % M
        r = rang(z0 % p, p)
        if r <= 2: continue
        P1 = avance(P0, m0, Pi, T, n2, M, p, N)
        s1 = (P1[0] * pow(n, -1, M) + 1) % M
        z1 = 2 * pow(racine(s1, p, M, rho0 % p), -1, M) % M
        a0 = lucasU(r, z0, M) // p; pente = (lucasU(r, z1, M) // p - a0) % p
        if pente == 0: continue
        ms = (m0 + Pi * (-a0 * pow(pente, -1, p))) % p
        out[(P0[0] % p, P0[1] % p)] = (ms * e % p, ms)
    return out
tot = ok = npr = tem = 0
(c1, d1), (c2, d2), D = (13, 9), (19, 3), 22; n = 7*D
for p in [q for q in range(11, 400) if all(q % r for r in range(2, isqrt(q) + 1))]:
    if (2*n*c1*d1*c2*d2*5*23) % p == 0: continue
    A = donnees(c1, d1, n, D, p); B = donnees(c2, d2, n, D, p)
    if A is None or B is None: continue
    npr += 1
    for (x, y), g in A.items():
        if (x, y) in B: tot += 1; ok += g[0] == B[(x, y)][0]; tem += g[1] == B[(x, y)][1]
        elif (x, (-y) % p) in B: tot += 1; ok += (g[0] + B[(x, (-y) % p)][0]) % p == 0; tem += (g[1] + B[(x, (-y) % p)][1]) % p == 0
print(f"corps Q(sqrt(-22)), S(13,9) et S(19,3), {npr} premiers < 400 : {ok} egalites sur {tot} coincidences de classes")
print(f"temoin (meme comparaison sans le facteur e) : {tem} egalites sur {tot}")
print("CONTROLE_MEME_CORPS_OK" if tot and ok == tot else "CONTROLE_MEME_CORPS_ECHEC")
