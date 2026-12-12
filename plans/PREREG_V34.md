# PREREG_V34 — Recompte de la courbure de Ruppeiner (texte collé par Julien le 10 déc. 2026 à 15:00) avec témoins
Écrit par Claude le 10 déc. 2026, scellé à 15:06 (Paris), AVANT tout calcul de courbure. Claude n'a calculé aucune valeur de R avant ce scellé. Ce n'est pas un tour de recherche : c'est la vérification de chiffres présentés à Julien, demandée par le coordinateur (« recompte-le, avec un témoin »). Pas de suggestion à Grok avant ; réplication possible ensuite.

## Objet
1. Recompter la table du texte : R aux points (h_g, h_b) = (0, 0), (1, 1), (1,8 ; 0,2), (0,2 ; 1,8) sur l'ensemble tronqué u ≥ 1 ; min R tronqué ; min R complet ; six coquilles.
2. Contrôler le « benchmark » du trapèze idéal (bornes [−0,2024 ; +0,1574] annoncées ; fraction rationnelle en (1, 1) non transmise).
3. Tester la lecture « les 16 hits font plonger le plancher hyperbolique » contre trois témoins fixés ici.

## Définitions
- Triplets a + b = c, pgcd(a, c) = 1, a < b, c dans [300, 400], [600, 800], [1200, 1600], [2400, 3200], [4500, 6000], [7500, 10000], bornes incluses (recompte de 14:55 : 10 680 … 6 650 037). u = ln rad(abc) / ln c ; « tronqué » = u ≥ 1 ; « complet » = tous ; hits = u < 1 (2, 8, 6, 11, 8, 16).
- Statistiques T1 = −ln(abc), T2 = ln(abc / rad(abc)) ; ψ(h_g, h_b) = ln Σ exp(h_g T1 + h_b T2). Métrique g = Hessien de ψ = covariance pondérée de (T1, T2) ; dérivées troisièmes de ψ = moments centraux pondérés d'ordre 3.
- Courbure : K de Gauss de la métrique hessienne, K = s · D / (det g)², D = déterminant 3 × 3 [[ψ11, ψ12, ψ22], [ψ111, ψ112, ψ122], [ψ112, ψ122, ψ222]]. La constante s est fixée AVANT les données par trois contrôles qui doivent tous passer (sinon arrêt) : famille normale à une variable (K = −1/2), famille exponentielle sur trois points (simplexe de Fisher, K = +1/4), statistiques indépendantes (K = 0). R = 2K (convention du texte : sphère R > 0).
- Grille du minimum : h_g, h_b ∈ {0 ; 0,1 ; … ; 2,0} (21 × 21 = 441 points). La grille du texte n'est pas donnée ; les quatre points nommés sont sur la mienne.

## Critères de recompte
- Point nommé « reproduit » si |R_Claude − R_texte| ≤ 0,005. Minimum « reproduit » si même signe et écart relatif ≤ 20 % (grilles différentes).

## Trapèze idéal
- Loi uniforme sur T = {2 ≤ v ≤ 3, 0 ≤ e ≤ v − 1} pondérée par exp(−x v + y e), x = L(h_g − 1), y = L(h_b − 1) ; statistiques (−v, e). R(0, 0) exact par moments rationnels (sympy). Bornes : grille (x, y) ∈ [−30, 30]², pas 0,5, quadrature de Gauss–Legendre.

## Témoins du « plancher qui plonge » (critères tueurs fixés ici)
- W1, taille effective : au point de la grille où R complet est minimal, N_eff = (Σ w)² / Σ w². Réalisé si N_eff ≤ 5 dans au moins 4 coquilles sur 6 (le plancher est alors la géométrie de quelques triplets).
- W2, un seul point : pour chaque hit, min R complet sans ce hit. Réalisé si, dans au moins 4 coquilles sur 6, retirer le hit le plus influent ramène min R complet au moins à mi-chemin de min R tronqué.
- W3, placebo d'extrémité : retirer de l'ensemble tronqué ses n_hits triplets de plus petit u (u ≥ 1, les plus proches du mur) et recalculer min R tronqué. Réalisé si ce retrait déplace min R tronqué d'au moins la moitié de |min R complet − min R tronqué| dans au moins 4 coquilles sur 6 (quelques points extrêmes déplacent le plancher en général ; les hits n'ont rien de spécial).
- Verdict : la lecture « les hits agissent comme des pointes hyperboliques singulières » est TUÉE si W1, W2 ou W3 est réalisé ; elle SURVIT si aucun ne l'est.

## Hors champ
- Lecture Bose/Fermi, attractif/répulsif (convention ; Ruppeiner 2010 écrit qu'on ne sait pas bien pourquoi). Géodésiques.
