# PREREG V37 — recompte de l'« effet Mpemba » du manuscrit de l'autre assistant (§ 6.2), trois témoins

Écrit par Claude le 10 décembre 2026, scellé à 15:53 (Paris), avant tout calcul de dynamique. Source : manuscrit collé par Julien à 15:48:57 (gel journal/julien_1548_…, sha256 3a7f999e…), § 6.2. Demande relayée par le coordinateur : « Recompte aussi le Mpemba avant toute intégration ». Le code de l'autre assistant (reproduce_papier_c.py) n'est pas disponible : la construction est reconstruite d'après le texte.

## 1. Construction (calibrée avant scellé, sans regarder aucune dynamique)
- Coquille c ∈ [400, 800], a < b, pgcd(a, c) = 1 : N = 73 116 (= le texte).
- Graphe : triplets triés par a/c (« l'équateur de Farey ») ; chaque triplet relié à ses voisins de rang ±1, ±2, ±3, ±4 (degré 8, symétrique, moins aux deux bouts). Calibrage : pas moyen |Δv_g| entre rangs voisins = 0,00968 (le texte : 0,0097).
- Noyau de Metropolis : proposition 1/8 vers chaque voisin existant, acceptation min(1, π_j/π_i), reste sur place sinon. π = équilibre en (h_g, h_b) = (0,25 ; 2,00) : π_i ∝ exp(h_g X1 + h_b X2), X1 = −ln(abc), X2 = ln(abc/rad). P_{t+1} = M P_t, exactement (matrice creuse).
- États initiaux : « gaz chaud » = équilibre en (0 ; 0) (loi uniforme) ; « liquide tiède » = équilibre en (1,30 ; 0,90) ; « HDL vitreux » = équilibre en (1,8 ; 0,2).

## 2. Chiffres recomptés et tolérances
D_KL(P(0) ‖ π) = 10,871 et 6,291 (± 0,01) ; ⟨u⟩(0) = 2,441 et 1,436 (± 0,005) ; croisement des D_KL à t* = 210 (± 5 pas) ; à t = 3500 : D_KL 4,412 ; 5,037 ; 7,705 (HDL) (± 0,01) ; ⟨u⟩(3500) = 1,704 et 1,235 (± 0,005). ⟨H_cold⟩ (+1,14 ; −7,42 ; −8,33 ; −10,09) : définition absente du texte, rapporté pour deux lectures (H = −(h_g X1 + h_b X2) au bain, et la même centrée sur sa moyenne à l'équilibre). Hors tolérance = non reproduit.

## 3. Témoins (critères tueurs fixés avant)
- WM1, famille à un paramètre (définition de Lu et Raz, PNAS 2017 : même hamiltonien, températures différentes). États initiaux = équilibre en h = s·(0,25 ; 2,00), s ∈ {0 ; 0,1 ; … ; 0,9}. Si aucune paire s1 < s2 (s1 plus chaud) ne voit le plus chaud passer sous le plus tiède en D_KL avant t = 3500, la lecture « effet Mpemba » est TUÉE pour ce noyau : le croisement du texte compare deux états qui ne sont pas sur une même famille de températures (le point (1,30 ; 0,90) n'est pas sur la droite du bain).
- WM2, ordre de Farey contre ordre au hasard. Même graphe (rangs ±1 à ±4) sur 3 permutations aléatoires des triplets (graines 37, 38, 39). Si le croisement gaz chaud / liquide tiède a lieu avant t = 3500 pour au moins 2 des 3 permutations, la lecture « la géométrie de Farey fait l'effet » est TUÉE.
- WM3, « définitivement ». Borne inférieure du temps de relaxation par le quotient de Rayleigh (t_rel ≥ Var_π(f) / E(f, f), f = rang dans l'ordre de a/c) et prolongement de la dynamique jusqu'à t = 35 000. Si t_rel ≥ 35 000 ou si l'ordre des D_KL s'inverse de nouveau avant t = 35 000, le mot « définitivement » n'est pas soutenu.

## 4. Paris de Claude (avant calcul)
- P1 : les chiffres de § 2 sont reproduits (construction bien identifiée).
- P2 : WM1 tue la lecture « effet Mpemba ».
- P3 : WM2 tue la lecture « géométrie de Farey ».
- P4 : WM3 : t_rel ≥ 35 000.

## 5. Hors plan
Le « recuit en temps fini » (τ = 600 sur R6, −1,4 % de travail dissipé) n'est pas recompté ici : son protocole (travail en temps discret, chemin, cadence) n'est pas défini dans le texte.
