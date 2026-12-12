# PREREG T4 — premiers de Wieferich de Lucas pour (u, v) = (1, 2)

Scellé le 2026-12-12 à 07:38 (Paris), avant tout calcul au-delà de 10^6. Auteur : Claude, GO de Julien (07:37, « go »).

## Question
Sur la ligne dyadique D_n = (V_n², 7U_n², 2^(n+2)), le terme de défaut ne grossit que par les premiers p ≠ 2, 7 tels que p² | U_{p−(−7/p)} (« Lucas–Wieferich de (1, 2) », LW). Lesquels existent jusqu'à X = 10^9 (puis plus loin sur le Mac) ?

## Méthode
- Crible segmenté ; pour chaque premier p ∉ {2, 7}, e = p − (−7/p) ; U_e mod p² par puissance de la matrice [[1, −2], [1, 0]] en arithmétique 128 bits. LW ⇔ U_e ≡ 0 (mod p²).
- Pour chaque LW trouvé : rang z(p) (plus petit diviseur d de e avec p | U_d), r = v_p(U_z), et la marge maximale qu'il apporte à la qualité au premier indice touché, n* = z/2 si z pair, sinon z : m(p) = (r − 1)·log p / ((n* + 2)·log 2) (borne haute de la contribution LW à q − 1, autres termes non comptés).
- Contrôles : C1 retrouver 96 479 et aucun autre sous 10^6 (déjà vu en Python) ; C2 compter les premiers testés et comparer à π(X) ; C3 recalculer chaque LW trouvé par PARI (indépendant).

## Prédiction (heuristique standard 1/p, spéculation)
Nombre attendu de LW dans ]10^6, X] ≈ ln(ln X / ln 10^6) : 0,41 jusqu'à 10^9 ; 0,61 jusqu'à 10^11. Pari de Claude : 0 nouveau jusqu'à 10^9.

## Critère de mort (point 3 de l'énoncé visé, « en pratique »)
TUÉ si un LW trouvé a m(p) ≥ 0,01 (il ferait monter la qualité d'au moins 0,01 sur la ligne). SURVIT sinon. Un LW avec r ≥ 3 est signalé à part, quel que soit m(p).
