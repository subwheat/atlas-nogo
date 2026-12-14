"""Atlas abc. Le signe en 13 et les alertes 167 et 727, sous Python 3.9+.

Aucune entrée, aucune dépendance externe. Le contrôle porte sur les calculs
finis. La descente, l'argument d'indice et les limites sont à lire sur papier.
"""
from fractions import Fraction as F
from math import gcd, isqrt

if not __debug__:
    raise RuntimeError("Réactiver les assertions.")


def premier(n):
    return n >= 2 and all(n % d for d in range(2, 1 + isqrt(n)))


def chi(a, p):
    b = pow(a % p, (p - 1) // 2, p)
    assert b in (0, 1, p-1)
    return -1 if b == p-1 else b


def f(B, x):
    return x * (x*x - 8*B*x + 8*B*B)


def cardinal(B, p):
    assert premier(p) and (2*B) % p
    return 1 + p + sum(chi(f(B, x), p) for x in range(p))


def point(B, d, c, m):
    x = 8*B*d*d*pow(c, -2, m) % m
    y = 8*B*B*d*pow(c, -3, m) % m
    assert (y*y-f(B, x)) % m == 0
    return x, y


def oppose(P, m):
    return None if P is None else (P[0], -P[1] % m)


def somme(B, P, Q, m):
    # Les seules additions affines utilisées ont une pente de dénominateur
    # inversible, sauf si les deux points sont exactement opposés.
    if P is None:
        return Q
    if Q is None:
        return P
    x, y = P
    X, Y = Q
    if x == X:
        if (y + Y) % m == 0:
            return None
        assert y == Y
        a = (3*x*x - 16*B*x + 8*B*B) * pow(2*y, -1, m) % m
    else:
        a = (Y-y) * pow(X-x, -1, m) % m
    z = (a*a + 8*B - x - X) % m
    v = (a*(x-z)-y) % m
    assert (v*v-f(B, z)) % m == 0
    return z, v


def multiples(B, P, m, n):
    t = [None]
    for _ in range(n):
        t.append(somme(B, t[-1], P, m))
    return t


def signe13(B, P):
    # Caractère du rapport A/c² dans sa classe carrée. En O il faut
    # lire la partie unité, de caractère chi(2,13) = -1.
    return -1 if P is None else chi((P[0]-4*B)*B, 13)


def loi13():
    for B in range(1, 13):
        assert cardinal(B, 13) == 14
        points = [None] + [(x, y) for x in range(13) for y in range(13)
                           if (y*y-f(B, x)) % 13 == 0]
        def delta(P):
            if P is None:
                return 1
            if P[0] == 0:
                return chi(2, 13)
            return chi(P[0], 13)
        p = [Z for Z in points if delta(Z) == chi(2*B, 13)]
        assert len(p) == 7
        signes = {somme(B, Z, Z, 13): chi(B, 13)*signe13(B, Z) for Z in p}
        assert len(signes) == 7 and signes[None] == 1
        assert sorted(signes.values()) == [-1, -1, 1, 1, 1, 1, 1]
        assert all(signes[oppose(Z, 13)] == v for Z, v in signes.items())
    print("En 13, les douze classes de bêta donnent 5 signes normalisés + et 2 signes −.")


def descente(B, i, j, rs):
    assert premier(B) and B % 8 == 1 and chi(2, B) == 1
    assert (i*i+1) % B == 0 and (j*j+2) % B == 0
    assert all(chi(u, B) == -1 for u in (1+i, 1-i, j, -j))
    for D, (r, s) in zip((-1, B, -B), ((1, 1),) + rs):
        assert r*r - 2*s*s == D
        k = B // D
        assert r > 0 and k*(r-s) >= 0
        ratio = F(k*(r-2*s), s)
        assert ratio < 0 or any(isqrt(x)**2 != x
                                for x in (ratio.numerator, ratio.denominator))
        assert -r*k*(r-2*s) - 2*k*(r-s)*s == -B
        if D == -1:
            continue
        residues = set()
        for a in range(32):
            for b in range(32):
                if not (a % 2 or b % 2):
                    continue
                L, M = a*a, b*b
                Q = D*L*L + 4*B*L*M + 2*k*B*M*M
                G, W = r*L + 2*k*(r-s)*M, s*L - k*(r-2*s)*M
                assert G*G - 2*W*W == Q
                for z in range(32):
                    if (z*z-Q) % 32 == 0:
                        residues.add(tuple(sorted(((G-z) % 16, (G+z) % 16))))
        assert residues == {(12, 14)}
    print("Descente", B, "racines", i, j, "normes", rs, "résidus (12, 14)")


def controle(B, c, d, i, j, rs, danger, mot):
    descente(B, i, j, rs)
    A = 2*d*d-c*c
    assert d % 2 == c % 2 == 1 and 0 < d < c and gcd(d, c) == 1
    assert c*(c*c-d*d) % 5 and A < 0 and 2*A*A-c**4 == B and A % 7 == 0
    assert cardinal(B, 5) == 6 and cardinal(B, 7) == 8
    Z5 = point(B, d, c, 5)
    assert multiples(B, Z5, 5, 3)[3] is None
    P, P13 = point(B, d, c, 49), point(B, d, c, 13)
    R = multiples(B, P13, 13, 14)
    ordre = R[1:].index(None)+1
    assert ordre in (7, 14)
    signes = ''.join('+' if signe13(B, R[n]) == 1 else '-' for n in range(1, 14, 2))
    assert signes == mot
    D = somme(B, P, P, 49)
    assert D[1] % 7 == 0 and D[1] != 0
    T = P
    indices, abscisses = [], []
    for n in range(1, 29, 2):
        abscisses.append(T[0])
        assert (T[0] - 4*B) % 7 == 0
        if (T[0] - 4*B) % 49 == 0:
            indices.append(n)
        T = somme(B, T, D, 49)
    assert T == P and indices == [danger, 28-danger]
    signe = signes[danger//2]
    m = signes.count(signe)
    assert m in (2, 5)
    assert {signes[(n % 14)//2] for n in indices} == {signe}
    print("Bêta", B, "P en 5, 49, 13", Z5, P, P13, "ordre en 13", ordre,
          "indices 49", indices, "signes en 13", signes, "signe à risque", signe,
          "survie sous ce signe", 1-F(7, 8*m))
    if B == 159221137:
        print("En 49, double", D, "abscisses impaires", abscisses)
        assert (4*B) % 49 == 41
        for q, h, k, coeff, frequence in ((167, 84, 35, 80, F(167, 14*168)),
                                           (727, 364, 53, 39, F(727, 91*728))):
            assert cardinal(B, q) == 2*h
            Pq = point(B, d, c, q)
            X = multiples(B, Pq, q, h)
            assert X[-1] is None and None not in X[1:-1]
            visits = [n for n in range(1, h) if (X[n][0]-4*B) % q == 0]
            assert visits == [k, h-k] and gcd(k, 6) == 1
            assert h % 28 == 0
            assert ((k % 28) in indices) == (q == 727)
            assert (signes[(k % 14)//2] == '-') == (q == 727)
            P2 = point(B, d, c, q*q)
            Y = multiples(B, P2, q*q, h-1)
            assert Y[-1] != oppose(P2, q*q)
            assert (Y[k][0]-4*B) % (q*q) == coeff*q
            visite = F(sum(n % h in visits for n in range(6*h) if gcd(n, 6) == 1), 2*h)
            assert visite*F(q, q+1) == frequence
            print("q", q, "P modulo q", Pq, "ordre", h, "visites", visits,
                  "P modulo q²", P2, "(h−1)P", Y[-1], "kP", Y[k],
                  "coefficient", coeff, "entrée", visite, "survie totale", frequence)


loi13()
controle(159221137, 173, 59, 70070433, 43739389, ((16005, 6962), (2081, 9043)), 3, '+-+++-+')
controle(28605457, 83, 19, 9048787, 6791664, ((5445, 722), (4001, 4723)), 5, '-+++++-')
controle(13578577, 61, 3, 3355549, 1780152, ((3685, 18), (3649, 3667)), 13, '-+++++-')
controle(6316897, 71, 23, 1964144, 1077785, ((2925, 1058), (809, 1867)), 9, '-+---+-')
controle(132756977, 123, 29, 25597578, 49055980, ((11765, 1682), (8401, 10083)), 11, '-+---+-')
print("Tous les contrôles finis ont réussi.")
