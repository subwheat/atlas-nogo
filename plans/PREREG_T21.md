# PREREG_T21 — « deux pavages cousus sur un tore » : pavages SL2 du tore (Morier-Genoud, Ovsienko, Tabachnikov) et le 12-gone

Rédigé par Claude, 2026-12-10, avant tout calcul. ÉCART DÉCLARÉ : Mac injoignable, ni objections ni réplication de Grok.

## Origine
- Julien, 02:06 : « variante 2 : un pavage sur le demi tore cornu hémisphère nord, un second pavage sur le demi tore cornu hémisphère sud, l'équateur est la zone de contact de l'horizon infini (cercle extérieur du pavage) pour les deux, plusieurs projections de centre différents doivent être testées ».
- Tour 20 : chaque état du 12-gone est un polygone de Farey ; piste notée : pavages SL2 du tore.

## Source relue en ligne (par résumé de l'outil, PDF arXiv:1402.5536)
- Pavage SL2 : tableau infini (a_(i,j)) dont tout mineur 2×2 adjacent vaut 1. (n, m)-antipériodique : a_(i,j+n) = −a_(i,j), a_(i+m,j) = −a_(i,j).
- Théorème 2 : bijection entre les pavages (n, m)-antipériodiques qui contiennent un domaine fondamental rectangulaire m×n d'entiers positifs et les triplets (q, q', M) : q et q' deux premières lignes de frises (ordres n et m), M = (a b ; c d) unimodulaire à coefficients entiers positifs, avec q_0 < b/a et q'_0 < c/a (4.1).
- Construction (6.1) : a_(i,j+1) = q_j a_(i,j) − a_(i,j−1), a_(i+1,j) = q'_i a_(i,j) − a_(i−1,j), bloc initial (a_00 a_01 ; a_10 a_11) = M. Lemme 6.1.1 : le bloc 0 ≤ i ≤ m−1, 0 ≤ j ≤ n−1 est positif.
- Théorème 3 : les entrées sont des distances de Farey entre les sommets d'un n-gone et ceux d'un m-gone ; la preuve plonge les deux polygones dans un plus grand polygone de Farey. Exemple 7.1.1 : q = (1, 2, 2, 1, 3), q' = (2, 1, 2, 1), M = (2 5 ; 7 18).
STATUT : théorème publié. Rien de nouveau n'est attendu ; ma part : vérifier que je le lis bien, puis le poser sur le 12-gone de Julien.

## Attendus
G1 (contrôle de lecture, exemple de l'article) : le tableau construit a tous ses mineurs 2×2 égaux à 1, est antipériodique (5 en colonnes, 4 en lignes), et son bloc 4×5 est positif.
G2 (contrôle de lecture, tore 6×6) : pour les 14 × 14 couples de triangulations d'hexagones et toutes les matrices M unimodulaires positives à coefficients ≤ 40 : bloc 6×6 positif ⟺ (4.1). Zéro exception attendue. (Sens ⟹ dérivé à la main : a_(0,−1) = q_0·a − b = −a_(0,5) < 0.) Descriptif sans attendu : nombre de triplets à bloc positif dont la plus grande entrée est ≤ 5, 10, 20, 40.
G3 (dérivé à la main, le pont avec le 12-gone) :
 (a) les états du 12-gone qui contiennent les diagonales (0,5) et (6,11) sont 14 × 14 × 2 = 392 : deux hexagones (sommets 0..5 et 6..11) et un losange de couture (0, 5, 6, 11) ;
 (b) pour chacun, le tableau T(i, j) = m(j, 6 + i), i, j = 0..5 (ce que le sommet 6 + i de l'hexagone sud voit du sommet j de l'hexagone nord, dénominateurs du tour 20) est positif, a ses 25 mineurs intérieurs égaux à +1, et coïncide avec le tableau reconstruit par les récurrences de l'article à partir de (q_A, q_B, M) où q_A, q_B sont les nombres de triangles DANS chaque hexagone et M = (T(0,0) T(0,1) ; T(1,0) T(1,1)) ; le prolongement antipériodique a tous ses mineurs à +1 ;
 (c) (4.1) tient pour les 392 ; les 392 tableaux sont distincts ;
 (d) la couture se lit aux quatre coins : (T(0,0), T(0,5) ; T(5,0), T(5,5)) = (1, 1 ; 1, 2) si la diagonale du losange est (0,6), et (2, 1 ; 1, 1) si c'est (5,11).
G4 (descriptif, sans attendu) : plus grande entrée des 392 tableaux (minimum, maximum, états qui les réalisent).
Pas de pari ce tour : tout est contrôle ou dérivation.

## Ce qui tuerait la lecture
- G1 ou G2 faux : je lis mal le théorème (ou le résumé de l'outil est faux).
- G3(b) faux : le 12-gone ne contient pas de « deux pavages cousus » au sens de l'article.

## Objections contre moi-même
- Dans le théorème, les deux polygones sont dans le MÊME disque de Farey, de part et d'autre d'un losange ; chez Julien, deux disques collés par l'horizon. Ressemblance à dire comme telle.
- « 6×6 » vient ici de 12 = 6 + 6 ; l'égalité avec la taille du tore du kit ne prouve rien.
- Première dérivation de l'étiquetage de G3 fausse (sommet à l'infini mal placé), refaite avant calcul avec des fractions toutes finies.
- Aucun lien attendu avec abc, I₂, K = 1, M3.
scellé à 05:56:54 (Paris)
