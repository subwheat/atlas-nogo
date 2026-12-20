# Les futurs d'un corps comme multiples impairs d'un point de E_n : y^2 = x^3 - n^2 x, n = 7D.
# Depart (c,d,u,w) -> S = (n*(c^2-d^2)/d^2, n^2*u*c*w/d^3). Retour : c/d = sqrt(X/n + 1).
from fractions import Fraction as F
from math import isqrt, gcd
import sys
def add(P, Q, n):
    if P is None: return Q
    if Q is None: return P
    x1, y1 = P; x2, y2 = Q
    if x1 == x2:
        if y1 == -y2: return None
        l = (3*x1*x1 - n*n) / (2*y1)
    else:
        l = (y2 - y1) / (x2 - x1)
    x3 = l*l - x1 - x2
    return (x3, l*(x1 - x3) - y1)
def issq(fr):
    a, b = fr.numerator, fr.denominator
    if a < 0: return None
    ra, rb = isqrt(a), isqrt(b)
    return F(ra, rb) if ra*ra == a and rb*rb == b else None
def depart(S, n, D):
    X = S[0] / n
    r = issq(X + 1); s = issq((X - 1) / 7); t = issq(X / D)
    if r is None or s is None or t is None: return None
    return (r.numerator, r.denominator)   # c, d
for (c, d) in [(3, 1), (13, 9), (27, 19), (69, 37)]:
    u = isqrt((c*c - 2*d*d)//7)
    x = c*c - d*d; D = 1; f = 2; m = x
    while f*f <= m:
        e = 0
        while m % f == 0: m //= f; e += 1
        if e % 2: D *= f
        f += 1
    D *= m; w = isqrt(x // D); n = 7*D
    S = (F(n*x, d*d), F(n*n*u*c*w, d**3))
    assert S[1]**2 == S[0]**3 - n*n*S[0]
    S2 = add(S, S, n); P = S
    print(f"depart ({c},{d}), D = {D}, n = {n}")
    for k in (1, 3, 5, 7):
        cd = depart(P, n, D)
        cc, dd = cd
        print(f"  {k}.S -> (c, d) = ({cc}, {dd})" if len(str(cc)) < 40 else f"  {k}.S -> c a {len(str(cc))} chiffres", "| 5 divise c" if cc % 5 == 0 else "")
        P = add(P, S2, n)
    # les multiples pairs ne sont pas des departs
    print("  2.S depart ?", depart(S2, n, D))
