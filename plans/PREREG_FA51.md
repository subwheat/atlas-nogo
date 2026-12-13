# PLAN ID1 — identités polynomiales à défaut ±1 (scellé avant calcul)
Claude, 14 décembre 2026, ~00:10 Paris. GO de Julien (« go », 23:58 Paris) relayé par le coordinateur, pour la « piste 3 » du texte collé. Définitions des gabarits : celles du texte collé, précisées ici par moi.

## Objet
Trois polynômes non constants a0, a1, a2 de Z[u], premiers entre eux deux à deux, avec ε0·a0 + ε1·a1 + ε2·a2 = h, h = ±1. D = plus grand degré, N0 = degré du radical de a0·a1·a2.
- Gabarit A : N0 < D. Alors q tend vers D/N0 > 1 le long des entiers u.
- Gabarit B : N0 = D et un facteur linéaire simple αu + β (exposant 1) dans l'un des termes. En le spécialisant en puissance k-ième, q tend vers kD/(kD − k + 1) > 1.
Compte de paramètres fait avant : N0 inconnues + 3 scalaires − (D + 1) équations − 2 (changement affine de u) = N0 − D. Le gabarit A est donc surdéterminé ; le gabarit B est de dimension 0 (nombre fini de solutions sur les complexes, rationalité non garantie).

## Recherche (exhaustive dans une boîte)
a0 = c1·P1^e1, a1 = c2·P2^e2, a2 = a0 + a1 − h (quelconque : son radical est calculé, donc toutes ses formes sont couvertes).
- degrés d1, d2 de 1 à 5 ; exposants e1, e2 ≥ 2 ; d_i·e_i ≤ 10 ; D = degré maximal des trois, 5 ≤ D ≤ 10 ;
- coefficients de P_i : |coef| ≤ 3 (degrés 1, 2), ≤ 2 (degré 3), ≤ 1 (degrés 4, 5) ; coefficient dominant > 0 ;
- c1 dans {1, 2, 3}, c2 dans ±{1, 2, 3}, h = ±1 ;
- variante B' : a0 = c1·u·P1^e1 (facteur linéaire simple u imposé), mêmes boîtes, P1(0) ≠ 0.
Conservés : pgcd(P1, P2) = 1, a2 non constant, N0 ≤ D + 1 (les N0 = D + 1 sont notés comme « presque »).

## Filtre arithmétique
Une identité retenue (A, ou B avec facteur linéaire simple) n'est comptée que s'il existe des entiers u, 2 ≤ |u| ≤ 2000, où les trois valeurs sont impaires, de valeur absolue > 1 et premières entre elles deux à deux. (Nécessaire pour un défaut ±1 à termes premiers entre eux ; l'infinité est vérifiée ensuite à la main si un cas survit.)

## Critère
- VIVANT : au moins une identité de gabarit A ou B passant le filtre. À revérifier à la main, puis calcul de la limite de q.
- MORT DANS CETTE BOÎTE : aucune. Ne dit rien hors de la boîte (coefficients plus grands, trois termes tous composés de plusieurs facteurs, degré > 10).

## Contrôle du programme
Le programme doit retrouver, en remplaçant h par 2 dans la même boîte, l'identité connue (u² − u − 1)³ + (u² + u − 1)³ = 2u⁶ − 2 (N0 = 5 < D = 6). Ce contrôle est lancé avant la recherche.

## Paris
1. Gabarit A : aucune identité passant le filtre. (90 %)
2. Gabarit B : aucune identité passant le filtre. (65 %)
3. Avant filtre arithmétique : au moins une identité avec N0 ≤ D et polynômes premiers entre eux. (60 %)
