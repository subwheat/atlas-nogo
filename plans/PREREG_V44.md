# PREREG V44 : « bornes paires en creux » sur les hits (10 déc. 2026, avant tout calcul)
Idée de Julien (23:33) : lire rad(abc) en creux par les nombres pairs voisins des premiers.
Fait déjà établi (calcul, pas mesure) : (1, p-1, p) et (1, p, p+1) avec p premier ne sont jamais des hits (rad >= 2p > c).
Version qui survit : le terme pair d'un hit, et la part de 2 dans l'économie de radical.

Données : code/v40/v40_catalogue_hits_c1e6.txt (1 269 hits, c <= 10^6).
Nul : pour chaque hit, 200 triplets (a', c-a', c) de même c, a' tiré uniformément dans [1, c/2), pgcd(a', c) = 1. Graine 44.
Économie du premier p : S_p = (v_p(abc) - 1)^+ * ln p. Économie totale S = ln(abc) - ln rad(abc).
Mesures :
 M1  R_p = moyenne S_p (hits) / moyenne S_p (nul), p = 2, 3, 5, 7.
 M2  part moyenne de 2 : S_2 / S chez les hits.
 M3  familles de Julien du terme pair (A : 2^k ; B : 2^k * q ; C_w : w premiers impairs distincts), hits contre nul.
 M4  v_2 du terme pair : moyenne, hits contre nul (nul géométrique attendu ~ 2 si le terme pair est a' ou b').
Paris :
 P1  R_2 > R_3 (2 plus enrichi que 3). Test tueur de « 2 est spécial » : rapport R_2/R_3 <= 1 (IC bootstrap 95 % sur les hits, 2 000 tirages).
 P2  A + B surreprésentées chez les hits d'un facteur >= 3.
 P3  part moyenne de 2 dans S chez les hits > 50 %.
