# PREREG FA27 : le compte à rebours (les hits forts se pincent-ils vers les petits premiers ?)
Scellé le 2026-12-12 à 16:38 (Paris), avant tout calcul de mesure sur les hits. Seules lectures faites : le nombre de lignes du fichier de hits et son empreinte.
Demande du projet (12 déc. 2026, 16:34, Paris) : « ok teste le compte à rebours, je pense qu'on ne l'observera pas de manière aussi "lisible" mais go quand même ».

## Hypothèse (spéculation, image du projet)
Quand q monte, la géométrie se pince vers les petits premiers (le premier qui porte l'excès descend : …, 11, 7, 5, 3, 2), puis se mue en « singularité générative de l'addition » au niveau 3, 2, 1 (a = 1 ou 2, b et c très lisses).
Forme testable : Z = log s_max / log c ≈ f(q) avec f décroissante, en même temps que u = log a / log c → 0.

## Connu avant le scellé (déclaré)
- FA20 (Grok, recompté en partie) : sur 7 894 hits, les premiers p ≤ 31 portent 85,7 % de Δ ; aucun carré p > 10³ au-dessus de q = 1,3 ; médiane de u : 0,671 (q > 1) contre 0,341 (q > 1,4).
- Grok Bot (12 déc., 16:27) : au-dessus de q = 1,3, p ≤ 31 portent 91,4 % de Δ en générique ; a = 1 passe de 5,3 % des hits à 19,2 % au-dessus de q = 1,4.
- Bornes mécaniques : s_max² divise a, b ou c, donc Z ≤ 1/2 ; s_max ≤ rad(abc) = c^(1/q), donc Z ≤ 1/q (sans effet ici puisque q < 2).
- Record de Reyssat (2 + 3¹⁰·109 = 23⁵) : son plus grand carré est 23 (fait connu, pas utilisé pour régler le plan).

## Données
- H : liste exacte des hits de l'atlas, data/v51_hits_c3e7.txt (sha256 983b9cb6f21a7205984de93f0c7300f677357a01bdeb8946818cfffcbe9637a6) : 5 529 triplets, rad(abc) < c, 1 ≤ c ≤ 3·10⁷, pgcd 1, a < b. Factorisation complète par division d'essai (exacte à cette hauteur).
- Témoins à c égal (T) : pour chaque hit (a, b, c), dans l'ordre du fichier, 5 triplets (a', c − a', c) avec a' tiré sans remise, uniformément (random de Python, graine 20261212), dans [⌈a/2⌉, 2a + 2] ∩ [1, ⌊(c − 1)/2⌋], pgcd(a', c) = 1, a' ≠ a, et non-hit (rad ≥ c). S'il y a moins de 5 candidats, la borne haute de la fenêtre double (jusqu'à 5 fois) ; ensuite on garde ceux qu'on a.

## Mesures (formule des poids)
Pour p | abc, v_p = v_p(abc) ; poids d'excès Δ_p = (v_p − 1)·log p si v_p ≥ 2. Δ = Σ Δ_p = log(abc) − log rad(abc) ; E = log c − log rad(abc) = Δ − log(ab).
- s_max = le plus grand premier p tel que p² | abc ; Z = log s_max / log c (mesure principale).
- p_dom = argmax_p Δ_p (à égalité, le plus petit p) ; Z_dom = log p_dom / log c (mesure secondaire, descriptive).
- u = log a / log c ; q = log c / log rad(abc).
- Un témoin dont abc est sans facteur carré n'a pas de Z' : compté à part.

## Classes de q (fixées)
B1 = ]1 ; 1,1], B2 = ]1,1 ; 1,2], B3 = ]1,2 ; 1,3], B4 = ]1,3 ; 1,4], B5 = ]1,4 ; ∞[.
Règle de fusion, appliquée avant tout calcul de Z : en partant du haut, une classe de moins de 15 hits est fusionnée avec la classe inférieure.

## Critères tueurs
- K1, le pincement existe : corrélation de Spearman ρ(q, Z) sur les 5 529 hits. TUÉ si ρ ≥ 0 ou si p unilatéral ≥ 10⁻³ (10⁵ permutations, graine 20261212).
- K2, au-delà de u et de c : corrélation partielle de Spearman de Z et q à u et log c fixés (rangs de Z et de q résidualisés par moindres carrés sur une constante, le rang de u et le rang de log c ; corrélation de Pearson des résidus ; p unilatéral par 10⁵ permutations des résidus de q, graine 20261212). TUÉ si ρ_partiel ≥ 0 ou p ≥ 10⁻³ : la tendance s'explique alors par u et c.
- K3, ordre du compte à rebours et singularité finale : deux tests de tendance de Cochran–Armitage sur les classes après fusion (scores 1, 2, …) : (i) part des hits avec p_dom ∈ {2, 3} ; (ii) part des hits avec a ≤ 2. TUÉ si l'une des deux tendances n'est pas croissante avec z ≥ 3,09 (p unilatéral < 10⁻³).
- Témoin (non tueur seul) : D = Z − moyenne des Z' de ses témoins qui ont au moins un carré (hit sans tel témoin : écarté de ce test). Test : ρ(q, D) de Spearman, p unilatéral par 10⁵ permutations (graine 20261212).

## Verdicts (priorité dans cet ordre)
- MORT : K1 tué, ou K2 tué.
- INDÉCIS : K1 et K2 survivent, mais le témoin ne suit pas (ρ(q, D) ≥ 0 ou p ≥ 10⁻³).
- PARTIEL : K1, K2 et le témoin survivent, mais K3 est tué (le pincement existe, l'ordre 3, 2, 1 n'est pas net).
- VIVANT : K1, K2, K3 et le témoin survivent.
Portée de « mort » : le pincement de Z avec q n'est pas établi sur les hits c ≤ 3·10⁷, ou il s'explique par u et c. Cela ne dit rien des hits plus hauts, ni d'autres mesures du premier dominant non scellées ici.
Lisibilité (descriptif, pour la prédiction du projet) : « lisible » si les médianes de Z décroissent strictement d'une classe à la suivante (après fusion) et |ρ(q, Z)| ≥ 0,3 ; sinon « peu lisible ».

## Paris (avant calcul)
- Prédiction du projet : « on ne l'observera pas de manière aussi lisible ».
- Paris de Claude : K1 survit (75 %) ; K2 survit (55 %) ; K3 (i) part de p_dom ∈ {2, 3} croissante (60 %) ; K3 (ii) part de a ≤ 2 croissante (85 %) ; témoin dans le même sens (60 %) ; lisibilité : « peu lisible » (70 %).

## Tests de fumée (déclarés)
1. Fichier : 5 529 lignes de données, empreinte ci-dessus ; rad(abc) < c recompté sur les 5 529 triplets.
2. Reyssat (2, 6 436 341, 6 436 343) : q = 1,6299 ; s_max = 23 ; Δ_23 = 4 log 23 > Δ_3 = 9 log 3, donc p_dom = 23.
3. 1 + 8 = 9 : s_max = 3 ; Δ_2 = 2 log 2 > Δ_3 = log 3, donc p_dom = 2.

## Fichiers
papier_C/familles_abc/FA27/ : ce plan, SHA256_PREREG.txt, compte_a_rebours.py, sorties. Plan publié dans l'atlas (plans/PREREG_FA27.md) avec la fiche FA27.
