# PREREG — Tour 12 (papier C) : le losange de Farey dans la dynamique du kit

Écrit par Claude le 2026-12-10 à 00:22 (Paris), avant tout calcul. Suggestion envoyée à Grok vers 00:20 ; objections lues à 00:23, toutes retenues.
Calcul de Claude (code/t12/losange_t12.py, qui réutilise lyap de toy.py). Réplication indépendante demandée à Grok, à l'aveugle, avec son code du tour 8.

## Modèle
1. Quatre nœuds : M (source), O (puits), u et v (milieux des deux bras). Arêtes M–u, u–O, M–v, v–O d'amplitude 1 (g = 1) ; diagonale u–v d'amplitude κ. κ multiplie l'amplitude de couplage, comme g, pas son carré. H_xy = +J, une phase φ sur une arête multiplie H_xy par e^{iφ}.
2. Dynamique du tour 8, inchangée : taux 1e-6 partout, +0,5 en M, +1 en O, +2 sur un nœud bloqué ; A = −iH − Γ/2 ; A X + X A† = −|M⟩⟨M| ; P = (Γ_O + 1e-6)·X_OO. Aucune renormalisation par Jmax : l'amplitude 1 des bras reste l'unité (à κ = 2 la plus grande amplitude vaut 2 : descriptif seulement).
3. I₂ = pAB − pA − pB + p0 ; pA : v bloqué ; pB : u bloqué ; p0 : les deux. LECTURE PRINCIPALE (a) : le blocage est un taux local, la diagonale reste en place (code du tour 8 tel quel). A_π = I₂ calculé avec les phases du placement.
4. Placements, phases limitées à 0 et π ; flux (triangle côté M ; triangle côté O) : P1 = π sur M–v, flux (π, 0) ; P2 = π sur v–O, flux (0, π) ; P3 = π sur u–v, flux (π, π), grand cycle sans flux.
5. Référence unique : A_ref = A_π(P1, κ = 0), c'est-à-dire le jouet du tour 8 à 2 sauts et g = 1 (valeur à lire dans toy.py ; le −0,3413 cité par Grok est la valeur à 6 sauts).

## Contrôles (doivent passer, sinon le code est faux)
- A_ref égal à la valeur de toy.py (2 sauts, g = 1) à 1e-10 près.
- À κ = 0 : A_π(P2) = A_π(P1) ; A_π(P3) = I₂ plat.
- Jauge : même flux posé sur une autre arête (π sur M–u pour P1 ; π sur u–O pour P2 ; π sur M–u et u–O pour P3) : les quatre termes identiques à 1e-10 près, pour κ = 0,25 ; 0,5 ; 1 ; 2.

## Décision (κ = 1 seul, lecture (a), placements P1 et P2 seulement)
ρ_i = A_π(P_i, κ = 1) / A_ref (rapport avec signe).
- « le losange porte l'effet » si max(ρ1, ρ2) ≥ 0,5 (un placement suffit : asymétrie déclarée) ;
- « la diagonale l'efface » si |ρ1| ≤ 0,1 et |ρ2| ≤ 0,1 ;
- « la diagonale renverse l'effet » si min(ρ1, ρ2) ≤ −0,5 sans que la première issue soit atteinte ;
- sinon « non tranché ».

## Descriptif, sans verdict
κ = 0 ; 0,25 ; 0,5 ; 2 ; placement P3 ; I₂ plat à chaque κ ; les quatre termes à κ = 1 ; lecture (b) (le nœud bloqué perd ses arêtes) ; passe symétrique Γ_M = Γ_O = 0,75.

## Pari de Claude, écrit d'avance, avec son argument
- « Le losange porte l'effet. » Argument : avec P1, M se couple à (u − v), O à (u + v) ; la diagonale envoie (u − v) sur lui-même (valeur propre −κ) ; donc pAB = 0 exactement pour tout κ, comme sans diagonale. La symétrie qui protège l'annulation est le MIROIR qui échange u et v en fixant M et O, pas le demi-tour du tour 11 (qui échange aussi M et O).
- Deuxième pari : A_π(P3, κ) = I₂ plat(κ) à 1e-10 près pour tout κ (changer κ en −κ se compense par une conjugaison et un changement de signe en M et O).
- Ce qui me donnerait tort : pAB(P1, κ = 1) non nul, ou ρ1 < 0,5.

## Portée
Le losange n'est « de Farey » qu'au niveau du graphe (g = 1, κ = 1) ; la dynamique est celle du kit. Un « porte l'effet » ne dit rien sur l'arithmétique : il dit seulement que la diagonale de Farey ne détruit pas l'interféromètre à deux bras.
