"""Deux lectures de 64 symboles, une collision de mots et un premier qui la sépare.
Reproduction autonome sous Python 3.9 ou plus récent, en entiers exacts.
"""
from math import isqrt, lcm

if not __debug__:
    raise RuntimeError("Réactiver les assertions Python.")
B = 104977
assert B == 113 * 929
assert 2 * 3**2 - 19**2 == -7 * 7**2
assert 2 * (2 * 3**2 - 19**2)**2 - 19**4 == B

def premier(p):
    return p >= 2 and all(p % a for a in range(2, isqrt(p)+1))

assert premier(113) and premier(929)

def chi(x, p):
    s = pow(x, (p-1)//2, p)
    return -1 if s == p-1 else s

def liste(debut):
    # Même règle que jacobien/union.cpp et commun/commun.cpp.
    res = []
    p = debut + 1
    while len(res) < 64:
        if (premier(p) and (587*1477*19*2701) % p and
                all(chi(-2*b,p)==-1 for b in (32113,104977))):
            res.append(p)
        p += 2
    return res

def point(p):
    t = 3 * pow(19,-1,p) % p
    x = 8*B*t*t % p
    y = 8*B**2*3*pow(19,-3,p) % p
    assert (y*y - x*(x*x - 8*B*x + 8*B**2)) % p == 0
    return x,y

def add(A,C,p):
    if A is None: return C
    if C is None: return A
    x,y = A
    X,Y = C
    if x == X:
        if (y + Y) % p == 0: return None
        assert y == Y
        a = (3*x*x - 16*B*x + 8*B*B)*pow(2*y,-1,p) % p
    else:
        a = (Y-y)*pow(X-x,-1,p) % p
    u = (a*a + 8*B - x - X) % p
    v = (a*(x-u) - y) % p
    assert (v*v - u*(u*u - 8*B*u + 8*B*B)) % p == 0
    return u,v

def fois(n,P,p):
    Q = None
    while n:
        if n & 1: Q = add(P,Q,p)
        P = add(P,P,p)
        n //= 2
    return Q

def ordre(P,p):
    Q = None
    for j in range(1,2*p+2):
        Q = add(P,Q,p)
        if Q is None: return j
    raise AssertionError(p)

def bit(A,p):
    assert chi(-2*B,p) == -1
    if A is None: return chi(2,p)
    z = (A[0] - 4*B)*pow(4*B,-1,p) % p
    assert z
    return chi(z,p)

L1,L2 = liste(1200),liste(2000)
L = sorted(set(L1+L2))
M = lcm(6, *(ordre(point(p),p) for p in L))
n = M+1
print("Listes", (L1[0], L1[-1]), (L2[0], L2[-1]))
print("Nombre de premiers distincts", len(L))
print("M =", M)
print("n =", n)
for p in L:
    P = point(p)
    assert fois(n,P,p) == P
    assert bit(P,p) == chi(-7,p)
assert len(L)==102 and M % 6 == 0 and len(str(M)) == 127
assert (L1[0], L1[-1], L2[0], L2[-1]) == (1231,2797,2063,4127)
assert n > 257
p = 157
assert premier(p) and chi(-2*B,p) == -1 and p not in L
P = point(p)
Q = fois(n,P,p)
assert P == (128,34) and Q == (23,150)
assert ordre(P,p) == 158 and n%158 == 115
assert (bit(P,p),bit(Q,p)) == (-1,1)
print("Séparateur",p,"ordre",ordre(P,p),"n réduit",n % ordre(P,p))
print("Points",P,Q,"caractères de -S1",bit(P,p),bit(Q,p))

