#!/usr/bin/env python3
# PF3 (extension A de ChatGPT) - controles algebriques avant scellement, bibliotheque standard seule.
# Aucun test de hit, aucune paire comptee.
#   D1  les trois enfants par differences de carres (a^2, cd, b^2), (a^2, bu, c^2), (b^2, av, c^2)
#       sont primitifs, de radical R*rad(n)/pgcd(2, n) pour n = d, u, v, de hauteurs b^2, c^2, c^2
#   D2  produit des radicaux = R^3 S / 2 ; produit des hauteurs = b^2 c^4      (S = rad(duv))
#   D3  l'inversion (x, y) -> {x, y} ou {x, y - x} retrouve le parent depuis chacun des trois enfants
#   D4  proposition 1 : pour la tente, W2, W4 : produit des radicaux = R^3 S / 2, des hauteurs = (cuv/2)^2
#   D5  c^30 > 4^5 (c - 1)^28 en entiers exacts
# Domaine A : tous les triplets primitifs a < b, c <= 1000, 3 ne divisant pas b - a.
# Domaine B : 200 triplets au hasard, 10^6 < c < 10^10 (graine 20261214).
import random
from math import gcd, isqrt

def enfants_dc(a, b):
    """Les trois enfants par differences de carres. Rend [(x, y, z)] avec x < y, x + y = z."""
    c = a + b
    out = []
    for p, q in ((a, b), (a, c), (b, c)):
        A, B, Z = p * p, q * q - p * p, q * q
        out.append((min(A, B), max(A, B), Z))
    return out

def enfants_tw(a, b):
    """Tente, W2, W4 (ceux de PREREG_FA53), reduits."""
    c = a + b
    out = []
    for sq, prod, s in (((b - a) ** 2, 4 * a * b, c * c), (b * b, 4 * a * c, (2 * a + b) ** 2), (a * a, 4 * b * c, (a + 2 * b) ** 2)):
        g = gcd(sq, prod)
        out.append((min(sq, prod) // g, max(sq, prod) // g, s // g))
    return out

def parents_dc(A, B, Z):
    """Tous les (a, b), 0 < a < b, pgcd 1, dont un enfant par difference de carres vaut (A, B, Z)."""
    res = set()
    y = isqrt(Z)
    if y * y != Z:
        return res
    for leg in (A, B):
        x = isqrt(leg)
        if x * x != leg:
            continue
        for p, q in ((x, y), (x, y - x)):
            a, b = min(p, q), max(p, q)
            if 0 < a < b and gcd(a, b) == 1 and (A, B, Z) in enfants_dc(a, b):
                res.add((a, b))
    return res

def controle(a, b, rad):
    c = a + b
    d, u, v = b - a, a + c, b + c
    R = rad(a) * rad(b) * rad(c)
    rn = [rad(n) // gcd(2, n) for n in (d, u, v)]
    S = rad(d) * rad(u) * rad(v)
    E = enfants_dc(a, b)
    hauteurs = (b * b, c * c, c * c)
    prodR = 1
    for i, (x, y, z) in enumerate(E):
        assert x + y == z and gcd(x, y) == 1 and z == hauteurs[i]            # D1
        Rk = rad(x) * rad(y) * rad(z)
        assert Rk == R * rn[i], (a, b, i)                                    # D1
        prodR *= Rk
        assert (a, b) in parents_dc(x, y, z), (a, b, i)                      # D3
    assert 2 * prodR == R ** 3 * S                                           # D2
    pr, ph = 1, 1
    for (x, y, z) in enfants_tw(a, b):
        pr *= rad(x) * rad(y) * rad(z); ph *= z
    assert 2 * pr == R ** 3 * S and 4 * ph == (c * u * v) ** 2               # D4

CMAX = 1000
LIM = (2 * CMAX) ** 2
radt = [1] * (LIM + 1)
for p in range(2, LIM + 1):
    if radt[p] == 1:
        for m in range(p, LIM + 1, p):
            radt[m] *= p
nA = 0
for c in range(3, CMAX + 1):
    for a in range(1, (c + 1) // 2):
        b = c - a
        if a >= b or gcd(a, b) != 1 or (b - a) % 3 == 0:
            continue
        controle(a, b, lambda n: radt[n]); nA += 1
print(f"Domaine A : {nA} triplets (c <= {CMAX}), D1-D4 passes.")

N = 173210
crible = bytearray([1]) * (N + 1); crible[0:2] = b"\x00\x00"
for p in range(2, isqrt(N) + 1):
    if crible[p]:
        crible[p * p::p] = bytearray(len(crible[p * p::p]))
PR = [p for p in range(N + 1) if crible[p]]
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
nB = 0
while nB < 200:
    c = random.randint(10 ** 6 + 1, 10 ** 10 - 1)
    a = random.randint(1, (c - 1) // 2)
    b = c - a
    if a >= b or gcd(a, b) != 1 or (b - a) % 3 == 0:
        continue
    P = set()
    for n in (a, b, c, b - a, a + c, b + c):          # tous < 3*10^10 : division d'essai complete
        P |= facteurs(n)
    def rad(n, P=P):
        r = 1
        for p in P:
            if n % p == 0:
                r *= p
                while n % p == 0:
                    n //= p
        assert n == 1
        return r
    controle(a, b, rad); nB += 1
print(f"Domaine B : {nB} triplets (10^6 < c < 10^10), D1-D4 passes.")

ok = all(c ** 30 > 4 ** 5 * (c - 1) ** 28 for c in range(2, 20001))
ok &= all(c ** 30 > 4 ** 5 * (c - 1) ** 28 for c in (random.randint(2, 10 ** 12) for _ in range(20000)))
print("D5 : c^30 > 4^5 (c-1)^28 pour c = 2..20000 et 20000 valeurs au hasard jusqu'a 10^12 :", ok)
