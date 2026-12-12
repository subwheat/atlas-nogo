# PREREG FA30 : l'énoncé de Jaswal, testé sur trois suites (plan scellé)
Écrit le 12 déc. 2026 à 19:55 (heure de Paris), avant tout calcul. Demande de Julien (« yes », 19:53 ; question de 19:51 : « On peut tenter de reproduire son résultat à Jaswal avec notre toolbox ? »).

## Question
Jaswal (hexagon:2612.00638v1, texte généré par IA, non audité) annonce que le plus grand facteur premier de aⁿ − bⁿ dépasse n^{3/2−ε} pour presque tout n, et de même pour les éléments quadratiques de norme 1 (lignes de Lucas). Les exceptions sont-elles rares, et leur densité tend-elle vers 0, sur nos suites ?
Ce test porte sur l'ÉNONCÉ, pas sur la preuve.

## Suites
- S1 : 2ⁿ − 1.
- S2 : 3ⁿ − 2ⁿ.
- S3 : la ligne de Lucas (1, 2), U_n (α = (1 + √−7)/2).
Pour chaque suite, on prend la partie cyclotomique Φ*_n = Π_{d|n} X_d^{μ(n/d)}, avec n ≥ 3.

## Quantité mesurée
n est dit « exceptionnel au seuil T » si P(Φ*_n) ≤ T, où P est le plus grand facteur premier. Comme P(aⁿ − bⁿ) ≥ P(Φ*_n), les vraies exceptions de l'énoncé sont contenues dans cet ensemble. Compter cet ensemble donne donc une borne supérieure du nombre d'exceptions.
Seuils : T = n^{1,4} (ε = 0,1) et T = n^{1,5} (sans ε, plus strict que l'énoncé).

## Méthode (exacte)
Tout premier p qui divise Φ*_n est soit primitif (rang n), et alors p ≡ 1 mod n pour S1 et S2, p ≡ ±1 mod n pour S3 ; soit il divise n.
Pour chaque n :
1. on calcule la valuation exacte de chaque premier de n ;
2. on calcule celle de chaque premier candidat p ≤ T dans la bonne classe modulo n, en vérifiant au passage qu'il est primitif ;
3. on compare Σ v_p log p à log|Φ*_n|, calculé en flottant à partir des logarithmes exacts des X_d (sinus en précision étendue pour S3).
Le cofacteur restant est un entier, produit de premiers primitifs > T ≥ n^{1,4}. Il vaut donc 1 ou dépasse n^{1,4} : il n'y a pas d'ambiguïté numérique (marge ≥ 1,4 log n contre une erreur flottante < 10⁻⁶).

## Plage
n ≤ 10⁵ pour les trois suites (premiers jusqu'à 10^{7,5}).
Exploratoire, hors plan : seuil n² jusqu'à n = 10⁴.

## Lecture
Pour chaque suite et chaque seuil, on compte les exceptions par décade : [3, 10], (10, 10²], (10², 10³], (10³, 10⁴], (10⁴, 10⁵].
- **TUÉE** (sur une suite et un seuil) si la décade (10⁴, 10⁵] contient au moins une exception et que sa proportion est ≥ celle de la décade (10³, 10⁴]. La densité des exceptions ne tend alors visiblement pas vers 0.
- **SURVIT** si les proportions décroissent jusqu'à 0, ou si la décade (10⁴, 10⁵] ne contient aucune exception.
- Verdict global : SURVIT si les 6 cas (3 suites × 2 seuils) survivent ; TUÉE si l'un d'eux est tué.

## Pari de Claude (avant calcul)
Toutes les exceptions sont ≤ 300, sur les trois suites et aux deux seuils. Raison heuristique : log|Φ*_n| ≈ φ(n)·log a, alors que les premiers candidats ≤ n^{3/2} sont au plus ≈ √n, chacun de taille ≤ n^{3/2}. Cela n'est possible que pour de petits n, ou avec des valuations énormes (de type Wieferich).

## Limite assumée
Ce test est faible : heuristiquement, l'énoncé est presque évident numériquement, puisque les exceptions disparaissent dès que φ(n) dépasse √n·log n. Une survie ne dit rien de la solidité de la preuve de Jaswal. Une mort serait, elle, une vraie alerte.

Code : fa30.py (même dossier). Ne pas toucher au calcul T4 sur le Mac.
