# PREREG V40 : trois pistes folles (Farey, graphe des premiers, familles de Mason)

Rédigé par Claude le 10 décembre 2026, de 21:12 à 21:12 (Paris), avant tout calcul. Scellé par empreinte sha256 et copié sur le Mac avant le lancement.

## 0. Origine

- 21:03:22 Julien : « Tu as d’autres pistes folles ? ». Le coordinateur lui propose trois pistes (recopiées de sa note dans journal/julien_2105_teste_les_3_2026-12-10.txt). 21:05:07 Julien : « Teste les 3 ».
- GO direct de Julien : les objections de Grok ne sont pas demandées avant calcul ; une réplication pourra l'être après.
- Les trois pistes sont des SPÉCULATIONS. Ce plan fixe pour chacune une statistique, un nul et un test tueur.

## 1. Catalogue exact des hits

- Triplets a + b = c, 1 ≤ a < b, pgcd(a, b) = 1, c ≤ C = 1 000 000. Hit : rad(abc) < c. q = ln c / ln rad(abc).
- Énumération exacte : rad par crible ; K_c = c / rad(c). Comme rad(abc) = rad(a) rad(b) rad(c) et rad(b) ≥ 2, un hit exige rad(a) < K_c / 2. Pour chaque c avec K_c ≥ 3, on prend tous les a ≤ (c − 1)/2 premiers à c avec rad(a) < K_c / 2, et on garde ceux où rad(a) · rad(c − a) < K_c (entiers exacts).
- Contrôle bloquant : le sous-catalogue q ≥ 1,15, c ≤ 250 000 doit être identique, triplet par triplet, au catalogue V38 (code/v38/v38_catalogue_q115_c250000.txt : 129 triplets, dont 28 à a = 1). Sinon : arrêt, aucun test.

## 2. Piste 1 : voisinage de Farey

- S1 = nombre de paires non ordonnées de hits distincts avec |a_i c_j − a_j c_i| = 1.
- Nul N1a (celui de la piste) : mêmes c_i ; a′_i uniforme parmi les entiers de [1, (c_i − 1)/2] premiers à c_i. 1000 tirages, graines 4000 à 4999.
- Nul N1b (test tueur : taille des numérateurs) : mêmes c_i ; a′_i uniforme parmi les entiers de [max(1, ⌈a_i/2⌉), min(2 a_i, (c_i − 1)/2)] premiers à c_i. 1000 tirages, graines 5000 à 5999.
- Verdict : SURVIT si S1 > centile 99 de N1b ; TUÉE si S1 ≤ centile 95 de N1b ; INDÉCISE sinon. N1a est rapporté sans décider.

## 3. Piste 2 : graphe des hits par premiers partagés

- P_i = ensemble des premiers p ≥ 11 divisant a_i b_i c_i (2, 3, 5 et 7 exclus : 2 divise toujours abc, et 3, 5, 7 le divisent souvent). Arête i–j si P_i ∩ P_j n'est pas vide.
- Statistiques : E (nombre d'arêtes), L (taille de la plus grande composante connexe), M (plus grand nombre de hits partageant un même premier).
- Nul N2 (« radicaux de même loi ») : chaque occurrence p ∈ P_i est remplacée par un premier tiré uniformément dans [p/1,5 ; 1,5 p] ∩ [11, ∞), indépendamment, sans doublon dans un même hit (nouveau tirage, au plus 100 essais). 1000 tirages, graines 6000 à 6999.
- Verdict : SURVIT si au moins deux des trois statistiques dépassent le centile 99 de N2 ; TUÉE si les trois sont ≤ centile 95 ; INDÉCISE sinon.
- Sensibilités fixées d'avance, sans décider : (s1) seuil p ≥ 29 ; (s2) un seul hit par valeur de c (celui de plus grand q), car des hits de même c partagent tous les premiers de c ; (s3) sans les hits des familles du § 4. Chacune avec 1000 tirages de N2 (graines 6000 à 6999).

## 4. Piste 3 : valeurs spéciales d'identités de type Mason

- Familles (une variable, extrémales au sens de Mason) : F_A : a = 1 et c puissance parfaite (identité 1 + (Y^m − 1) = Y^m) ; F_B : a = 1 et b puissance parfaite (1 + Y^m = Y^m + 1) ; F_C : c = (x + 1)^n et a ou b égal à x^n, n ≥ 2, x ≥ 1 (X^n + ((X + 1)^n − X^n) = (X + 1)^n). Puissance parfaite : y^m avec y ≥ 2 et m ≥ 2.
- Descriptif (sans décider) : part des hits dans F_A ∪ F_B ∪ F_C, contre des témoins de même c (a′ tiré comme dans N1a, 20 par hit, graine 7000). Un fort excès est attendu par construction : un hit demande un gros K_c, et a = 1 minimise rad(a).
- Test tueur, à contenu en puissances égal :
  - K3-A : triplets (1, c − 1, c), 3 ≤ c ≤ C. Groupe PP : c puissance parfaite ; groupe NP : les autres. Strates (⌊log2 c⌋, ⌊log2 K_c⌋). O_A = hits du groupe PP dans les strates où NP a au moins un triplet ; E_A = somme, sur ces strates, de n_PP × (hits NP / n_NP). R_A = O_A / E_A ; p_A = P(Poisson(E_A) ≥ O_A).
  - K3-B : triplets (1, b, b + 1), 2 ≤ b, b + 1 ≤ C. Même construction avec b puissance parfaite et K_b = b / rad(b).
  - F_C n'a pas de témoin propre (à c fixé, seul z = x donne un petit terme libre) : rapporté sans décider.
- Verdict : SURVIT si R_A ou R_B ≥ 2 avec p < 0,005 (Bonferroni sur deux) ; TUÉE si chacun des deux a R ≤ 1,25 ou p > 0,05 ; INDÉCISE sinon.

## 5. Paris de Claude (avant calcul)

- P1 : le contrôle V38 passe (129 et 28).
- P2 : piste 1 TUÉE ; S1 dépasse pourtant le centile 99 de N1a (effet de la taille des numérateurs).
- P3 : piste 2 SURVIT au test principal ; en (s2), un hit par c, elle descend au plus à INDÉCISE.
- P4 : part des familles chez les hits au moins 10 fois celle des témoins (descriptif) ; K3-A : R_A ≥ 2 ; K3-B : R_B < 2.
- P5 : piste 3 SURVIT, par K3-A : la forme y^m (factorisation de y^m − 1) fait plus de hits que d'autres c de même contenu en puissances.

## 6. Sorties

- code/v40/ : v40_trois_pistes.py, v40_verdicts.py (écrit avant le lancement), v40_resultats.json, v40_sortie.txt, v40_catalogue_hits_c1e6.txt, SHA256SUMS_V40.txt ; fiche resultats/V40_trois_pistes_folles_2026-12-10.md ; JOURNAL section 36.
