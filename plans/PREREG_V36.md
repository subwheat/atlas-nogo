# PREREG V36 — recompte des géodésiques de Fisher–Ruppeiner et deux témoins (papier C)

Écrit par Claude le 10 décembre 2026, scellé à 15:44 (Paris), AVANT tout calcul de géodésique. Source recomptée : texte d'un autre assistant collé par Julien à 15:33:36 (gel : journal/julien_1533_geodesiques_spheres_exotiques_2026-12-10.txt, sha256 b0eb6def…). Demande : « Gèle le texte et recompte les géodésiques avant de t'en servir » (coordinateur, d'après la décision de Julien « Ok on va pouvoir rédiger »).

## 1. Données et métrique
- Coquille c ∈ [7500, 10000], bornes incluses, a < b, pgcd(a, c) = 1 : N = 6 650 037 (recompté), 16 hits (rad(abc) < c).
- X1 = −ln(abc), X2 = ln(abc/rad(abc)) ; ψ(h_g, h_b) = ln Σ exp(h_g X1 + h_b X2) ; g = Hess ψ (covariance), T_ijk = ∂³ψ (cumulants d'ordre 3) ; Γ^k_ij = ½ g^{kl} T_lij (métrique hessienne).
- Deux ensembles : Éq. (u ≥ 1) et Comp. (tous). K = −D/(4 (det g)²), R = 2K (convention calibrée au tour V34 : sphère K > 0).

## 2. Méthode numérique
- Cumulants EXACTS (sans micro-cellules) sur la grille 131 × 131 de [0 ; 2,6]² (pas 0,02), par sommes séparables. Splines bicubiques de g et T. Validation sur 20 points hors grille tirés au hasard (graine 36) dans [0,1 ; 2,5]² contre le calcul direct : erreur relative maximale < 1e-6 sur g et < 1e-5 sur T, sinon la grille passe à 261 × 261 avant toute géodésique.
- Problème aux limites par tir (DOP853, rtol 1e-11, atol 1e-12) et Newton sur la vitesse initiale, départ = la corde ; convergence |θ(1) − θ_B| < 1e-10.
- Unicité : 6 départs différents par route (corde tournée de ±25° et ±50°, corde × 0,7 et × 1,4). Point conjugué : signe de det ∂θ(t)/∂v0 sur ]0, 1].

## 3. Quantités, lues ainsi dans le texte
- L = longueur de la géodésique ; constance de la vitesse métrique (le texte : < 2e-4).
- E_naïf = ∫₀¹ Δᵀ g(θ_A + tΔ) Δ dt (rampe droite à vitesse constante) ; L_corde = ∫₀¹ √(Δᵀ g Δ) dt.
- Gain total = 1 − L²/E_naïf ; cadence = 1 − L_corde²/E_naïf ; courbure = 1 − L²/L_corde² (lecture principale, car cadence + courbure − produit = total dans la table du texte) ; variante notée : (L_corde² − L²)/E_naïf.
- Freinage = max/min de la vitesse euclidienne |θ̇| le long de la géodésique parcourue à vitesse métrique constante ; point de freinage maximal = point où |θ̇| est minimale. Déflexion = distance signée maximale à la corde (signe + à gauche en allant de A vers B).
- Triangles T1 (Gaz (0,2 ; 0,2), HDL (2,0 ; 0,2), C_LDL (0,4 ; 2,0)) et T2 (HDL, C_LDL, C_HDL (2,2 ; 1,4)) : angles intérieurs mesurés avec g au sommet ; excès = somme − π ; contrôle interne : excès = ∫∫_T K dA (Gauss–Bonnet), écart toléré 0,01 rad.
- Maximum de √det g sur la grille (le texte : au point quadruple (1, 1)). ΔL = L(Comp.) − L(Éq.).

## 4. Tolérances pour « reproduit »
L ± 0,003 ; gains ± 0,2 point ; freinage ± 0,15× ; points ± 0,03 ; angles et excès ± 0,10° ; ΔL ± 0,005. Un chiffre hors tolérance est « non reproduit » et n'entre pas dans le papier.

## 5. Témoins (critères tueurs fixés avant)
- W1, surfusion contre quasi-hits. Le texte lit ΔL (R1 +0,26, R3 +0,27, R4 −0,107) comme un « effet de la surfusion (u < 1) ». Témoin : les 16 non-hits de plus petit u (les plus proches du mur), ajoutés au reste de l'Éq. : ΔL_W1 = L(Éq.) − L(Éq. sans ces 16). Si, sur au moins 2 des 3 routes R1, R3, R4, ΔL_W1 a le signe de ΔL et |ΔL_W1| ≥ ½ |ΔL|, la lecture « effet de la surfusion » est TUÉE (effet des points extrêmes près du mur, pas du passage sous u = 1).
- W2, trapèze idéal (sans arithmétique). Mesure uniforme × c̄^{u−1} sur le trapèze {2 ≤ v ≤ 3, 0 ≤ e ≤ v − 1} (le modèle du tour V34), X1 = −v ln c̄, X2 = e ln c̄, ln c̄ = moyenne de ln c sur la coquille ; quadrature de Gauss–Legendre 120 × 120. Mêmes routes, mêmes quantités. Pour chaque trait : si W2 donne le même signe d'excès sur T1 et sur T2, les signes sont « imposés par le trapèze » ; si le freinage de W2 est à ± 30 % de celui de l'Éq. sur une route, le freinage de cette route est « imposé par le trapèze » ; si le maximum de √det g de W2 est à moins de 0,2 de celui de l'Éq., ce maximum est « imposé par le trapèze ». Ce qui est imposé est écrit comme géométrie du modèle, pas comme arithmétique des triplets.

## 6. Paris de Claude (avant calcul)
- P1 : au moins 10 des 12 longueurs L reproduites.
- P2 : contrôle interne de Gauss–Bonnet tenu sur T1 et T2, pour Éq. et Comp.
- P3 : W1 tue la lecture « effet de la surfusion ».
- P4 : W2 donne les mêmes signes d'excès que l'Éq. sur T1 et T2.

## 7. Hors plan
Aucune autre lecture du texte (« bassin de Widom », « autoroutes cristallines », « tunnel ») n'entre dans le papier autrement que marquée spéculation, sauf si elle découle d'un chiffre reproduit et d'un témoin survécu ci-dessus.
