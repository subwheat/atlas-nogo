# PREREG FA21 — Lever le statut conditionnel des créateurs 20 063, 3 049, 1 327
Scellé le 2026-12-12 à 13:46 (Paris), après les calculs préparatoires ci-dessous, avant toute factorisation lourde.
Demande : Julien, « Go » (12 déc. 13:41) sur le point 2 (régime à deux étages).

## Question
Aux indices n₀ de FA19, les triplets T_{n₀} des lignes réelles (5,2) p = 20 063 n₀ = 209 ; (7,3) p = 3 049 n₀ = 305 ;
(8,11) p = 1 327 n₀ = 332 sont-ils des hits (q > 1), et le carré de p en est-il le créateur (q ≤ 1 sans lui) ?
Convention (celle de FA19, recontrôlée sur 1 093 : 1,025624 / 0,997260) : E = log c − log rad(abc),
« sans le carré » = E − log p.

## Fait préparatoire (calcul fait avant le scellé, déterministe)
Avec les cofacteurs composites supposés sans carré (E_sf) : E_sf = 7,797 ; 4,425 ; 6,068 et log p − E_sf = 2,110 ; 3,597 ; 1,123.
Un cofacteur non sans carré ne peut que faire monter E. Donc : le hit est certifié sans condition (E ≥ E_sf > 0).
Tout premier caché est > 10⁶, et log 10⁶ > marge : le statut de créateur ⇔ tous les cofacteurs sont sans carré.
Un carré caché s² serait un premier de Lucas–Wieferich de rang d | 2n₀ (s primitif, s ≡ ±1 mod d).

## Protocole
1. Découpage algébrique en parties primitives Φ_d (d | 2n₀) ; factorisation complète par PARI des cofacteurs ≤ 70 chiffres
   (C40, C41 pour (7,3) ; C60, C66 pour (8,11)).
2. Cofacteurs plus gros (C103, C113, C127, C189, C192, C255) : ECM de PARI, budget 20 min de calcul par cofacteur.
   Tout facteur trouvé est testé (premier prouvé ou non, exposant).
3. Recherche ciblée de Lucas–Wieferich aux rangs d des cofacteurs restants : tous les s ≡ ±1 (mod d), s ≤ X = 10¹²
   (s premier, s | U_d, puis s² | U_d ?). Programme C, 128 bits.
4. Pour ce qui reste non factorisé : borne heuristique de la probabilité d'un carré caché, Σ 2/(φ(d)) · Σ_{s > X} 1/(s log s)… écrite
   comme heuristique, pas comme preuve.

## Verdicts (par premier)
- CRÉATEUR CERTIFIÉ : tous les cofacteurs factorisés complètement, sans carré.
- CRÉATEUR CONDITIONNEL : aucun carré trouvé (étapes 1–3), reste des cofacteurs composites ; condition = « pas de LW de rang d entre X et √C ».
- PAS CRÉATEUR (mort) : un carré caché trouvé.
Pari de Claude (avant calcul) : aucun carré trouvé ; les trois restent conditionnels (pas de certification complète possible ici pour C ≥ 100 chiffres) ; 1 327 a le plus de chances d'être certifié seulement si C127 et C255 tombent, ce que je ne crois pas.
