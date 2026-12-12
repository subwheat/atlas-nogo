# PREREG — Tour 10 (papier C) : les triplets abc voient-ils les « chemins à égalité » du graphe de Farey ?

Écrit par Claude le 2026-12-10 à 00:07 (Paris), avant tout calcul de n_tri sur les 169 triplets.
Suggestion envoyée à Grok à 00:02 ; objections de Grok lues à 00:05, toutes retenues (texte exact : journal/papierC_T10_suggestion_objections_2026-12-09.txt).
Calcul fait par Claude (Python pur, code/t10/). Réplication indépendante demandée ensuite à Grok, à l'aveugle.

## Définitions
1. Graphe de Farey : sommets = rationnels réduits p/q (q ≥ 1) et 1/0 ; arête entre p/q et r/s si |ps − rq| = 1.
2. Triangle de base Δ = {0/1, 1/1, 1/0}. d_tri(x) = plus petite distance de x à un sommet de Δ. n_tri(x) = somme, sur les sommets de Δ situés à la distance d_tri(x), du nombre de plus courts chemins de ce sommet à x. (Contrôle : égal à un parcours en largeur à trois sources pour les 1 101 fractions de ]0, 1[ avec q ≤ 60.)
3. Triplets : les 169 lignes de papier_A/bundle_v1.0/data/hits_169_frey.csv (sha256 7db5b3c821a750d908e8087bc28ddb243da4d45c3b8235aa73dffc4879afec12). Règle de sélection vérifiée à 00:06 par énumération complète : ce sont exactement tous les (a, b, c) avec a + b = c, a < b, pgcd = 1, 32 < c ≤ 16384, rad(abc) < c. 169 = nombre avant toute exclusion.
4. Fraction : x = a/c. n_tri est le même pour les six images 1 − x, 1/x, x/(x − 1), 1/(1 − x), (x − 1)/x (vérifié sur 1 833 tirages, zéro désaccord). Attention : a/b n'est pas une de ces images (c'est −a/b) ; n_tri(a/b) diffère dans 818 de ces 1 833 tirages.
5. Fenêtre d'un triplet : W(a, c) = {a' entier : a² ≤ 2a'² et a'² ≤ 2a², 2a' < c, pgcd(a', c) = 1}. Elle contient a.
6. Strates : pour chaque c, on fusionne les fenêtres des triplets de ce c qui ont un élément commun (jusqu'à stabilité). Une strate s a N_s éléments dont m_s triplets. Strate gardée si N_s − m_s ≥ 10. Sinon ses triplets sont « écartés » (rapportés : nombre, qualité q, n_tri, combien ont a = 1).
7. Statistique principale (une seule) : T = nombre de triplets gardés avec n_tri(a/c) = 2 (« exactement deux plus courts chemins »).
8. Loi nulle : dans chaque strate gardée, les m_s triplets sont un tirage uniforme sans remise parmi les N_s éléments. X_s suit la loi hypergéométrique (N_s, K_s, m_s), où K_s = nombre d'éléments de la strate, triplets compris, avec n_tri = 2. T = Σ X_s, loi exacte par convolution. p bilatéral = min(1 ; 2 · min(P(T ≤ t), P(T ≥ t))).
9. Issues : « signal » si p < 0,01 ; « mort » si p ≥ 0,05 ; sinon « non tranché ».
10. Étape A, avant de lire n_tri des triplets : nombre de strates, de triplets gardés et écartés ; fréquence de n_tri = 2 chez les seuls témoins ; plus petit décalage δ (pas de 0,01, même signe dans toutes les strates) tel que P(p < 0,05) ≥ 80 % quand chaque triplet gardé a la probabilité f_s + δ (puis f_s − δ), bornée à [0, 1]. Approximation déclarée pour ce calcul de puissance seulement : triplets traités comme des tirages de Bernoulli indépendants de probabilité f_s (témoins seuls).
11. Étape B : la statistique principale, puis le descriptif.
12. Descriptif, sans verdict : mêmes calculs pour n_tri = 1 et n_tri ≥ 3 ; d_tri moyen des triplets gardés et des témoins ; variante appariée aussi sur d_tri (sous-strates de même d_tri, gardées si au moins 10 témoins) ; variante « témoin uniforme » (strate = tous les a' < c/2 premiers avec c) ; triplets écartés.

## Paris et portée
- Pari de Claude, écrit d'avance : « mort ». Attente par défaut de Grok : nul (la qualité abc lit rad(abc), structure multiplicative ; n_tri ne lit que l'algorithme d'Euclide de a/c, structure additive).
- Un « signal » ne serait qu'une association statistique sur ces triplets, à refaire sur une coquille plus grande avant toute phrase. Un « mort » dit seulement : pas d'effet au moins égal à l'écart détectable de l'étape A, chez les triplets gardés. Les triplets à petit a (souvent les meilleurs) sont écartés d'office : limite connue (objection 3 de Grok).
- Rien sur la physique : l'analogie avec les deux bras des tours 7 à 9 est verbale, pas mécanique (réserve de Grok).
