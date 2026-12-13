#!/usr/bin/env python3
# PF2 - controles algebriques avant scellement (bibliotheque standard seule).
# Aucun test de hit, aucune paire comptee : identites et inegalite sur des triplets quelconques.
#   C1  les trois enfants sont des triplets primitifs ; un seul est divise par 4 ;
#       rad(enfant_i) = R * r_i / kappa_i ; somme = s_i / kappa_i^2
#   C2  max_i q(enfant_i) >= (2 ln c - 2 ln 2) / (ln R + ln(R_P)/3 - ln 2)
#   C3  la reconstruction inverse retrouve le parent depuis chacun de ses trois enfants
#   C4  b-a, 2a+b, a+2b premiers entre eux deux a deux quand 3 ne divise pas b-a
# Domaine A : tous les triplets primitifs a < b, c = a + b <= 1000, 3 ne divisant pas b - a.
# Domaine B : 300 triplets tires au hasard, 10^6 < c < 5*10^8 (graine 20261214).
import math, random, sys
from math import gcd, isqrt, log

def enfants(a, b):
    """Les trois enfants de (a, b, a+b) : tente, construction 2, construction 4 (de Weger).
    Rend [(x, y, z, kappa)] avec x < y, x + y = z, kappa = 2 si divise par 4."""
    c = a + b
    out = []
    for sq, prod, s in (((b - a) ** 2, 4 * a * b, c * c),
                        (b * b, 4 * a * c, (2 * a + b) ** 2),
                        (a * a, 4 * b * c, (a + 2 * b) ** 2)):
        g = gcd(sq, prod)
        assert g in (1, 4), (a, b, g)
        x, y, z = sq // g, prod // g, s // g
        out.append((min(x, y), max(x, y), z, 2 if g == 4 else 1))
    return out

def parents(A, B, C):
    """Tous les (a, b), 0 < a < b, pgcd 1, dont un enfant vaut (A, B, C)."""
    res = set()
    w = isqrt(C)
    if w * w != C:
        return res
    for leg in (A, B):
        u = isqrt(leg)
        if u * u != leg:
            continue
        cands = [(w - u, w + u), tuple(sorted((2 * u, w - u)))]
        if (w - u) % 2 == 0:
            h = (w - u) // 2
            cands += [(h, (w + u) // 2), tuple(sorted((u, h)))]
        for a, b in cands:
            if 0 < a < b and gcd(a, b) == 1:
                if any((x, y, z) == (A, B, C) for x, y, z, _ in enfants(a, b)):
                    res.add((a, b))
    return res

def controle(a, b, rad):
    c = a + b
    R = rad(a) * rad(b) * rad(c)
    news = (b - a, 2 * a + b, a + 2 * b)
    assert gcd(news[0], news[1]) == 1 and gcd(news[0], news[2]) == 1 and gcd(news[1], news[2]) == 1   # C4
    r = [rad(v) for v in news]
    RP = r[0] * r[1] * r[2]
    s = (c * c, news[1] ** 2, news[2] ** 2)
    E = enfants(a, b)
    assert sum(1 for e in E if e[3] == 2) == 1                                   # C1 : un seul divise par 4
    qs = []
    for i, (x, y, z, k) in enumerate(E):
        assert x + y == z and gcd(x, y) == 1 and 0 < x < y                       # C1 : primitif
        Rk = rad(x) * rad(y) * rad(z)
        assert Rk * k == R * r[i], (a, b, i)                                     # C1 : radical
        assert z * k * k == s[i]                                                 # C1 : somme
        qs.append(log(z) / log(Rk))
        assert (a, b) in parents(x, y, z), (a, b, i)                             # C3
    borne = (2 * log(c) - 2 * log(2)) / (log(R) + log(RP) / 3 - log(2))
    assert max(qs) >= borne - 1e-12, (a, b, max(qs), borne)                      # C2
    return max(qs) - borne

# ---------- Domaine A : exhaustif, c <= 1000 ----------
CMAX = 1000
LIM = (2 * CMAX) ** 2
radt = [1] * (LIM + 1)
for p in range(2, LIM + 1):
    if radt[p] == 1:
        for m in range(p, LIM + 1, p):
            radt[m] *= p
nA = 0; margeA = None; par = {'a': 0, 'b': 0, 'c': 0}
for c in range(3, CMAX + 1):
    for a in range(1, (c + 1) // 2):
        b = c - a
        if a >= b or gcd(a, b) != 1 or (b - a) % 3 == 0:
            continue
        m = controle(a, b, lambda n: radt[n])
        margeA = m if margeA is None else min(margeA, m)
        nA += 1
        par['a' if a % 2 == 0 else ('b' if b % 2 == 0 else 'c')] += 1
print(f"Domaine A : {nA} triplets (c <= {CMAX}), C1-C4 passes. Terme pair : {par}. Marge minimale de C2 : {margeA:.6f}")

# ---------- Domaine B : 300 triplets au hasard, 10^6 < c < 5*10^8 ----------
PR = [p for p in range(2, 31700) if all(p % d for d in range(2, isqrt(p) + 1))]
def facteurs(n):
    S = set()
    for p in PR:
        if p * p > n:
            break
        if n % p == 0:
            S.add(p)
            while n % p == 0:
                n //= p
    if n > 1:
        S.add(n)
    return S
random.seed(20261214)
nB = 0; margeB = None
while nB < 300:
    c = random.randint(10 ** 6 + 1, 5 * 10 ** 8 - 1)
    a = random.randint(1, (c - 1) // 2)
    b = c - a
    if a >= b or gcd(a, b) != 1 or (b - a) % 3 == 0:
        continue
    P = set()
    for v in (a, b, c, b - a, 2 * a + b, a + 2 * b):       # tous < 10^9 : division d'essai complete
        P |= facteurs(v)
    def rad(n, P=P):
        r = 1
        for p in P:
            if n % p == 0:
                r *= p
                while n % p == 0:
                    n //= p
        assert n == 1                                       # le radical est calcule sur l'entier lui-meme
        return r
    m = controle(a, b, rad)
    margeB = m if margeB is None else min(margeB, m)
    nB += 1
print(f"Domaine B : {nB} triplets (10^6 < c < 5*10^8), C1-C4 passes. Marge minimale de C2 : {margeB:.6f}")

# ---------- La borne du lemme ----------
B = lambda c: 1.5 * log(c / 2) / log(c / math.sqrt(2))
print("B(256) = %.10f ; B(10^6) = %.4f ; B(5*10^8) = %.4f" % (B(256), B(10 ** 6), B(5 * 10 ** 8)))
print("4 * (5*10^8)^2 =", 4 * (5 * 10 ** 8) ** 2, "= 10^18 :", 4 * (5 * 10 ** 8) ** 2 == 10 ** 18)
