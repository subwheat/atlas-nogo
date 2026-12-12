# PREREG — Papier C, tour 19 : le lacet d'or sur le pavage replié, et sur le tore 6×6 du kit

Rédigé par Claude le 10 déc. 2026, AVANT tout calcul ; heure de scellement : celle du fichier SHA256SUMS_prereg_T19.txt. Mac injoignable : scellé dans les fichiers du projet seulement, pas d'objections de Grok. Écart déclaré.

## 0. D'où vient ce tour
- Julien, 02:01 : « mon tore cornu, chaque passage par le tore crée une montée [...] le compteur est naturel c'est le trou... le pavage de la surface reste Farey ».
- Le kit du papier C tourne sur un tore 6×6 (mémoire du projet : « kit test_creux_pupate.py (tore 6×6, corridors Kirchhoff) »). Les tours 13 à 18 n'avaient aucun lien avec lui.
- Tours 14 à 16 : le lacet d'or (matrice de Fibonacci). Tour 18, M5 : le pavage replié à la résolution 6 a sommets − arêtes + triangles = 0 : c'est un tore, le seul parmi N = 2 à 12. Suggestion de Gemini en réserve : « tore plat X(6) ».
- Idées (SPÉCULATIONS de Claude) : (1) le lacet d'or est le « polygone de Petrie » du pavage de Farey, à toute résolution ; (2) il passe par TOUS les sommets seulement aux résolutions 2, 3, 4, 6 ; (3) le tore 6×6 du kit porte le pavage replié à la résolution 6, et le lacet d'or en fait le tour par 6 translations.

## 1. Statut honnête
- (1) est un théorème publié, pour ce que j'en ai lu : Singerman et Strudwick, « Petrie polygons, Fibonacci sequences and Farey maps », Ars Mathematica Contemporanea 10 (2016), p. 349-357. Résumé relu en ligne cette nuit : cartes triangulaires régulières des sous-groupes Γ(n) ; tailles des polygones de Petrie reliées aux périodes de suites de Fibonacci réduites. Je n'ai pas lu l'énoncé exact.
- Tout est dérivé à la main avant le calcul : ce sont des contrôles, pas des paris à l'aveugle.

## 2. Définitions
- Graphe de Farey replié à la résolution N : comme au tour 18.
- Pas d'or : (p, q) ↦ (p + q, p). Lacet d'or : v_k = (F_(k+1), F_k) modulo N, au signe près, à partir de v_0 = (1, 0). Longueur L(N) : plus petit k ≥ 1 avec v_k = v_0.
- Polygone de Petrie : chemin dont deux arêtes consécutives bordent toujours une même face, mais jamais trois.
- α(N), π(N) : rang d'apparition et période de Fibonacci modulo N (tour 16).

## 3. Tests et attendus
**G1 (contrôle).** Pour N = 3 à 300 : (i) chaque pas est une arête ; (ii) trois sommets consécutifs forment un triangle ; (iii) pour N ≥ 4, v_k et v_(k+3) ne sont pas voisins ; (iv) L(N) = α(N) ou 2·α(N), et L(N) = π(N) ou π(N)/2. Attendus : L(3) = 4, L(4) = 6, L(5) = 10 (tétraèdre, octaèdre, icosaèdre). 0 exception. Pari 97 %.

**G2 (dérivation).** Pour N = 2 à 300, le lacet passe par tous les sommets exactement pour N = 2, 3, 4, 6. Pari 95 %.

**G3 (descriptif, attendus à la main).** Les 36 sites du tore 6×6 sous le pas d'or : orbites de tailles 1, 3, 8, 24 ; les 24 sont les sites primitifs, soit les 12 sommets du pavage replié comptés deux fois. À la résolution 5 : sur les 12 sommets, une orbite de 10 et une de 2 (deux sommets opposés).

**G4 (descriptif, attendus à la main).** Résolution 6 : le double pas d'or est d'ordre 6 sur les sommets et ne fixe ni sommet, ni arête, ni triangle, à aucune de ses puissances non triviales (c'est une translation du tore). Résolutions 4 et 5 : le pas d'or, répété L/2 fois, envoie chaque sommet sur le seul sommet qui n'est ni lui ni son voisin… pour N = 4 (sommet opposé) ; pour N = 5, sur le sommet à distance 3.

## 4. Lectures proposées (SPÉCULATIONS de vocabulaire, à valider par Julien)
- Le lacet d'or est le zigzag le plus serré du pavage : il tourne à gauche, à droite, à gauche. C'est ce zigzag que le tour 14 trouvait « le moins probable ».
- « Le compteur c'est le trou » : à la résolution 6 le pavage replié est un tore, le lacet d'or en fait le tour et se ferme après 6 translations (12 pas).
- Le tore 6×6 du kit et le pavage de Farey replié à la résolution 6 ont les mêmes points ; leurs arêtes diffèrent.

## 5. Objections contre moi-même
1. Théorème connu ; un succès ne valide que mon code et ma traduction.
2. Le choix 6×6 du kit est peut-être arbitraire : la coïncidence avec « la seule résolution où le pavage replié est un tore » ne prouve rien.
3. Les arêtes du kit (grille) ne sont pas celles de Farey (déterminant ±1) : aucune dynamique du kit n'est testée ici.
4. Le tore plat n'est pas le tore cornu de Julien.
