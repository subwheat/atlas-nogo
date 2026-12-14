"""Deux signes auxiliaires en 1301 et 42853. Contrôle autonome sous Python 3.9+.

Aucun fichier d'entrée. On n'utilise que des entiers et des fractions.
La preuve de la base modulo 7 de Mordell–Weil et le passage à la loi limite
sont des étapes mathématiques de la note. Les tests ici sont finis.
"""
from fractions import Fraction as F
from math import gcd, isqrt, prod
from itertools import product, combinations

if not __debug__:
    raise RuntimeError("Réactiver les assertions Python.")

B = 104977
T = (0, 0)
PILOTES = (1301, 42853)
CIBLE = (1, 3, 6)   # n = a/3 mod 7, dans les coordonnées P, Q, R0

def premier(p):
    return p >= 2 and all(p % d for d in range(2, 1 + isqrt(p)))

def cubique(x):
    return x * (x*x - 8*B*x + 8*B*B)

def points(q):
    def depart(d, c, v):
        assert 2*(2*d*d - c*c)**2 - c**4 == B*v*v
        return (8*B*d**2*pow(c*c, -1, q) % q, 8*B**2*d*v*pow(c**3, -1, q) % q)
    L = (depart(3, 19, 1), depart(747, 2701, 14849),
         (17949209*pow(25, -1, q) % q, 2759142077*pow(125, -1, q) % q))
    assert all((y*y - cubique(x)) % q == 0 for x, y in L)
    return L

def plus(X, Y, q):
    if X is None:
        return Y
    if Y is None:
        return X
    x, y = X
    s, t = Y
    if s == x:
        if (y + t) % q == 0:
            return None
        assert t == y
        u = (3*x*x - 16*B*x + 8*B*B)*pow(2*y, -1, q) % q
    else:
        u = (y-t)*pow(x-s, -1, q) % q
    z = (u*u + 8*B - x - s) % q
    h = (u*(x-z) - y) % q
    assert (h*h - cubique(z)) % q == 0
    return z, h

