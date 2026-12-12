# PREREG V38 — recompte de deux points du § 3 du manuscrit de l'autre assistant (catalogue des triplets extrêmes, coquille [900, 1200])

Écrit par Claude le 10 décembre 2026, scellé à 16:10 (Paris), avant tout calcul. Source : manuscrit collé par Julien à 15:48:57 (gel journal/julien_1548_…, sha256 3a7f999e…), § 2, § 3.2 et § 3.3. But : savoir si ces chiffres peuvent entrer dans le papier C v0.1 comme recomptés.

## A. Catalogue des triplets extrêmes (§ 2 et § 3.2)
Définition : a + b = c, pgcd 1, 1 ≤ a < b, c ≤ 250 000, q = ln c / ln rad(abc) ≥ 1,15. Énumération exacte : rad(abc) = rad(a) rad(b) rad(c) ≤ c^{1/1,15} impose rad(c) ≤ c^{1/1,15} et rad(a) ≤ c^{1/1,15}/rad(c) ; tous les a ≤ (c − 1)/2 qui satisfont la seconde condition sont testés. Seuil vérifié en précision décimale de 50 chiffres quand |ln c − 1,15 ln rad| < 1e-9.
Chiffres du texte (tolérance : exacts pour les comptes, ± 0,1 point pour les pourcentages, ± 0,001 pour les moyennes) :
- N = 129 ; 101 avec a ≥ 2 ;
- 27/129 = 20,9 % dans v_g ∈ [1,99 ; 2,01), ⟨e_b⟩ = 1,194 ;
- « vallée » 3,9 % sur [2,01 ; 2,20) ; « massif » culminant à 24,8 % sur [2,60 ; 2,80), ⟨e_b⟩ = 1,896 (deux lectures : moyenne sur la case [2,60 ; 2,80), ou sur tout v_g ≥ 2,20) ;
- § 2 : 39 des 101 hits a ≥ 2 vérifient M a < c avec M = rad(a) rad(b) (38,6 %).
Note fixée avant calcul : pour a ≥ 2, v_g ≥ 1 + ln(2(c − 2))/ln c ≥ 2,0558 (calculé à 16:06) ; la partie [2,01 ; 2,0558) de la vallée est vide pour TOUT triplet, pas seulement pour les hits. On rapporte la part de la « vallée » imposée par cette borne.

## B. Coquille c ∈ [900, 1200] (§ 3.3)
Construction de V35 (X1 = −ln abc, X2 = ln(abc/rad), poids exp(h_g X1 + h_b X2), triplets a < b, pgcd 1, bornes incluses). Chiffres du texte :
- N = 95 850 (exact) ;
- Cov(v_g, e_b) > 0 sur 92,0 % de la grille 53 × 53 de [0 ; 2,6]² (± 0,1 ; lecture « coquille complète », la lecture « équilibre seul » est rapportée aussi) ;
- coupe h_g = 1,50 : ⟨u⟩ minimum 0,9507 en h_b* = 2,11 ; coupe h_b = 1,60 : ⟨u⟩ minimum 0,9212 en h_g* = 2,15 (tolérances ± 0,0005 sur u, ± 0,02 sur l'argmin ; coupes au pas 0,001 sur [0 ; 2,6]).

## Témoin (critère tueur fixé avant)
- WB : aux deux minima, nombre effectif de triplets N_eff = (Σw)²/Σw² et part du poids portée par le triplet le plus lourd. Si N_eff < 10 aux deux minima, ou si un seul triplet porte au moins la moitié du poids à l'un d'eux, la lecture « inversion thermodynamique de la coquille » (« 4 °C », « fusion par pression ») est TUÉE : le minimum est l'effet de quelques triplets (comme le plancher de courbure en V34 et V35). On nomme ces triplets.

## Paris de Claude (avant calcul)
- P1 : les comptes de A sont exacts (129, 101, 27, 39).
- P2 : les deux ⟨e_b⟩ sont reproduits dans l'une des deux lectures.
- P3 : N et le 92,0 % de B sont reproduits.
- P4 : les deux minima de B sont reproduits.
- P5 : WB tue la lecture « inversion thermodynamique » (N_eff < 10 aux deux minima).
