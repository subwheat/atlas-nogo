#!/usr/bin/env python3
# PF3 / FA54 : partenaires de Farey, extension A de ChatGPT (enfants par differences de carres, c < 10^10).
# Execution independante par Claude. Bibliotheque standard seule.
#   usage : pf3_v01.py HITS [LISTE]
#   HITS  : data/v51_hits_c3e7.txt        (lignes "a b c rad")
#   LISTE : liste normalisee de de Smit   (lignes "rang qualite a b c", entiers decimaux) - optionnelle
# Sans LISTE : temoin 1 (controle positif des inversions) et voie B de FA53 (decompte direct), seulement.
# Avec LISTE : validation ligne a ligne, voie C (extension A), voie A de FA53, concordances.
import sys, json, random
from math import gcd, isqrt, log

# ---------- arithmetique ----------
NP = 200000
_c = bytearray([1]) * (NP + 1); _c[0:2] = b"\x00\x00"
for _p in range(2, isqrt(NP) + 1):
    if _c[_p]:
        _c[_p * _p::_p] = bytearray(len(_c[_p * _p::_p]))
PR = [p for p in range(NP + 1) if _c[p]]

def est_premier(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):   # deterministe sous 3,3*10^24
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

def _rho(n):
    if n % 2 == 0:
        return 2
    rnd = random.Random(n)
    while True:
        y, c, m = rnd.randrange(1, n), rnd.randrange(1, n), 128
        g, r, q = 1, 1, 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(m, r - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = gcd(q, n); k += m
            r *= 2
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(abs(x - ys), n)
        if g != n:
            return g

def facteurs(n):
    """Ensemble des facteurs premiers de n >= 1."""
    S = set()
    for p in PR:
        if p * p > n:
            break
        if n % p == 0:
            S.add(p)
            while n % p == 0:
                n //= p
    if n > 1:
        pile = [n]
        while pile:
            m = pile.pop()
            if m == 1:
                continue
            if m <= NP * NP or est_premier(m):
                S.add(m)
                continue
            r = isqrt(m)
            if r * r == m:
                pile.append(r)
                continue
            g = _rho(m)
            pile += [g, m // g]
    return S

def rad(n):
    r = 1
    for p in facteurs(n):
        r *= p
    return r

# ---------- cartes ----------
def enfants_dc(a, b):
    """Differences de carres (proposition 2 de la note) : (a^2, cd, b^2), (a^2, bu, c^2), (b^2, av, c^2)."""
    c = a + b
    out = []
    for p, q in ((a, b), (a, c), (b, c)):
        A, B, Z = p * p, q * q - p * p, q * q
        out.append((min(A, B), max(A, B), Z))
    return out

def parents_dc(A, B, Z):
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

def enfants_tw(a, b):
    """Tente, W2, W4 (FA53), reduits."""
    c = a + b
    out = []
    for sq, prod, s in (((b - a) ** 2, 4 * a * b, c * c), (b * b, 4 * a * c, (2 * a + b) ** 2), (a * a, 4 * b * c, (a + 2 * b) ** 2)):
        g = gcd(sq, prod)
        out.append((min(sq, prod) // g, max(sq, prod) // g, s // g))
    return out

def parents_tw(A, B, C):
    res = set()
    w = isqrt(C)
    if w * w != C:
        return res
    for leg in (A, B):
        u = isqrt(leg)
        if u * u != leg:
            continue
        cands = [(w - u, w + u), tuple(sorted((2 * u, w - u)))]
        if (w - u) % 2 == 0:
            h = (w - u) // 2
            cands += [(h, (w + u) // 2), tuple(sorted((u, h)))]
        for a, b in cands:
            if 0 < a < b and gcd(a, b) == 1 and (A, B, C) in enfants_tw(a, b):
                res.add((a, b))
    return res

# ---------- tests ----------
def examen(a, b):
    """Pour t = (a, b, a+b) avec 3 ne divisant pas b - a : hit(t), hit(F(t)), qualites."""
    c = a + b
    d, u, v = b - a, a + c, b + c
    R = rad(a) * rad(b) * rad(c)
    S = rad(d) * rad(u) * rad(v)
    return {"t": [a, b, c], "F": [d, u, v], "R": R, "S": S, "hit_t": R < c, "hit_F": S < v,
            "q_t": round(log(c) / log(R), 5), "q_F": round(log(v) / log(S), 5)}

def main():
    hits_path = sys.argv[1]
    liste_path = sys.argv[2] if len(sys.argv) > 2 else None
    out = {"programme": "pf3_v01.py"}

    H = []
    for ligne in open(hits_path, encoding="utf-8"):
        if ligne.startswith("#") or not ligne.strip():
            continue
        a, b, c, r = map(int, ligne.split())
        assert a + b == c and 0 < a < b and gcd(a, b) == 1
        assert rad(a) * rad(b) * rad(c) == r and r < c, (a, b, c)        # le fichier de hits est recontrole
        H.append((a, b, c))
    out["hits"] = {"n": len(H), "cmax": max(h[2] for h in H), "n_c_le_1e6": sum(1 for h in H if h[2] <= 10 ** 6)}
    D = [(a, b, c) for a, b, c in H if (b - a) % 3 != 0]
    out["hits"]["n_3_ne_divise_pas_d"] = len(D)
    out["hits"]["n_3_ne_divise_pas_d_c_le_1e6"] = sum(1 for h in D if h[2] <= 10 ** 6)

    # Temoin 1 : controle positif des deux inversions
    ok_dc = ok_tw = n_tw = 0
    for a, b, c in D:
        ok_dc += all((a, b) in parents_dc(*e) for e in enfants_dc(a, b))
        if c >= 256:
            n_tw += 1
            ok_tw += all((a, b) in parents_tw(*e) for e in enfants_tw(a, b))
    out["temoin1"] = {"differences_de_carres": [ok_dc, len(D)], "tente_W2_W4_c_ge_256": [ok_tw, n_tw],
                      "passe": ok_dc == len(D) and ok_tw == n_tw}

    # Voie B de FA53 : decompte direct sur les hits
    SB, meilleur = [], None
    for a, b, c in D:
        e = examen(a, b)
        assert e["hit_t"]
        if e["hit_F"]:
            SB.append(e)
        if meilleur is None or e["q_F"] > meilleur["q_F"]:
            meilleur = e
    out["voie_B"] = {"departs": len(D), "paires": SB, "n_paires": len(SB),
                     "n_paires_c_le_1e6": sum(1 for e in SB if e["t"][2] <= 10 ** 6),
                     "meilleur_partenaire": meilleur}

    if liste_path:
        L, rangs, echecs = [], [], []
        for ligne in open(liste_path, encoding="utf-8"):
            if ligne.startswith("#") or not ligne.strip():
                continue
            rg, q, a, b, c = ligne.split()
            rg, a, b, c = int(rg), int(a), int(b), int(c)
            qr = log(c) / log(rad(a) * rad(b) * rad(c))
            if not (a + b == c and 0 < a < b and gcd(a, b) == 1 and abs(qr - float(q)) <= 1e-4):
                echecs.append(rg)
            L.append((a, b, c)); rangs.append(rg)
        out["liste"] = {"n": len(L), "rangs_contigus": rangs == list(range(1, len(L) + 1)), "lignes_en_echec": echecs,
                        "n_somme_lt_1e20": sum(1 for t in L if t[2] < 10 ** 20), "n_somme_lt_1e18": sum(1 for t in L if t[2] < 10 ** 18),
                        "validee": not echecs and rangs == list(range(1, len(L) + 1))}
        def voie(parents_f, plafond_somme, cmin, cmax):
            forme, table, paires = 0, [], []
            for A, B, Z in L:
                if Z >= plafond_somme:
                    continue
                P = parents_f(A, B, Z)
                forme += bool(P)
                for a, b in sorted(P):
                    if (b - a) % 3 == 0:
                        table.append({"enfant": [A, B, Z], "t": [a, b, a + b], "ecarte": "3 divise b - a"})
                        continue
                    e = examen(a, b); e["enfant"] = [A, B, Z]
                    table.append(e)
                    if e["hit_t"] and e["hit_F"] and cmin <= a + b < cmax:
                        paires.append(e)
            return {"lignes_de_forme_enfant": forme, "parents": table, "paires": paires, "n_paires": len(paires)}
        out["voie_C_extension_A"] = voie(parents_dc, 10 ** 20, 3, 10 ** 10)
        out["voie_A_FA53"] = voie(parents_tw, 10 ** 18, 256, 5 * 10 ** 8)
        cle = lambda e: tuple(e["t"])
        sC = {cle(e) for e in out["voie_C_extension_A"]["paires"]}
        sA = {cle(e) for e in out["voie_A_FA53"]["paires"]}
        sB = {cle(e) for e in SB}
        out["temoin2"] = {
            "C_vide_c_le_1e6": not any(t[2] <= 10 ** 6 for t in sC),
            "B_vide_c_le_1e6": not any(t[2] <= 10 ** 6 for t in sB),
            "C_egale_B_sur_c_le_3e7": {t for t in sC if t[2] <= 3 * 10 ** 7} == sB,
            "C_egale_A_sur_256_a_5e8": {t for t in sC if 256 <= t[2] < 5 * 10 ** 8} == sA}
        out["temoin2"]["passe"] = all(out["temoin2"].values())
    print(json.dumps(out, ensure_ascii=False, indent=1))

if __name__ == "__main__":
    main()
