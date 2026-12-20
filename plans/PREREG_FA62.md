# Plan scellé : signal prédictif et méet sur les vrais accords (front 2, 19 déc. 2026)

Écrit par Claude avant tout calcul de ce plan. Origine : texte « food for thoughts » collé par Julien à 21:18 (pondération probabiliste des sondes, méet des sondes).

## Question
Dans le modèle sans conspiration, un départ est de torsion modulo p² avec probabilité 1/p, indépendamment de tout. Existe-t-il (a) une propriété simple du départ ou de la sonde qui prédit les vrais accords mieux que 1/p, (b) une dépendance entre sondes d'un même départ, (c) une dépendance entre départs à un même premier, notamment dans un même corps ?

## Données
Départs du générateur des étapes 19 à 22. Hauteurs H = 2^15, 2^16, 2^17 (exploration) et 2^18 (validation). Essai = couple (départ, premier p) avec H/8 < p ≤ H, p ne divisant pas c(c² − d²), rang n ≥ 5 (tous les rangs, pas seulement la fenêtre). Événement = chiffre nul, soit 2d ≡ c·T modulo p² avec T la trace de Teichmüller de la réduction ; chaque événement est recoupé par la récurrence de Lucas modulo p³. Attendu sous le modèle nul : 1/p par essai.

## Variables (8, fixées)
- D1 : quartile de c/H. D2 : quartile de 2d²/c². D3a : (c mod 3, d mod 3). D3b : (c mod 7, d mod 7).
- P1 : signe σ du tore. P2 : log n / log p dans [0 ; 0,5), [0,5 ; 0,75), [0,75 ; 0,95), [0,95 ; 1]. P3 : octave de p. P4 : parité de n.
Les cases d'attendu inférieur à 5 sont fusionnées en une case « autres ».

## Statistiques et seuils
1. Par variable : χ² = Σ (O − E)²/E sur les cases, degrés de liberté = nombre de cases. Candidat si p-valeur < 0,05/8 en exploration. Confirmé si, en validation, p-valeur < 0,05 et corrélation positive des écarts relatifs case par case.
2. Compte pondéré (idée de Julien) : poids d'un essai = produit sur les 8 variables de (O + 5)/(E + 5) appris en exploration. En validation, G = Σ_vrais poids / Σ_essais poids/p, écart-type σ_G = √(Σ poids²/p) / Σ poids/p. Signal si G > 1 + 3σ_G.
3. Plusieurs sondes sur un départ : R = Σ_départs X(X − 1), attendu Σ (λ² − Σ 1/p²), variance Σ (4λ³ + 2λ²), λ = Σ_p 1/p. Signal si |z| > 3 en exploration et |z| > 2 de même signe en validation.
4. Méet à un même premier : Q = Σ_p X_p(X_p − 1)/2, attendu Σ_p μ_p²/2 avec μ_p = (essais à p)/p, variance Σ (μ³ + μ²/2). Mêmes seuils qu'en 3.
5. Méet dans un même corps : Q_corps = paires co-vraies à un même p dont les c² − d² ont la même partie sans facteur carré. Attendu ≈ Σ_corps C(g, 2)·Σ_p 1/p², g = taille de la classe (approximation : on ignore les rares essais exclus). Signal si Q_corps ≥ 3 et probabilité de Poisson < 0,001 sur l'ensemble des quatre hauteurs.

## Verdicts
- « signal » : au moins un critère confirmé.
- « pas de signal détectable » : aucun. On donnera alors l'écart relatif par case détectable à 3 écarts-types.
- Aucun paramètre n'est réajusté après lecture des résultats. Tout écart au plan est signalé.

## Prédiction de Claude avant le calcul
Aucun signal. Le total observé sera à moins de 3 écarts-types de l'attendu.
