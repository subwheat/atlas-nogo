"""Atlas abc. Indépendance deux à deux et effacement de 7 dans la famille 104 977.

Contrôles finis de la preuve. Python 3.9 ou supérieur, sans dépendance.
Les deux tests portent sur S1. Les contrôles ne prouvent pas les arguments
de mesure, de descente et de saturation globale utilisés dans le texte.
"""
from fractions import Fraction as F
from math import gcd, isqrt

if not __debug__:
    raise RuntimeError("Réactiver les assertions Python.")

B = 104977
q, r = 167, 220919


def premier(p):
    return p >= 2 and all(p % j for j in range(2, 1 + isqrt(p)))


def f(x):
    return x * (x*x - 8*B*x + 8*B*B)


def df(x):
    return 3*x*x - 16*B*x + 8*B*B


def initial(d, c, v):
    assert 2*(2*d*d - c*c)**2 - c**4 == B*v*v
    return F(8*B*d*d, c*c), F(8*B*B*d*v, c**3)


P = initial(3, 19, 1)
Q = initial(747, 2701, 14849)
R = F(17949209, 25), F(2759142077, 125)
points = (P, Q, R)


def red(Z, m):
    if Z is None:
        return None
    assert Z[1]**2 == f(Z[0])
    if Z[0].denominator % m == 0:
        assert premier(m)
        return None
    return tuple(a.numerator * pow(a.denominator, -1, m) % m for a in Z)


def add(U, V, m=0):
    if U is None:
        return V
    if V is None:
        return U
    x, y = U
    u, v = V
    if x == u:
        if ((y+v) % m if m else y+v) == 0:
            return None
        assert y == v
        a, b = df(x), 2*y
    else:
        a, b = y-v, x-u
    # Les additions modulo un carré n'emploient que des dénominateurs inversibles.
    s = a * pow(b, -1, m) % m if m else F(a, b)
    X = s*s + 8*B - x - u
    Y = s*(x-X) - y
    if m:
        assert (Y*Y - f(X)) % m == 0
        return X % m, Y % m
    assert Y*Y == f(X)
    return X, Y


def mul(n, U, m=0):
    if n < 0:
        return mul(-n, (U[0], -U[1] % m if m else -U[1]), m)
    V = None
    for bit in bin(n)[2:]:
        V = add(V, V, m)
        if bit == "1":
            V = add(V, U, m)
    return V


