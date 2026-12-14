#!/usr/bin/env python3
# PF3 / FA54 : decodage de la table « The 241 known triples with q>1.4 » de B. de Smit (copie HTML).
#   usage : pf3_liste_v01.py PAGE.html SORTIE.txt
# Sortie : une ligne "rang qualite_affichee a b c" par triplet, entiers decimaux, dans l'ordre de la page.
# Chaque cellule est un produit de facteurs p ou p<sup>e</sup>, separes par &#x200B; (et &middot;).
# Un facteur ecrit BIG est retrouve par a + b = c et doit etre premier.
import re, sys
from math import gcd

def est_premier(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True

def cellule(txt):
    """Rend (produit des facteurs connus, nombre de facteurs BIG, liste des bases)."""
    txt = txt.replace("&middot;", "").strip()
    prod, big, bases = 1, 0, []
    for tok in txt.split("&#x200B;"):
        tok = tok.strip()
        if tok == "BIG":
            big += 1
            continue
        m = re.fullmatch(r"(\d+)(?:<sup>(\d+)</sup>)?", tok)
        if not m:
            raise ValueError("facteur illisible : %r" % tok)
        p, e = int(m.group(1)), int(m.group(2) or 1)
        prod *= p ** e
        bases.append(p)
    return prod, big, bases

def main():
    h = open(sys.argv[1], encoding="utf-8").read()
    i0 = h.index('<table class="abc">')
    t = h[i0:h.index("</table>", i0)]
    lignes = t.split("<tr")[2:]                      # [0] avant la table, [1] en-tete
    out, notes = [], []
    for k, l in enumerate(lignes, 1):
        c = [x.split(">", 1)[1] for x in l.split("<td")[1:]]
        assert len(c) == 9, (k, len(c))
        rang, q = int(c[0]), c[1].strip()
        assert rang == k, (rang, k)
        vals = [cellule(x) for x in c[6:9]]
        nb_big = sum(v[1] for v in vals)
        a, b, cc = (v[0] for v in vals)
        if nb_big:
            assert nb_big == 1, k
            if vals[2][1]:
                B, r = divmod(a + b, cc); cc *= B
            elif vals[1][1]:
                B, r = divmod(cc - a, b); b *= B
            else:
                B, r = divmod(cc - b, a); a *= B
            assert r == 0 and est_premier(B), (k, B)
            notes.append("ligne %d : BIG = %d (premier)" % (k, B))
        for v in vals:
            for p in v[2]:
                assert p == 1 or est_premier(p), (k, p)   # chaque base affichee est un nombre premier (ou 1)
        assert a + b == cc and 0 < a < b and gcd(a, b) == 1, k
        out.append("%d %s %d %d %d" % (rang, q, a, b, cc))
    open(sys.argv[2], "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
    print(len(out), "lignes ;", " ; ".join(notes))

if __name__ == "__main__":
    main()
