# PREREG — Tour 29 : le kit (K, I₂) sur le tore de Farey de résolution 6, avec le trou comme seule phase

Claude, 10 décembre 2026, écrit entre 12:10 et le scellé (heure dans SHA256_PREREG_T29.txt). GO de calcul : Claude (Julien informé avant le lancement).
Origine : conseil du texte collé par Julien à 10:21 (« priorité 2 : le kit, K = 1, I₂, sur les arêtes de Farey du tore de résolution 6 », carte de décision de 10:39 toujours sans réponse) ; demande du kit par Julien (11:03) ; question centrale de C (« tore creusé, K = 1, I₂ ») ; troisième correction de la v0.2 (« I₂ < 0 aussi par interférence de boucle ») ; tours 25 à 28 et 30 (le compteur du trou). Objections de Grok lues à 12:09 (journal/papierC_T29_objections_grok_1209_2026-12-10.txt) : issue (b) retenue, phase par tour du trou, partition par le compteur, témoin h = 0, icosaèdre en témoin secondaire, prédictions de forme.
Statut avant le test : ce n'est pas un théorème ; c'est une simulation du modèle du kit (chaîne de Lindblad stationnaire, Lyapunov, blocage) sur un autre graphe. Les paris portent sur le modèle.

## 1. Faits établis avant (code/t29/, 12:04 → 12:10, RÉSULTATS)
- F_6 : 12 sommets, 36 arêtes, 24 triangles, degré 6, caractéristique 0 ; diamètre 2 ; 36 paires voisines, 12 paires à distance 2 avec 3 couloirs, 18 avec 4. M = (1, 0), O = (1, 2) : 4 couloirs de 2 arêtes, milieux (0, 1), (1, 1), (2, 5), (3, 1) ; équateur (égale distance de graphe) = ces 4 et (1, 4), (3, 2).
- Boucles de deux couloirs : même losange ({(0,1), (1,1)} ou {(2,5), (3,1)}) : compteur (0, 0) ; losanges différents (4 paires) : compteur (2, 2) = −g2, norme 12, où g2 = (−2, −2) et g1 = (−4, 2) engendrent L. Les 16 routes minimales par (1, 4) ou (3, 2) ont 4 classes de compteur : ces deux sommets n'ont pas de classe unique.
- Le port du kit sur une liste d'arêtes (t29_lib.py) rejoue la table du kit sur son tore 6×6 octet pour octet (t29_regression_kit.py, 13,6 s).

## 2. Définitions (de Claude)
- Modèle : celui du kit, inchangé : creusement de Kirchhoff (α = 1,8, η = 0,15, D_diff = 0,01, 150 pas, bruit initial ±8 % de la graine), budget B_tot = 36 (J moyen 1 par arête), plafond J_cap = B_tot/(d_geo K) = 18/K, d_geo = 2 ; N_eff = exp(entropie des J) ; I₂ = pAB − pA − pB + p0 par Lyapunov (Γ = 1e-6, +0,5 en M, +1 en O, +2 sur les nœuds bloqués), J normalisés par leur maximum.
- Phase du trou : connexion plate θ(u → v) = f(dir(u, v)), f linéaire sur le réseau triangulaire (table des directions du tour 28), f(g1) = h1, f(g2) = h2. Flux nul sur les 24 triangles (vérifié). Holonomie d'une boucle = f(compteur) : les boucles de couloirs de losanges différents ont l'holonomie −h2, celles de même losange 0. Balayage principal : h1 = 0, h2 = 2πk/12, k = 0 à 11 (une phase par TOUR du trou, comme le demande Grok). Balayage de contrôle : h2 = 0, h1 = 2πk/12.
- Dipôle local (comparaison avec le kit) : phase π sur la seule arête M → (0, 1), rien ailleurs (= flux +π et −π sur les deux triangles qui bordent cette arête) ; h1 = h2 = 0.
- Partition par le compteur (Grok) : S_A = {(0, 1), (1, 1)}, S_B = {(2, 5), (3, 1)} ; (1, 4) et (3, 2) non bloqués. Partition intrinsèque (kit) : les deux sommets de l'équateur (6 sommets) les plus irrigués ouvrent S1 et S2, les autres se rattachent au plus proche (distance de graphe), égalité → la fente la moins remplie.
- Couloir creusé : ses deux arêtes portent J > 0,8·J_cap. n_c = nombre de couloirs creusés (0 à 4). Paire croisée : deux couloirs creusés de losanges différents.
- K ∈ {1, 1,5, 2, 3, 4} ; graines 0 à 29.
- Témoin secondaire : l'icosaèdre F_5 (12 sommets, 30 arêtes, degré 5), B_tot = 30, M = (1, 0), O à distance 2 (2 couloirs), d_geo = 2, J_cap = 15/K ; toute connexion plate y est triviale, donc seul h = 0 et le dipôle (phase π sur l'arête M → premier milieu) sont calculés.

## 3. Prédictions et paris
P1 (K = 1, J_cap = 18 : un seul couloir). n_c = 1 pour au moins 25 graines sur 30 ; |I₂| < 0,02 pour toutes les graines, tous les k et les deux partitions. Pari 75 %.
P2 (K = 2, J_cap = 9 : deux couloirs). n_c = 2 pour au moins 20 graines sur 30. Pari 60 %. Parts observées des paires croisées et de même losange : décrites, pas pariées.
P3 (le trou décide le signe). À K = 2, k = 6 (h2 = π), partition par le compteur, parmi les graines à n_c = 2 : I₂ < −0,02 pour toutes les paires croisées et I₂ > +0,02 pour toutes les paires de même losange. Pari 60 %. À k = 0 : I₂ ≥ −0,02 pour toutes les graines (aucune interférence destructive sans phase). Pari 70 %.
P4 (forme en k, Grok). À K = 2, la moyenne sur les graines de I₂(k) (partition par le compteur) est maximale en k = 0 et minimale en k = 6, et I₂(k) = I₂(12 − k) à 1e-9 près pour chaque graine (symétrie par conjugaison). Pari 80 % pour la symétrie, 65 % pour la forme.
P5 (contrôle : l'autre direction du trou). À K = 2, l'étendue de I₂ sur k pour le balayage en h1 est au moins dix fois plus petite que pour le balayage en h2 (moyennes sur les graines, partition par le compteur). Pari 65 %.
P6 (témoin, descriptif) : icosaèdre à K = 2 : I₂(h = 0) ≥ −0,02 pour toutes les graines (pari 65 %) ; dipôle : I₂ < −0,02 pour au moins la moitié des graines (pari 50 %, faible).
Test tueur (de Grok) : I₂(k) constant dans le bruit à K = 2 (étendue sur k inférieure à 0,02) : le trou ne compte pas, l'idée « le trou aide à creuser » est morte sous cette forme. Si P3 échoue mais P4 tient : le trou compte en moyenne, pas paire par paire ; la lecture « le compteur décide » tombe.

## 4. Ce que ce tour ne fait pas
Pas de couloir de 6 arêtes (le graphe est trop petit) ; pas de revêtement (objection de Grok : ce ne serait plus le même trou) ; la règle locale (verrou du tour 4) n'est pas touchée ; aucun lien avec abc ni M3 ; la phase est imposée, pas apprise.

## 5. Fichiers
code/t29/ : t29_graphe_F6.py, t29_trou_F6.py, t29_equateur_classes.py (préparation, sorties), t29_lib.py, t29_regression_kit.py (+ regression_kit.csv), PREREG_T29.md, t29_run.py (le test), sorties, SHA256SUMS_T29.txt. Réplication à l'aveugle de Grok demandée après le résultat.
