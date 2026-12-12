# PREREG FA14 — que reste-t-il du codec sur les lignes quadratiques réelles (P² − 4Q > 0) ?

Scellé le 2026-12-12 à 11:19 (Paris), avant tout calcul sur ces lignes. Demande de Julien (11:19, « oui », chantier 2 de son message de 11:17). Contexte : FA10, FA12, FA13 (lignes imaginaires : excès = angle + défaut + terme local).

## Question
Sur une ligne réelle, l'angle circulaire disparaît. Le codec se réduit-il à « défaut + terme local », sans rien qui remplace l'angle ? Cela séparerait ce qui vient du cercle de ce qui vient de l'arithmétique de Lucas.

## Lignes
Q = −1 avec P = 1 à 6 ; Q ∈ {2, 3, 5, 7} avec les trois plus petits P > 2√Q, pgcd(P, Q) = 1, D = P² − 4Q non carré. Triplet : V_n² = D U_n² + 4Q^n, réordonné en a + b = c positifs, réduit par le pgcd.

## Prédiction (dérivation de Claude, spéculation jusqu'au test)
E_n = log(c / rad abc) = Δ(U_2n) + K_n + ε_n, avec ε_n = O(|β/α|^n) et K_n dans un ensemble fini de valeurs ½ log D − log r (r rationnel à facteurs premiers dans 2QD), fixé par n modulo de petits entiers. Donc moyenne limite c* = S + L + E[K], sans terme ln 2.

## Calcul
C1 : factorisation directe (PARI) pour 2 ≤ n ≤ 60 ; pour 30 ≤ n ≤ 60, K_n = E_n − Δ(U_2n).
C2 : loi du défaut v_p(U_2n) = r_p + v_p(2n/z_p) (p ∤ 2QD), 2 ≤ n ≤ 60.

## Critère
TUÉE si, sur une ligne, {K_n : 30 ≤ n ≤ 60} arrondi à 10⁻⁹ a plus de 8 valeurs, ou si une valeur n'est pas de la forme ½ log D − log r (r à facteurs dans 2QD, numérateur et dénominateur ≤ 10⁶, à 10⁻⁹), ou si C2 a un écart.
VIVANT sinon : le codec réel = défaut + terme local, l'angle n'a pas de remplaçant.
Exploratoire : moyenne du défaut par crible (p ≤ 10³, n ≤ 20 000) comparée aux lignes imaginaires de FA13.
Pari de Claude : VIVANT.