def taille(l):
    carres = {j*j % l for j in range(1, (l+1)//2)}
    valeurs = [f(x) % l for x in range(l)]
    assert valeurs.count(0) == 3   # les quatre points de 2-torsion avec O
    return 1 + sum(1 if v == 0 else 2 if v in carres else 0 for v in valeurs)


def ordre_exact(Z, n, l):
    assert mul(n, Z, l) is None
    assert all(mul(n//p, Z, l) for p in range(2, n+1) if n % p == 0 and premier(p))


def projection(l, n, T, p, G, indices):
    ordre_exact(G, p, l)
    assert [mul(n//p, Z, l) for Z in T] == [mul(i, G, l) for i in indices]


assert [red(z, 5) for z in points] == [(4, 4), (4, 1), None]
assert mul(3, red(P, 5), 5) is None
assert all(red(z, 7) == (6, 2) for z in (P,Q))
L = [mul(2, red(z, 49), 49) for z in points]
assert L == [(15, 42), (15, 28), (15, 7)]
a = [2*(y//7)*pow(df(x), -1, 7) % 7 for x, y in L]
assert a == [3, 2, 4]
assert 4 * B % 49 == red(P,49)[0] == 27
print("Logarithme modulo 7 sur P, Q, R0", a)

donnees = [
    (q, 168, (70,3), (48,34), [1,1,6,0], 14, (57,110), [0,1], (1160,2496)),
    (r, 220920, (198989,89617), (49223,22420), [1,5,6,5], 5523, (14497,125116), [1,0],
     (32852277747,40131337878)),
]
assert [mul(2,red(z,7),7) for z in points] == [(1,0)]*3
for l, n, D, G, vec, ord_H, G3, vec3, xx in donnees:
    assert premier(l) and B % l != 0 and taille(l) == n and n % 7 == 0 and n % 49 != 0
    assert D[0] == (4*B)%l and (D[1]**2 - f(D[0]))%l == 0
    p0, p1, p2 = [red(z,l) for z in points]
    H, I, J = add(p0,p1,l), mul(2,p2,l), mul(6,p0,l)
    ordre_exact(H, ord_H, l)
    projection(l,n,[p0,p1,p2,D],7,G,vec)
    projection(l,n,[H,I],7,G,[(vec[0]+vec[1])%7, 2*vec[2]%7])
    projection(l,n,[H,I],3,G3,vec3)
    if l == q:
        assert [mul(21,z,l) for z in (H,I,J)] == [(0,0), None, (24,0)]
        assert [mul(21,z,l) for z in (p0,p1,D)] == [(135,67),(80,83),(135,100)]
        assert mul(42,p0,l) == (24,0)
    else:
        assert n == 8*27615 and n//8 == 3*5*7*263
        assert [mul(27615,z,l) for z in (H,I,J)] == [None,(90936,0),(90936,0)]
        assert [mul(27615,z,l) for z in (p0,p1,p2,D)] == [(174737,140806)] + [(174737,80113)]*3
        assert [mul(55230,z,l) for z in (p0,p1,p2,D)] == [(90936,0)]*4
        ordre_exact(I,18410,l)  # 5 divise l'ordre de I et non celui de H
    P2 = red(P,l*l)
    U = mul(n-1,P2,l*l)
    assert (P2[0],U[0]) == xx and xx[0] != xx[1] and (xx[0]-xx[1])%l == 0
    print(l, "ordre du groupe", n, "cible", D, "projection en 7", vec,
          "ordre de H", ord_H, "projection en 3 de H,I", vec3)

b, c = [ligne[4][:3] for ligne in donnees]
assert [(5*x+5*y)%7 for x,y in zip(b,c)] == a
assert (2*5-6*5)%7 != 0            # projections en 7 de H, I
assert (0*0-1*1)%3 != 0            # projections en 3 de H, I
assert (a[0]-a[1])%7 != 0 and (b[0]-b[1])%7 == 0
assert (5*a[0]-a[1])%7 != 0 and (5*c[0]-c[1])%7 == 0
assert (5*0+5*5)%7 == (-3)%7
assert 14*5523//gcd(14,5523) == 11046
assert 11046 * 2 * 3 * 5 * 7 * 2 == (168//2) * (220920//4) == 4639320
assert gcd(q*r,6*168*220920) == 1

# Témoin dans Q. Aucun arrondi des coordonnées.
Z = add(mul(25,P),mul(66,Q))
s = Z[0]/(8*B)
d, C = isqrt(s.numerator), isqrt(s.denominator)
assert s == F(d*d, C*C) and 0 < d < C and d%2 == C%2 == 1
u, v = (C-d)//2, (C+d)//2
assert gcd(u,v) == 1 and u*v*C%5
A = 2*d*d-C*C
Y = abs(Z[1])*C**3/(8*B*B*d)
assert Y.denominator == 1 and 2*A*A-C**4 == B*Y*Y
assert red(Z,q) == donnees[0][2] and red(Z,r) == donnees[1][2]
assert red(Z,49) == (27,40) and A % 343 == 196
nb = 16950 + (C >= 10**16950)
assert 10**(nb-1) <= C < 10**nb
print("Chiffres de c",nb)
print("A modulo 343", A % 343, "valuation en 7 égale à 2")
for l, residu in ((q,6346), (r,23150102010)):
    assert A % (l*l) == residu and 0 < residu < l*l and residu%l == 0
    print(l, "résidu de A modulo le carré", residu, "valuation 1")

Pq = F(2,84)*F(q,q+1)
Pr = F(2,55230)*F(r,r+1)
Pqr = F(4,4639320)*F(q,q+1)*F(r,r+1)
assert Pqr == Pq*Pr == F(36893473,43046580124800)
print("Fréquences limites calculées selon la note", Pq, Pr, Pqr)
