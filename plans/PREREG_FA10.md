# PREREG FA10 — l'excès moyen de la ligne dyadique vaut-il exactement ln 2 ?

Scellé le 2026-12-12 à 09:24 (Paris), avant le calcul. Demande de Julien (09:23, « lance les deux »). Contexte : fiche T5 de la note familles_abc (papier_C/familles_abc/T5_T8/), excès moyen ≈ 0,687 sur n ≤ 200 000, proche de ln 2 ≈ 0,693.

## Objet
Ligne D_n = (V_n², 7U_n², 2^(n+2)), suite de Lucas (u, v) = (1, 2). Excès E_n = log(c / rad abc) = A_n + log G'_2n + Ω_n − ½ log 7, où A_n = −log|sin 2nθ| (θ = arctan √7), G'_2n = produit des p^(v_p(2n)) sur les premiers impairs p | 2n avec z(p) | 2n (z = rang d'apparition, z(7) = 7), Ω_n = terme de Lucas–Wieferich.

## Prédiction exacte (calcul de densité, spéculation jusqu'à vérification)
Moyenne limite c* = ln 2 + S + L − ½ log 7, avec
- ln 2 = moyenne de A_n (si 2nθ/π est équiréparti) ;
- S = Σ_{p impair} log p / ((p − 1)·z'_p), z'_p = z(p)/pgcd(z(p), 2) pour p ≠ 7, z'_7 = 1 ;
- L = contribution des Lucas–Wieferich ; avec le seul connu sous 10^11 (96 479, z = 48 240) : L ≈ log 96 479 / 24 120.
Donc « c* = ln 2 » équivaut à S + L = ½ log 7.

## Calcul
S tronqué à p ≤ 10^6 et p ≤ 10^7 (rang z(p) exact, programme C) ; l'écart entre les deux estime la queue. Contrôle : la moyenne empirique M(200 000) de T5 doit être proche de c*, à la dérive de convergence près.

## Critère
TUÉE (« ln 2 n'est qu'une coïncidence ») si |S + L − ½ log 7| > max(10⁻³, 10 × écart(10^6 → 10^7)).
SURVIT (« ln 2 structurel ») sinon.
Pari de Claude : TUÉE.
