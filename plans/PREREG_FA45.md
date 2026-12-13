# PREREG FA45 : part des hits abc en familles explicites, selon la qualité
Scellé le 13 déc. 2026, 18:20 (Paris), avant tout calcul sur la grande base. Auteur : Claude. Demande : Julien (« yes lance », 13 déc. 18:13), question formulée par le coordinateur du projet (Claude).

## Question
Parmi les hits abc (c > R = rad(abc)), la part de ceux qui tombent dans une famille explicite monte-t-elle avec la qualité q = log c / log R, ou s'effondre-t-elle au-delà d'un seuil ? Et que reste-t-il de cette tendance à radical égal ?

## Population
Base de von Känel–Matschke (fichier et empreinte de PREREG_FA44 : sha256 c28a87a2…2fb3), restreinte aux hits avec c ≤ 3·10^7 : 4 584 attendus (5 445 − 861). Les 861 hits extérieurs (c > 3·10^7) ne sont pas lus par ce test : ils sont réservés (V55, réplication future). Les comptes OEIS ne sont pas utilisés.

## Déjà vu (déclaré)
- FA44 a utilisé toute la base, 861 hits extérieurs compris : effectifs et maxima par famille (a = 1 : 350 hits dont 20 avec q > 13/10 ; lignes de Lucas de rang ≥ 3 : 206 hits dont 8 ; base : 5 445 hits dont 177). Donc je sais déjà que la part brute de a = 1 est plus forte au-dessus de 13/10 (20/177 contre 350/5 445) et celle de Lucas voisine (8/177 contre 206/5 445).
- Papier A : parmi les 169 meilleurs hits connus, a est petit dans les trois quarts des cas.
- Essai du programme sur la petite base R ≤ 1 000 (48 hits, 300 permutations) pour vérifier qu'il tourne : rien de significatif vu.

## Familles (appartenance exacte)
Les noms « Pell » et « tente » n'ont pas de définition antérieure dans l'atlas ; les lectures ci-dessous sont les miennes, fixées ici.
- A : a = 1.
- L : lignes de Lucas imaginaires primitives de rang n ≥ 3, définition de FA44 (énumération Q^n ≤ 3·10^7).
- P (« Pell ») : a ≤ 4 et b ou c carré parfait (x² − D·y² = ±1 à ±4).
- T (« tente ») : image d'un triplet primitif (x, y, z), x + y = z, par (x, y, z) ↦ ((y − x)², 4xy, z²), c'est-à-dire t ↦ 4t(1 − t) sur x/z. Test : c = z², a ou b = d², z et d impairs. Ligne secondaire T2 : le parent ((z − d)/2, (z + d)/2, z) est lui-même un hit.
- E : réunion A ∪ L ∪ P ∪ T (ligne principale).

## Mesures
Tranches de q : [1 ; 1,1[, [1,1 ; 1,2[, [1,2 ; 1,3[, [1,3 ; 1,4[, ≥ 1,4. Pour chaque famille : effectif et part des hits de la tranche. Statistique : S = part parmi les hits q ≥ 1,3 moins part parmi les hits q < 1,1.

## Témoin à radical égal
100 000 permutations des étiquettes d'appartenance entre hits d'une même tranche de log R (largeur 0,25), graine 20261213. À radical fixé, q ne dépend que de c : le témoin demande si, à radical égal, les hits des familles sont plus hauts que les autres.

## Verdicts
- Ligne principale E : « monte à radical égal » si la part des permutations avec S au moins aussi grand est < 0,005 ; « s'effondre à radical égal » si la part avec S au moins aussi petit est < 0,005 ; sinon « la tendance brute est un effet de radical » (ou « pas de tendance » si |S| brut < 0,02).
- Lignes secondaires A, L, P, T, T2 : mêmes règles au seuil 0,001 ; famille de moins de 20 hits : indéterminé.
- « Effondrement au-delà d'un seuil » (descriptif) : la part brute de E dans la tranche ≥ 1,4 est inférieure à la moitié de sa part dans [1,3 ; 1,4[.
- Fiche : vivant si E monte ou s'effondre à radical égal ; mort sinon.

## Paris de Claude
1. Part brute de E : monte (S > 0,05).
2. E monte encore à radical égal.
3. L seule : ni monte ni s'effondre.
4. T2 : moins de 20 hits.
5. Pas d'effondrement dans la tranche ≥ 1,4.

## Empreinte du programme
- fa45.py : 6d7802c912792ea7dddcab023a5b2eff53aa464bb7f9f79eb4bf33efba8824fb
