# Controle de l'enonce "un sur p le long du futur d'un corps".
# Corps du depart (c0, d0) ; E : y^2 = x^3 - n^2 x, n = 7D ; S = point du depart.
# Futurs = multiples impairs m.S. Pour p premier (bonne reduction), Pi = plus petit entier pair avec Pi.S = O mod p.
# Classe m0 (impair, < Pi) : les futurs m = m0 + Pi*i, i = 0..p-1, ont le meme etat modulo p (meme rang).
# Enonce : dans chaque classe non degeneree, exactement un i donne un vrai accord (p^2 | U_rang).
# Arithmetique elliptique affine modulo p^2, independante de la preuve (pas de groupe formel).
import sys
from math import isqrt
class Infini(Exception): pass
def add(P, Q, n2, M, p):
    x1, y1 = P; x2, y2 = Q
    s = (y1 + y2) % M
    if s % p:
        l = (x1*x1 + x1*x2 + x2*x2 - n2) * pow(s, -1, M) % M
    else:
        t = (x2 - x1) % M
        if t % p == 0: raise Infini()
        l = (y2 - y1) * pow(t, -1, M) % M
    x3 = (l*l - x1 - x2) % M
    return (x3, (l*(x1 - x3) - y1) % M)
def table(S, n2, M, p, N):
    T = [None, S]
    for k in range(2, N): T.append(add(T[-1], S, n2, M, p))     # k.S affine pour 0 < k < N
    return T
def avance(P, mcur, total, T, n2, M, p, N):
    # ajoute total.S a P = mcur.S par morceaux a.S (0 < a < N) sans jamais passer par l'infini modulo p
    while total:
        a = min(N - 1, total)
        if (mcur + a) % N == 0: a -= 1
        P = add(P, T[a], n2, M, p); mcur += a; total -= a
    return P
def ordre(S, n2, p):
    P = (S[0] % p, S[1] % p); k = 1; Sp = P
    while True:
        try: P = add(P, Sp, n2, p, p)
        except Infini: return k + 1
        k += 1
def racine(a, p, M):
    a0 = a % p
    r = next(t for t in range(1, p) if t*t % p == a0)
    return (r - (r*r - a) * pow(2*r, -1, M)) % M
def lucasU(k, z, M):
    # U_k(z, 1) modulo M par puissance de matrice
    a, b, c, d = 1, 0, 0, 1
    e, f, g, h = z % M, M - 1, 1, 0
    while k:
        if k & 1: a, b, c, d = (a*e + b*g) % M, (a*f + b*h) % M, (c*e + d*g) % M, (c*f + d*h) % M
        e, f, g, h = (e*e + f*g) % M, (e*f + f*h) % M, (g*e + h*g) % M, (g*f + h*h) % M
        k >>= 1
    return c
def rang(z, p):
    u0, u1, k = 0, 1, 1
    while u1 % p: u0, u1, k = u1, (z*u1 - u0) % p, k + 1
    return k
def premiers(a, b):
    return [q for q in range(a, b) if all(q % r for r in range(2, isqrt(q) + 1))]
c0, d0, pmin, pmax = map(int, sys.argv[1:5])
u0 = isqrt((c0*c0 - 2*d0*d0)//7); x = c0*c0 - d0*d0
D, m_, f = 1, x, 2
while f*f <= m_:
    e = 0
    while m_ % f == 0: m_ //= f; e += 1
    if e % 2: D *= f
    f += 1
D *= m_; w0 = isqrt(x // D); n = 7*D
tot = bon = deg = 0; pires = []; npr = 0
from collections import Counter
tem = Counter()
for p in premiers(pmin, pmax):
    if (2*n*d0*c0*u0*w0) % p == 0: continue
    M = p*p; n2 = n*n % M
    S = (n*x * pow(d0*d0, -1, M) % M, n*n*u0*c0*w0 * pow(d0**3, -1, M) % M)
    assert (S[1]*S[1] - S[0]**3 + n2*S[0]) % M == 0
    N = ordre(S, n2, p); Pi = N if N % 2 == 0 else 2*N
    if N < 5: continue
    T = table(S, n2, M, p, N); npr += 1
    for m0 in range(1, Pi, 2):
        if m0 % N == 0: continue           # m0.S a l'infini modulo p : pas un depart modulo p
        P0 = T[m0] if m0 < N else avance(T[1], 1, m0 - 1, T, n2, M, p, N)
        s0 = (P0[0] * pow(n, -1, M) + 1) % M
        if P0[1] % p == 0 or s0 % p == 0: deg += 1; continue      # point critique de la trace, ou p | c
        z0 = 2 * pow(racine(s0, p, M), -1, M) % M
        r = rang(z0 % p, p)
        if r <= 2: deg += 1; continue
        vrais = 0; xs = set(); P = P0
        for i in range(p):
            if i: P = avance(P, m0 + Pi*(i - 1), Pi, T, n2, M, p, N)
            assert (P[1]*P[1] - P[0]**3 + n2*P[0]) % M == 0 and P[0] % p == P0[0] % p
            xs.add(P[0])
            s = (P[0] * pow(n, -1, M) + 1) % M
            z = 2 * pow(racine(s, p, M), -1, M) % M
            vrais += lucasU(r, z, M) == 0
        if len(xs) < p: deg += 1; continue                         # Pi.S nul modulo p^2 (cas Wieferich elliptique)
        tot += 1; bon += vrais == 1
        # temoin : p futurs pris hors classe (pas Pi + 2), chacun lu a son propre rang
        P = P0; m = m0; vt = 0
        for i in range(1, p):
            pas = Pi + 2
            while (m + pas) % N == 0: pas += Pi + 2
            P = avance(P, m, pas, T, n2, M, p, N); m += pas
            s = (P[0] * pow(n, -1, M) + 1) % M
            if P[1] % p == 0 or s % p == 0: continue
            z = 2 * pow(racine(s, p, M), -1, M) % M
            rr = rang(z % p, p)
            if rr > 2: vt += lucasU(rr, z, M) == 0
        tem[vt] += 1
        if vrais != 1: pires.append((p, m0, r, vrais))
print(f"depart ({c0},{d0}), D = {D}, n = {n}, premiers de [{pmin},{pmax}) : {tot} classes testees, {bon} avec exactement un vrai accord sur p futurs, {deg} classes degenerees ecartees")
print(f"  {npr} premiers ; temoin hors classe, nombre de vrais accords sur p futurs :", dict(sorted(tem.items())))
if pires: print("  exceptions (p, m0, rang, vrais) :", pires[:10])
print("CONTROLE_UN_SUR_P_OK" if tot and bon == tot else "CONTROLE_UN_SUR_P_ECHEC")
