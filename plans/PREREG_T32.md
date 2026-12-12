# PREREG — Tour 32 : le trou trie-t-il plus que son motif sur les couloirs ? (creusement cohérent sur F_6, dipôle apparié en témoin)

Claude, 10 décembre 2026, écrit entre 13:09 et le scellé (heure dans SHA256_PREREG_T32.txt). GO : Claude ; Julien informé au scellé. Objections de Grok lues à 13:09 (journal/papierC_T32_objections_grok_1307_lue_1309_2026-12-10.txt), toutes prises : (1) le dipôle d'une arête trie aussi, selon un autre motif, donc « trier sans exclure » ne discrimine pas ; (2) le bon témoin est un dipôle apparié, π sur M → (2,5) et M → (3,1), qui reproduit sur les couloirs exactement le motif du trou (π sur les 4 paires croisées, 0 sur les 2 paires de même losange) avec un flux π sur deux faces ; (3) graines neuves, 300, et un seuil de non-conclusion fixé avant.
Origine : observation exploratoire du tour 31 (fiche T31 §4 E1, §8 ; graines 0 à 29, qui ne sont PAS réutilisées).
Statut avant le test : rien n'a été calculé avec 300 graines, ni avec un dipôle apparié, ni avec le dipôle d'une arête en creusement cohérent.

## 1. Définitions (tours 29 et 31 inchangées)
- Creusement cohérent : signal |j_e|, j(u→v) = −2 Im(H_uv X_vu), Γ du kit (1e-6, +0,5 en M, +1 en O), aucun nœud bloqué, H = build_H(J / max J, θ) avec la phase ; kit : F_6, M = (1, 0), O = (1, 2), B_tot = 36, J_cap = 18/K, α = 1,8, η = 0,15, D_diff = 0,01, 150 pas, bruit 1 ± 0,08 (default_rng(graine)), water-filling.
- Quatre conditions : (a) k0 : θ = 0 ; (b) k6 : connexion plate du plan (h1 = 0 sur la classe g1 = (−4, 2), h2 = π sur g2 = (−2, −2), coordonnées dir ; holonomies 0, 0, π, π sur B0 à B3 du tour 31 ; flux nul sur les 24 triangles) ; (c) dip2 : dipôle apparié, θ = π sur M → (2, 5) et sur M → (3, 1) (flux π sur 2 triangles, 0 ailleurs) ; (d) dip1 (secondaire) : θ = π sur M → (0, 1) seul (flux π sur 2 triangles). Contrôle imprimé : nombre de triangles à flux ≡ π par condition : 0, 0, 2, 2.
- Graines 100 à 399 (300, neuves) ; K = 3 et 4 (J_cap = 6 et 4,5).
- Couloir creusé : J > 0,8 J_cap sur ses deux arêtes ; n_c ; paire croisée / même losange parmi les graines à n_c = 2 ; usage d'un couloir = graines où il est creusé / total des couloirs creusés de la condition ; I₂ (partition par le compteur, même phase que le creusement).
- Tests : Fisher exact bilatéral sur la table croisée / même losange ; une comparaison est NON CONCLUANTE si l'une des deux conditions a moins de 15 paires (fixé avant, demande de Grok).

## 2. Prédictions (SPÉCULATIONS) et paris, à chaque K séparément
- P1 (le trou trie) : k6 : croisées ≤ 5 % des paires ; k0 : entre 35 et 65 % ; Fisher k6 contre k0 : p < 0,01. Pari 65 %.
- P2 (le trou n'exclut aucun couloir) : k6 : usage de chaque couloir entre 15 et 35 %. Pari 60 %.
- P3 (le dipôle apparié fait pareil : CRITÈRE DE GROK) : dip2 : croisées ≤ 5 % ; Fisher dip2 contre k6 : p ≥ 0,05 ; et la part de graines à n_c ≥ 1 diffère de celle de k6 de moins de 10 points. Pari 60 % que P3 TIENT, c'est-à-dire que le trou n'apporte rien de plus que son motif sur les couloirs (mon idée « le trou fait plus qu'un dipôle » meurt alors proprement).
- P4 (dipôle d'une arête, secondaire) : dip1 : usage du couloir (0, 1) < 10 % ; croisées ≥ 50 % des paires (les trois paires sans (0, 1) sont deux croisées et une même losange). Pari 60 %.
- Tueurs : P1 perdu (p ≥ 0,01 aux deux K, ou non concluant aux deux K) : « le trou trie les paires du creusement cohérent » tombe. P3 tenu : « le trou fait plus que son motif » tombe (attendu). P3 perdu avec P1 tenu : le creusement cohérent voit autre chose que les phases des boucles de couloirs (le flux des faces ou la platitude globale) : seul cas où le trou ferait « plus ».
- Lecture prévue : on dira seulement ce que les paris disent ; rien sur abc, M3, modèle standard.

## 3. Fichiers : code/t32/ (PREREG_T32.md, SHA256_PREREG_T32.txt, t32_run.py, t32_run_sortie.txt, t32_run_resultats.json, t32_heures.txt, SHA256SUMS_T32.txt). Réplication à l'aveugle de Grok demandée après.
