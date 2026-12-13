# PREREG FA44 : constantes abc par famille sur la base de von Känel–Matschke
Scellé le 13 déc. 2026, 15:10 (Paris), avant tout calcul par famille sur la grande base. Auteur : Claude. Demande : Julien (carte « Sceller et lancer », 13 déc. 15:00), sur une piste de ChatGPT (IA).

## Question
Sur un domaine résolu sans plafond de hauteur, les familles de l'atlas ont-elles des constantes abc différentes de ce que donne le hasard à effectif et radical égaux ?

## Domaine
Fichier solutions_uptoRadical_10000000.txt de R. von Känel et B. Matschke (2014, CC BY-NC 3.0), pris sur raw.githubusercontent.com/bmatschke/solving-classical-diophantine-equations (master, s-unit-equation/). SHA-256 : c28a87a2015c987d6665647117094cab4e9072a7d23301c5d89f892d3d2b2fb3. 432 408 triplets a + b = c, 0 < a ≤ b < c, premiers entre eux, R = rad(abc) ≤ 10^7. Complétude : arXiv 1605.06079v1, théorème B, p. 8. Aucun plafond sur c.

## Déjà vu (déclaré)
- Statistiques globales de la grande base, sans tri par famille : c max = 8 251 953 408 (283 + 5^11·13² = 2^8·3^8·17³, q = 1,5808) ; 5 445 triplets avec c > R ; 177 avec q > 13/10, dont 103 avec c > 3·10^7.
- Le programme a été essayé une fois sur la petite base du même dépôt (R ≤ 1 000, 354 triplets, 2 000 tirages), pour vérifier qu'il tourne. J'y ai vu : 22 membres pour F1, 3 pour F2, 162 pour F3, 95 pour F5 ; aucune mesure hors de l'intervalle du témoin ; κ de Baker maximal porté par 1 + 1 = 2 (1,443), d'où son exclusion ci-dessous, décidée avant le grand calcul.
- Le catalogue de l'atlas (c ≤ 3·10^7) et ses fiches FA16, FA35 à FA41.

## Familles (appartenance exacte)
- F0 : toute la base (référence).
- F1 : lignes de Lucas imaginaires primitives. Pour P > 0, Q ≥ 2, P² < 4Q, pgcd(P, Q) = 1 et un rang n ≥ 3, le triplet (V_n², (4Q − P²)·U_n², 4Q^n) divisé par son pgcd, s'il est dans la base. Énumération complète : Q^n ≤ c max suffit (le pgcd divise 4, et vaut 1 si Q est pair). Sous-familles par rang : n = 3, 4, 5, 6, n ≥ 7. F1_dyadique : la ligne (1, 2), tous rangs n ≥ 1.
- F2 : Roulleau, (8u³v³, (u³ − 2v³)², (u³ + 2v³)²), u impair, pgcd(u, v) = 1, divisé par son pgcd, s'il est dans la base.
- F3 : signature à deux premiers sans budget : b a un premier d'exposant ≥ 2 et c aussi (b = u·r^k, c = v·s^ℓ, k, ℓ ≥ 2). F3b : même chose avec le budget (rs)² ≤ c pour les plus petits r et s. Le budget (rs)^13 ≤ c de FA41 est vide ici par construction (c < 2^33 force rs < 6), dit avant calcul.
- F4 : triplets avec q > 13/10 (test exact c^10 > R^13), classés par taille du plus petit certificat de FA37 (2, 3, 4, 5 premiers ou plus). Descriptive seulement : la famille est choisie sur la qualité, aucun témoin.
- F5 : a = 1.

## Mesures
- M1 : effectif, nombre de triplets avec c > R, nombre avec q > 13/10.
- M2 : max de q = log c / log R, et le triplet.
- M3 : max de κ = c·ω!/(R·(log R)^ω), ω = nombre de premiers de abc (Baker conjecture κ ≤ 6/5 ; le triplet 1 + 1 = 2 est exclu, comme chez Baker).
- M4 : max de c/R^(13/10).

## Témoin
Pour chaque famille (sauf F0 et F4) et chaque mesure : 100 000 tirages d'un sous-ensemble de la base, sans remise, de même effectif dans chaque tranche de log R de largeur 0,25. Le maximum de chaque tirage est simulé exactement par la loi du rang du maximum. Graine 20261213.

## Verdicts
- Effectif < 20 : indéterminé, valeurs publiées sans conclusion.
- « Distincte » sur une mesure si la part des tirages au moins aussi grands (ou au moins aussi petits) est < 0,0005 (intervalle central à 99,9 %, correction pour environ 20 tests).
- Sinon : « comme le hasard à radical égal ».
- Verdict d'ensemble de la fiche : vivant si une famille F1, F2, F3, F3b ou F5 d'effectif ≥ 20 est distincte sur M2 ou M4 ; mort sinon.

## Ce qui tuerait l'idée
Aucune famille distincte : « constante optimale par sous-famille » ne mesure que l'effectif et le radical.

## Limites dites d'avance
Troncature en radical : les valeurs sont exactes pour R ≤ 10^7 et seulement des bornes inférieures au-delà. Une famille définie par des puissances (F3) contient par construction la plupart des hits ; le témoin ne corrige que l'effectif et le radical.

## Paris de Claude
1. F1 : comme le hasard (perdu si distincte).
2. F3 : distincte vers le haut sur M2.
3. F5 : distincte vers le haut sur M2.
4. F2 : effectif < 20.
5. κ maximal hors 1 + 1 = 2 : inférieur à 6/5 et porté par un triplet de radical < 100.

## Empreinte du programme
- fa44.py : de144035ee64bf0a34ef1b0562d783171a657f163b5ea9c06fa863ba8f753aca