def mult(k, Z, q):
    if k == 0:
        return None
    h = mult(k//2, Z, q)
    r = plus(h, h, q)
    return plus(r, Z, q) if k % 2 else r

def det(M):
    if not M:
        return 1
    return sum((-1)**i * x * det([r[:i] + r[i+1:] for r in M[1:]])
               for i, x in enumerate(M[0]))

def ligne(q, pas, ligne_attendue, sommes_attendues):
    assert q % 8 == 5 and premier(q) and B % q
    P, Q, R = points(q)
    carres = {i*i % q for i in range(1, (q+1)//2)}

    def chi(x):
        z = x % q
        if not z:
            return 0
        return 1 if z in carres else -1

    assert chi(2) == -1 and chi(-1) == 1
    N = 1 + sum(1 + chi(cubique(x)) for x in range(q))
    assert N == q+1 and N % 14 == 0 and N % 49
    m = N//14
    G = mult(2*m, P, q)
    assert G is not None and mult(7, G, q) is None
    table = [mult(i, G, q) for i in range(7)]
    L = tuple(table.index(mult(2*m, Z, q)) for Z in (P, Q, R))
    assert L == ligne_attendue

    # Les pas 6P et 6Q appartiennent à K. Il en va de même de P+Q
    # car leurs classes delta et leurs composantes en 2 coïncident,
    # et leurs réductions en 5 sont opposées.
    W = {"6P": mult(6, P, q), "6Q": mult(6, Q, q), "P+Q": plus(P, Q, q)}[pas]
    b = table.index(mult(2*m, W, q))
    assert b != 0
    # Parcours de la classe entière depuis P. L'injectivité et le nombre
    # de points vérifient l'ordre du pas et la couverture de la classe.
    Z = P
    vus = set()
    compte = [0]*7
    sommes = [0]*7
    for i in range(7*m):
        assert Z not in vus
        vus.add(Z)
        if Z is None:
            symbole, signe = 1, chi(2)
        else:
            x, y = Z
            symbole = chi(x) if x else chi(2)
            signe = chi(x*pow(4*B, -1, q) - 1)
        assert symbole == chi(2*B) and signe in (-1, 1)
        j = (1+b*i) % 7
        compte[j] += 1
        sommes[j] += signe
        Z = plus(Z, W, q)
    assert Z == P and compte == [m]*7
    assert sommes[1:] == sommes[:0:-1] and sommes[:4] == sommes_attendues

    # Deux comptages auxiliaires indépendants de la loi de groupe.
    # Pour la seconde quartique, aucun point rationnel à l'infini.
    t1 = -sum(chi(x*(2*x*x-1)) for x in range(q))
    t2 = 1 - sum(chi(x*(x+1)*(2*x*x-1)) for x in range(q))
    assert 2*sum(sommes) == chi(B)*(t2-t1)
    print(q, "G", G, "indices", L, "pas", pas, W, "ordre", len(vus),
          "sommes", sommes, "traces", t1, t2)
    if q in PILOTES:
        assert sum(sommes) % 7
    return L, m, sommes

assert plus((4, 4), (4, 1), 5) is None
assert [(8*B*d*d*pow(c*c,-1,5)%5, 8*B*B*d*v*pow(c**3,-1,5)%5)
        for d,c,v in [(3,19,1),(747,2701,14849)]] == [(4,4),(4,1)]

donnees = {
    1301: ligne(1301, "P+Q", CIBLE, [-29, -3, 13, 7]),
    42853: ligne(42853, "6P", CIBLE, [49, -9, -9, -57]),
    13: ligne(13, "6P", (1,5,1), [-1,-1,-1,1]),
    181: ligne(181, "6Q", (1,6,1), [1,1,3,1]),
    349: ligne(349, "6P", (1,6,4), [-17,-5,-1,3]),
    1693: ligne(1693, "6P", (1,0,1), [-9,-5,-5,11]),
}
assert all(gcd(donnees[q][1], donnees[r][1]) == 1 for q,r in combinations(donnees,2))
X, Y = (donnees[q][2][:4] for q in PILOTES)
M = [[1,x,y,x*y] for x,y in zip(X,Y)]
D = det(M)
D3 = det([M[i][:3] for i in (0,2,3)])
assert D == -1603584 and D3 != 0
print("Déterminants, quatre classes puis lignes 0,2,3 et colonnes 1,x,y", D, D3)

def profil(primes, coeff, signes):
    """Nombre de réalisations d'un mot par valeur de n en F7."""
    V = [donnees[q][0] for q in primes]
    assert len(V) == len(coeff) == len(signes)
    assert all(c % 7 for c in coeff)
    assert tuple(sum(c*t for c,t in zip(coeff,col)) % 7 for col in zip(*V)) == CIBLE
    # Le rang et les coefficients tous non nuls impliquent la minimalité.
    assert len({tuple(sum(c*t for c,t in zip(lam,col)) % 7 for col in zip(*V))
                for lam in product(range(7),repeat=len(V))}) == 7**len(V)
    f = [0]*7
    for b in product(range(7),repeat=len(V)):
        j = sum(c*t for c,t in zip(coeff,b)) % 7
        f[j] += prod((donnees[q][1] + s*donnees[q][2][i])//2
                     for q,s,i in zip(primes,signes,b))
    assert f[1:] == f[:0:-1]
    return f[:4]

def survie(f):
    # La masse a priori des classes ±j vaut (1,2,2,2)/7.
    # L'effacement exige j=1 et y a probabilité 7/16.
    return 1 - F(7*f[1], 8*(2*sum(f)-f[0]))

def avec_plus_1301(f):
    return [(93+x)*m//2 for x,m in zip(X, f)]

paire = profil((349,1693), (4,4), (1,1))
assert paire == [4624,4560,4492,4596] and survie(paire) == F(7,8)
for mot in product((1,-1),repeat=2):
    assert survie(profil((349,1693), (4,4), mot)) == F(7,8)
u = survie(avec_plus_1301([1]*4))
v = survie(avec_plus_1301(paire))
assert (u,v,v-u) == (F(2309,2624), F(43819,49804), F(-4095,32671424))
print("Paire ++", paire, "survie sans pilote", survie(paire))
print("Survie sous +1301 seul puis avec ++ et écart", u,v,v-u)
trio = profil((13,181,349), (3,1,4), (1,1,1))
assert trio == [1092,1112,1118,1100] and survie(trio) == F(6779,7752)
print("Trio +++", trio, "survie", survie(trio))
print("Contrôles des deux signes auxiliaires réussis.")

