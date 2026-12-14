"""Atlas abc. Contrôle autonome des quatre lectures sur la famille 104 977.

Python 3.9 ou supérieur. Sans fichier d'entrée, sans dépendance et sans réseau.
On dénombre intégralement les points réduits et on fabrique un logarithme
discret par additions répétées. Les calculs sur les mots énumèrent les 343
classes du réseau modulo 7, sans réutiliser le code de la note.

Les preuves de rang, de mesure, de loi formelle et le passage à la limite
restent mathématiques. Ce script vérifie les données finies des formules.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, lcm, prod

if not __debug__:
    raise RuntimeError("Réactiver les assertions Python.")

B = 104977
T = (0, 0)
Q_LIST = (13, 181, 461, 349, 1693, 1301)


def premier(q):
    return q >= 2 and all(q % j for j in range(2, 1 + isqrt(q)))


def f(x):
    return x * (x * x - 8 * B * x + 8 * B * B)


def df(x):
    return 3 * x * x - 16 * B * x + 8 * B * B


def chi(x, q):
    return {0: 0, 1: 1, q - 1: -1}[pow(x % q, q // 2, q)]


def addition(A, D, q):
    if A is None:
        return D
    if D is None:
        return A
    x, y = A
    z, w = D
    if x == z:
        if (w + y) % q == 0:
            return None
        m = df(x) * pow(2 * y, -1, q) % q
    else:
        m = (w - y) * pow(z - x, -1, q) % q
    u = (m * m + 8 * B - x - z) % q
    v = (m * (x - u) - y) % q
    assert (f(u) - v * v) % q == 0
    return (u, v)


def points(q):
    assert premier(q) and (2 * B) % q
    racines = {}
    for y in range(q):
        racines.setdefault(y * y % q, []).append(y)
    return [None] + [(x, y) for x in range(q)
                     for y in racines.get(f(x) % q, [])]


def table_log(G, q, limite):
    logs = {None: 0}
    X = G
    while X is not None:
        assert X not in logs and len(logs) < limite
        logs[X] = len(logs)
        X = addition(X, G, q)
    return logs


def depart(d, c, v, q):
    assert 0 < d < c and c % 2 == d % 2 == 1 and gcd(d, c) == 1
    assert c * (c * c - d * d) % 5
    assert 2 * (2 * d * d - c * c)**2 - c**4 == B * v * v
    if c % q == 0:
        return None
    return (8 * B * d * d * pow(c, -2, q) % q,
            8 * B * B * d * v * pow(c, -3, q) % q)


def base(q):
    P = depart(3, 19, 1, q)
    Q = depart(747, 2701, 14849, q)
    R = None if q == 5 else (17949209 * pow(25, -1, q) % q,
                              2759142077 * pow(125, -1, q) % q)
    for Z in (P, Q, R):
        if Z is not None:
            assert (Z[1]**2 - f(Z[0])) % q == 0
    return P, Q, R


def signe(pt, q):
    # q = 5 mod 8. Le signe réel ne change pas le caractère.
    # Si q divise c, la réduction est O et A = 2d² mod q.
    return chi(2, q) if pt is None else chi((pt[0] - 4 * B) * B, q)


def delta(pt, q):
    if pt is None:
        return 1
    return chi(2 if pt == T else pt[0], q)


def controle_initial():
    assert premier(113) and premier(929) and B == 113 * 929
    assert F(2759142077, 125)**2 == f(F(17949209, 25))
    P, Q, R = base(5)
    assert (P, Q, R) == ((4, 4), (4, 1), None)
    assert addition(P, Q, 5) is None
    assert len(points(5)) == 6
    P, Q, R = base(7)
    assert P == Q == (6, 2)
    assert len(points(7)) == 8
    assert len(table_log(P, 7, 8)) == 4
    assert all(4 % len(table_log(Z, 7, 8)) == 0 for Z in points(7))
    assert (4 * B) % 7 == 6
    assert (4 * pow(2 * P[1], -1, 7)) % 7 == 1
    doubles = [addition(Z, Z, 49) for Z in base(49)]
    ligne = []
    for x, y in doubles:
        assert y % 7 == 0 and df(x) % 7
        # Premier terme du paramètre formel du double de (x,y).
        ligne.append(2 * (y // 7) * pow(df(x), -1, 7) % 7)
    assert ligne == [3, 2, 4]
    for Z, a in zip(base(49)[:2], ligne[:2]):
        u = (Z[0] - 4 * B) % 49
        assert u % 7 == 0
        assert -u // 7 * pow(4 * B, -1, 7) % 7 == (a - 3) % 7
    return tuple(ligne)


def controle_local(q):
    assert q % 8 == 5 and q > 7
    groupe = points(q)
    assert len(groupe) == q + 1 and (q + 1) % 14 == 0
    r = (q + 1) // 14
    assert r % 7
    for G in groupe[1:]:
        logs = table_log(G, q, len(groupe))
        if len(logs) == len(groupe):
            break
    assert set(logs) == set(groupe)
    P, Q, R = base(q)
    a, b, c = (logs[Z] for Z in (P, Q, R))
    assert delta(P, q) == delta(Q, q) == chi(2 * B, q)
    assert all(delta(A, q) == (-1)**logs[A] for A in groupe)
    # 6P, 6Q, 6R, P+Q et 2R appartiennent au groupe des déplacements.
    # L'égalité ci-dessous certifie la surjection sur le groupe des doubles.
    assert gcd(q + 1, 6 * a, 6 * b, 6 * c, a + b, 2 * c) == 2
    admissibles = [A for A in groupe if delta(A, q) == delta(P, q)]
    assert len(admissibles) == 7 * r
    colonnes = [Counter(signe(A, q) for A in admissibles if logs[A] % 7 == k)
                for k in range(7)]
    assert all(d[0] == 0 and sum(d.values()) == r for d in colonnes)
    assert all(colonnes[k] == colonnes[-k] for k in range(7))
    print("q =", q, "G =", G, "logs =", (a, b, c), "r =", r,
          "effectifs du signe + =", [d[1] for d in colonnes])
    return r, (a % 7, b % 7, c % 7), colonnes


def scalaire(x, y):
    assert len(x) == len(y)
    return sum(a * b for a, b in zip(x, y)) % 7


def controle_paquet(paquet, cible, locaux, attendus):
    k = len(paquet)
    r, lignes, colonnes = zip(*(locaux[q] for q in paquet))
    taille = prod(r) * 7**k
    assert lcm(*r) == prod(r)
    # M P, avec M = 3 ppcm(q+1), échange les deux orientations en 7.
    M = 3 * lcm(*(q + 1 for q in paquet))
    assert M % 4 == 2 and M % 6 == 0 and M % 49 != 0 and M % 7 == 0
    coefficients = [v for v in product(range(7), repeat=k)
                    if all(scalaire(v, x) == a for x, a in zip(zip(*lignes), cible))]
    assert len(coefficients) == 1 and all(coefficients[0])
    mots = list(product((1, -1), repeat=k))
    poids, rencontres, unites, projections = (Counter() for _ in range(4))
    plus = Counter()
    for z in product(range(7), repeat=3):
        a = scalaire(z, cible)
        indices = tuple(scalaire(z, l) for l in lignes)
        projections[indices] += 1
        assert scalaire(indices, coefficients[0]) == a
        for mot in mots:
            w = prod(C[j][s] for C, j, s in zip(colonnes, indices, mot))
            poids[mot] += w
            if all(s == 1 for s in mot):
                plus[a] += w
            for eps in (1, -1):
                # Si le premier chiffre est nul, la partie unité est équilibrée.
                t = (eps * a - 3) % 7
                rencontres[mot] += w * int(t == 0)
                unites[mot] += w * chi(t, 7)
    assert len(projections) == 7**k
    mult = 7**(3 - k)
    assert set(projections.values()) == {mult}
    assert sum(poids.values()) == taille * mult
    gain_d = gain_u = F(0)
    print("\nPaquet", paquet, "support", taille, "coefficients", coefficients[0])
    c = [plus[j] // mult for j in range(7)]
    assert all(plus[j] == c[j] * mult for j in range(7))
    assert all(c[j] == c[-j] for j in range(7))
    print("Distribution de a pour le mot tout +", c)
    # Différences signées. Une sommation sur un seul signe doit les annuler.
    d0, u0 = sum(c) - 7 * c[3], c[0] - 2 * c[1] + c[3]
    for mot in mots:
        n = poids[mot] // mult
        assert n * mult == poids[mot] and n > 0
        h = F(rencontres[mot], 2 * mult)
        u = F(unites[mot], 2 * mult)
        assert n - 7 * h == prod(mot) * d0
        assert u == prod(mot) * u0
        survie = 1 - F(7, 8) * h / n
        unite = F(1, 2) + u / (2 * n)
        assert 0 <= unite <= 1 and 0 <= survie <= 1
        gain_d += F(n, taille) * (survie - F(7, 8))**2
        gain_u += F(n, taille) * (unite - F(1, 2))**2
        print("".join("+" if s == 1 else "-" for s in mot),
              "effectif", n, "survie", survie, "unité positive", unite)
    print("Gains de Brier, survie puis unité positive", gain_d, gain_u)
    assert (gain_d, gain_u) == attendus
    if paquet == (349, 1693):
        assert c == [4624, 4492, 4596, 4560, 4560, 4596, 4492]
        assert d0 == 0 and u0 == 200


if __name__ == "__main__":
    cible = controle_initial()
    locaux = {q: controle_local(q) for q in Q_LIST}
    controles = {
        (1301,): (F(169, 6780416), F(841, 423776)),
        (181, 461): (F(1, 1734359040), F(1, 1338240)),
        (13, 181, 349): (F(1, 9593100), F(4, 2398275)),
        (349, 1693): (F(0), F(125, 16866927)),
    }
    for paquet, attendus in controles.items():
        controle_paquet(paquet, cible, locaux, attendus)
    print("\nLes quatre contrôles finis ont réussi.")

