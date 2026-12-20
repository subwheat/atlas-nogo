# Controle numerique (PARI) de l'enonce : pour chaque depart, L(E_n, 1) = 0 (Coates-Wiles, contraposee),
# et ordre d'annulation >= 2 quand le signe vaut +1 (n = 1, 2, 3 mod 8).
import csv, sys
from math import isqrt
import cypari2
pari = cypari2.Pari(); pari.allocatemem(2*10**9); pari.set_real_precision(19)
def sqfree(m):
    s, f = 1, 2
    while f*f <= m:
        e = 0
        while m % f == 0: m //= f; e += 1
        if e % 2: s *= f
        f += 1
    return s * m
# Corps Q(sqrt(-22)) : les deux departs (13, 9) et (19, 3) sont-ils independants ?
n = 154; E = pari.ellinit([0, 0, 0, -n*n, 0])
S1 = [pari(f"{n*88}/81"), pari(f"{n*n*1*13*2}/729")]
S2 = [pari(f"{n*352}/9"), pari(f"{n*n*7*19*4}/27")]
assert pari.ellisoncurve(E, S1) and pari.ellisoncurve(E, S2)
M = pari.ellheightmatrix(E, [S1, S2])
print(f"E_154 : signe {pari.ellrootno(E)}, ordre d'annulation {pari.ellanalyticrank(E)[0]}, determinant de la matrice des hauteurs de S(13,9), S(19,3) = {pari.matdet(M)}")
sys.stdout.flush()
deps = [(int(r['c']), int(r['d'])) for r in csv.DictReader(open(sys.argv[1]))]
vus = {}
for c, d in deps:
    D = sqfree(c*c - d*d); n = 7*D
    if n not in vus: vus[n] = (c, d, D)
ns = sorted(vus)[:int(sys.argv[2])]
bilan = {}; ecarts = []
for n in ns:
    c, d, D = vus[n]
    E = pari.ellinit([0, 0, 0, -n*n, 0])
    u = isqrt((c*c - 2*d*d)//7); w = isqrt((c*c - d*d)//D)
    S = [pari(f"{n*(c*c - d*d)}/{d*d}"), pari(f"{n*n*u*c*w}/{d**3}")]
    assert pari.ellisoncurve(E, S)
    assert int(pari.ellorder(E, S)) == 0          # ordre infini
    eps = int(pari.ellrootno(E)); r = int(pari.ellanalyticrank(E)[0])
    attendu = 2 if eps == 1 else 1
    bilan[(eps, r)] = bilan.get((eps, r), 0) + 1
    print(f'  n = {n} ({n % 8} mod 8) : signe {eps:+d}, ordre {r}', flush=True)
    if r < attendu: ecarts.append((n, eps, r))
print(f"{len(ns)} plus petits n distincts (H = fichier {sys.argv[1].split('_')[-1]}) : point d'ordre infini verifie partout")
print("  (signe, ordre d'annulation de L en s = 1) : nombre de courbes")
for k in sorted(bilan): print(f"    {k} : {bilan[k]}")
print("  ecarts a l'enonce :", ecarts if ecarts else "aucun")
