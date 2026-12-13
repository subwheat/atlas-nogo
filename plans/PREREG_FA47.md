# PLAN P2 — de p | d_j à p² | d_j : une information de plus sur le départ ? (scellé avant calcul)
Claude, 13 décembre 2026, ~21:05 Paris. GO de Julien (« yes », 20:59 Paris) relayé par le coordinateur.

## Population
Départs primitifs a < b, a + b = c impair, c ≤ X = 6000 (≈ 3,6 millions). Réplique à X = 3000.

## Couples (premier, date) fixés à l'avance
Date j + 1 avec p ≡ ±1 mod 2^(j+2) :
- j = 1 : p = 7, 17, 23, 31, 41, 47
- j = 2 : p = 17, 31, 47, 79, 97
- j = 3 : p = 31, 97, 127, 191, 193

## Cible et témoins
Récurrence signée D_0 = b − a, C_0 = c, D_{i+1} = 2D_i² − C_i², C_{i+1} = C_i² (|D_j| = d_j).
Pour un départ avec p | d_j, poser u = D_j / C_j mod p², donc u = p·k, k dans Z/p.
- Cible : k = 0, c'est-à-dire p² | d_j.
- Témoins négatifs : les p − 1 classes k ≠ 0. Même premier, même date, même condition modulo p, même quantité d'information lue sur l'écart brut (son deuxième chiffre p-adique), mais pas de carré. Par Hensel (racines simples), chaque classe k contient exactement un relèvement par direction : les p classes ont la même taille attendue.

## Mesure
Caractères du départ, fixés :
- F1 : (a mod 4, c mod 8) ;
- F2 : a/c en 8 tranches égales de (0, 1/2) ;
- F3 : c/X en 4 tranches égales ;
- F4 : (a mod 3, c mod 3) ;
- F5 : (a mod 5, c mod 5).
Pour chaque classe k : G_k = somme sur F1…F5 de 2·N_k·KL(loi de F dans la classe k ‖ loi de F parmi tous les départs avec p | d_j), en nats. Information en bits : I_k = G_k / (2 N_k ln 2).
Rang de G_0 parmi les p valeurs ; valeur p du couple = (nombre de k avec G_k ≥ G_0) / p.
Combinaison des 15 couples : méthode de Fisher (les valeurs p discrètes la rendent prudente).

## Critère
VIVANT seulement si : Fisher p < 0,01 ET médiane sur les couples de G_0 / médiane_k(G_k) > 1,2, aux deux tailles X.
Sinon MORT : à premier, date et condition locale fixés, le carré ne dit rien de plus sur ces caractères que n'importe quel autre deuxième chiffre.

## Paris
1. MORT. (90 %)
2. Médiane du rapport G_0 / médiane(G_k) entre 0,7 et 1,4. (80 %)
3. Aucun couple avec valeur p individuelle < 1/p·2 (c.-à-d. G_0 jamais premier ou deuxième) dans plus de 2 couples sur 15. (70 %)

## Limites déclarées
Cinq caractères choisis par moi : un MORT ne couvre que ceux-là. Boîte finie : pour p = 191, 193, p² ≈ 37 000 et chaque classe ne compte que quelques centaines de départs. SR1 / SR1b (49 | d_1) avaient déjà donné MORT pour p = 7, j = 1 : ce test l'étend à 15 couples et à d'autres caractères. Aucune revendication de nouveauté.
