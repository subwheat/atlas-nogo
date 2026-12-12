# PREREG FA12 — le codec de la ligne dyadique se transporte-t-il sur la ligne x² + 2y² = 3^n ?

Scellé le 2026-12-12 à 09:49 (Paris), avant tout calcul sur cette ligne. Demande de Julien (09:48, « oui lance » : tester le transfert du codec sur une autre ligne à un paramètre). Contexte : FA10, FA11, note familles_abc (papier_C/familles_abc/), lecture de Roulleau (arXiv 2612.15853).

## Question
Le codec de la ligne dyadique (excès = angle + défaut de Lucas + constante) est-il propre à Q(√−7), ou est-il structurel ? On le transporte sur la ligne la plus proche : α = 1 + √−2 (norme 3, discriminant −8), α^n = a_n + b_n√−2, a_n² + 2b_n² = 3^n. Triplets T_n = (a_n², 2b_n², 3^n), n ≥ 2, premiers entre eux (3 est décomposé, a_n impair).

## Codec transporté (dérivation de Claude, spéculation jusqu'au test)
U = suite de Lucas (P, Q) = (2, 3), U_n = b_n, U_2n = 2a_nb_n ; θ = arctan √2.
E_n = log(c / rad abc) = −log|sin 2nθ| + Δ(U_2n) − log 3 + ½ log 2,  Δ(m) = log(|m| / rad m).
Loi du défaut : v_2(U_2n) = 1 + v_2(n) ; pour p ∤ 6, v_p(U_2n) = r_p + v_p(2n / z_p) si z_p | 2n, 0 sinon (z_p = rang d'apparition, r_p = v_p(U_{z_p})).
Moyenne limite prédite : c*_3 = ln 2 + S_3 + L_3 − log 3 + ½ log 2, avec S_3 = Σ_{p ≠ 3} log p / ((p − 1) z'_p), z'_2 = 1, z'_p = z_p / pgcd(z_p, 2) ; L_3 = Σ (r_p − 1) log p / z'_p sur les Lucas–Wieferich de (2, 3) trouvés jusqu'à 10^8.

## Calcul
C1 (identité exacte) : E_n par factorisation directe (PARI) pour 2 ≤ n ≤ 150, comparé au codec (écart toléré 10⁻⁹).
C2 (loi du défaut) : pour ces n, chaque v_p(U_2n) comparé à la loi.
C3 (moyenne) : M(N) = moyenne de E_n pour 2 ≤ n ≤ N = 200 000, angle en haute précision, défaut par la loi (validée en C2) ; S_3 tronqué à 10^7 et 10^8.

## Critère
TUÉE (« le codec ne se transporte pas ») si C1 ou C2 a un seul écart, ou si |M(200 000) − c*_3| > 0,03.
VIVANT sinon.
Exploratoire, hors verdict : c*_3 comparé à ln 2 (la quasi-compensation de FA10 se répète-t-elle ?) et aux pics d'angle (réduites de 2θ/π).
Paris de Claude : VIVANT ; c*_3 loin de ln 2 (écart > 0,05).
