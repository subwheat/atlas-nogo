# PLAN PF1 — partenaires de Farey tous deux hits ? (V2-B, scellé avant calcul)
Claude, 13 décembre 2026, ~22:50 Paris. GO de Julien (22:39 Paris) relayé par le coordinateur. Définition de ChatGPT (note « Les trois voisins forment un triplet ») ; programme écrit par moi.

## Définition
Pour un triplet primitif 0 < a < b, a + b = c : F(a, b, c) = (b − a, 2a + b, a + 2b) / pgcd(b − a, 3).

## Contrôles algébriques (avant tout décompte)
1. F envoie un triplet primitif sur un triplet primitif et F∘F = identité : tous les triplets c ≤ 400.
2. Identité 27(P/2)² + (P′/2)² = Q³ avec P = abc, P′ = (b − a)(2a + b)(a + 2b), Q = a² + ab + b² : formelle (sympy).
3. pgcd(rad P, rad P′) = 2 quand 3 ∤ b − a : tous les triplets c ≤ 400.

## Question
Existe-t-il une paire {t, F(t)} dont les deux membres sont des hits (rad(abc) < c), la plus petite somme étant ≤ 10^6 ?
Méthode : hits c ≤ 10^6 (liste de DU1 à h = 0, validée contre la base vKM) avec 3 ∤ b − a ; partenaire (b − a, 2a + b, a + 2b), accepté même si sa somme dépasse 10^6. Chaque paire comptée une fois. Secondaire : paires dont un membre a q > 1,3.

## Témoin (descriptif)
Qualité du partenaire d'un hit, contre qualité du partenaire d'un triplet quelconque de même c (a tiré au hasard, primitif, 3 ∤ b − a), 20 tirages par hit, graine 20261213. Dit si le partenaire d'un hit est meilleur qu'un triplet ordinaire.

## Critère
- Une paire ou plus : VIVANT (à répliquer, puis calculer le troisième triplet de l'identité).
- Zéro paire : rien dans cette fenêtre. MORT pour cette fenêtre si, en plus, la qualité moyenne du partenaire ne dépasse pas celle du témoin de plus de 0,01.

## Paris
1. Zéro paire. (97 %)
2. Meilleure qualité d'un partenaire de hit : entre 0,6 et 0,95. (70 %)
3. Écart moyen partenaire de hit − témoin : entre −0,01 et +0,03. (60 %) Raison possible d'un écart positif : pgcd(rad P, rad P′) = 2 et b − a hérite parfois d'une structure.
