# Etape 22, suite : le corps d'un depart et la courbe des nombres congruents.
# Pour chaque depart (c, d), c^2 - 2 d^2 = 7 u^2, c^2 - d^2 = D w^2 (D sans facteur carre).
# Identite : (c^2-d^2)(c^2-2d^2)c^2 = 7 D (u w c)^2, donc (x, y) = (c^2-d^2, u w c)
# est sur 7 D y^2 = x^3 - d^4 x, avec y != 0.
# On verifie l'identite sur tous les departs, on calcule n = partie sans carre de 7 D,
# on classe n modulo 8, et on applique le critere de Tunnell (sens inconditionnel :
# n congruent => egalite des deux comptes).
import csv, sys, math
from collections import Counter, defaultdict

def sqfree_part(n):
    s, f = 1, 2
    while f * f <= n:
        e = 0
        while n % f == 0:
            n //= f; e += 1
        if e % 2: s *= f
        f += 1 if f == 2 else 2
    return s * n

def tunnell_ok(n):
    # n sans facteur carre. Renvoie True si les deux comptes de Tunnell sont egaux.
    if n % 2:
        A = B = 0
        zmax = int(math.isqrt(n // 8)) + 1
        for x in range(-int(math.isqrt(n // 2)) - 1, int(math.isqrt(n // 2)) + 2):
            for y in range(-int(math.isqrt(n)) - 1, int(math.isqrt(n)) + 2):
                r = n - 2 * x * x - y * y
                if r < 0: continue
                if r % 8 == 0:
                    z2 = r // 8; z = math.isqrt(z2)
                    if z * z == z2: A += 1 if z == 0 else 2
                if r % 32 == 0:
                    z2 = r // 32; z = math.isqrt(z2)
                    if z * z == z2: B += 1 if z == 0 else 2
        return A == 2 * B
    m = n // 2
    A = B = 0
    for x in range(-int(math.isqrt(m // 4)) - 1, int(math.isqrt(m // 4)) + 2):
        for y in range(-int(math.isqrt(m)) - 1, int(math.isqrt(m)) + 2):
            r = m - 4 * x * x - y * y
            if r < 0: continue
            if r % 8 == 0:
                z2 = r // 8; z = math.isqrt(z2)
                if z * z == z2: A += 1 if z == 0 else 2
            if r % 32 == 0:
                z2 = r // 32; z = math.isqrt(z2)
                if z * z == z2: B += 1 if z == 0 else 2
    return A == 2 * B

H = int(sys.argv[1]); TMAX = int(sys.argv[2])
deps = []
with open(sys.argv[3]) as f:
    for row in csv.DictReader(f):
        deps.append((int(row['c']), int(row['d'])))
classes = Counter(); par_corps = defaultdict(list); nT = 0; okT = 0
for c, d in deps:
    u2 = (c * c - 2 * d * d) // 7
    u = math.isqrt(u2); assert 7 * u * u == c * c - 2 * d * d
    D = sqfree_part(c * c - d * d)
    w2 = (c * c - d * d) // D; w = math.isqrt(w2); assert w * w == w2
    x = c * c - d * d; y = u * w * c
    assert 7 * D * y * y == x ** 3 - d ** 4 * x and y != 0
    n = sqfree_part(7 * D)
    classes[n % 8] += 1
    par_corps[D].append((c, d))
    if n <= TMAX:
        nT += 1; okT += tunnell_ok(n)
print(f"H = {H} : {len(deps)} departs, {len(par_corps)} corps, identite verifiee sur tous")
print("n = sansCarre(7D) modulo 8 :", dict(sorted(classes.items())))
pos = sum(v for k, v in classes.items() if k in (1, 2, 3)); neg = sum(v for k, v in classes.items() if k in (5, 6, 7))
print(f"  signe + (1,2,3 mod 8) : {pos} ; signe - (5,6,7 mod 8) : {neg}")
print(f"Tunnell (n <= {TMAX}) : {okT} egalites sur {nT} departs testes")
multi = {D: v for D, v in par_corps.items() if len(v) > 1}
cm = Counter(sqfree_part(7 * D) % 8 for D in multi)
print(f"corps a plusieurs departs : {len(multi)} ; classes de n mod 8 :", dict(sorted(cm.items())))
pm = sum(v for k, v in cm.items() if k in (1, 2, 3)); print(f"  signe + : {pm} ; signe - : {len(multi) - pm}")
print("plus petits n :", sorted(set(sqfree_part(7 * D) for D in par_corps))[:25])
