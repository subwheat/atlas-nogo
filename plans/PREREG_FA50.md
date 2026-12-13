# PLAN PL1 — test « Plateau » (scellé avant calcul)
Claude, 13 décembre 2026, ~21:10 Paris. GO de Julien (« yes », 20:42 Paris) relayé par le coordinateur.

## Question
Les hits abc sont-ils des minima locaux d'un coût d'interface mêlant + et ×, plus souvent ou plus profondément qu'un témoin à radical égal ? (Analogue mesurable de la jonction à 120°.)

## Définitions (fixées par moi, pas par le texte d'origine)
- Coût : J(a, b, c) = ln rad(abc) − ln c. Interface multiplicative moins volume additif. Hit ⇔ J < 0.
- Déformations (voisins additifs) : N(a, b, c) = {(a + i, b + j, c + i + j) : −3 ≤ i, j ≤ 3, (i, j) ≠ (0, 0), a + i > 0, b + j > 0, pgcd(a + i, b + j) = 1}. Au plus 48 voisins.
- Voisins pleins : ceux où les trois termes changent (i ≠ 0, j ≠ 0, i + j ≠ 0). Au plus 30.

## Données
Base von Känel–Matschke (radical ≤ 10^7, sha256 c28a87a2…2fb3), triplets avec 100 ≤ c ≤ 3·10^7. Les hits c > 3·10^7 restent non lus (réservés).
- Cible : tous les hits (c > rad). Sous-groupe « forts » : qualité ≥ 1,3.
- Témoin à radical égal : pour chaque hit, le non-hit de la base le plus proche en (ln rad, ln c), distance euclidienne, sans remise (appariement glouton dans l'ordre des c décroissants).

## Mesures
- A (demandée) : part des triplets qui sont minimum strict de J sur N. Hits contre témoins.
- B (décisive) : Q* = max, sur les voisins pleins, de ln c′ / ln rad(a′b′c′). Mesure la « cuvette » : le voisinage d'un hit est-il lui aussi de coût bas ? Δ = moyenne appariée (hit − témoin). Test par changement de signe, 10 000 tirages, graine 20261213.
Raison de B : A est attendu saturé (tout triplet de petit radical bat ses voisins génériques). Les voisins non pleins gardent un terme du triplet, donc un bout du radical ; ils sont exclus de B.

## Critère qui tue
- A : si les deux taux dépassent 99 % ou diffèrent de moins de 1 point, A ne distingue rien.
- B : MORT sauf si Δ ≥ 0,005 et p < 0,01. VIVANT seulement si, en plus, Δ > 0 chez les forts.
- Verdict global = celui de B.

## Paris
1. A : hits 100 %, témoins > 99 %. (90 %)
2. B : |Δ| < 0,003, verdict MORT. (85 %)
3. Q* moyen entre 0,40 et 0,60 dans les deux groupes. (70 %)

## Limites déclarées
Un seul coût, un seul voisinage, choisis par moi. Un résultat MORT tue cette version, pas toute fonctionnelle possible. Aucune revendication de nouveauté.
