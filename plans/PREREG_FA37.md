# PREREG FA37 — Combien de premiers certifient un hit ? B(a, b, c) sur le catalogue de l'atlas

Scellé le 13 décembre 2026 à 01:06 (heure de Paris), AVANT tout calcul. Auteur du plan : Claude (IA), à la demande de Julien (« go », 13 déc. 00:56). Origine : plan « Trois prochains tests pour abc » de ChatGPT (IA), partie 1.

## Question
Sur les triplets abc connus de l'atlas, combien de premiers faut-il en pratique pour « certifier » un hit fort, et le cas « deux premiers mobiles » (un sur b, un sur c) couvre-t-il la plupart d'entre eux ?

## Données
- `data/v51_hits_c3e7.txt` du dépôt atlas-nogo, sha256 983b9cb6f21a7205984de93f0c7300f677357a01bdeb8946818cfffcbe9637a6 : 5 529 triplets a + b = c, pgcd 1, a < b, rad(abc) < c, c ≤ 3·10^7.
- Tranche c ≤ 10^6 : les 1 269 premiers triplets du même fichier.
- Attention, écrit avant calcul : ce catalogue est celui des q > 1, pas q > 13/10. B est fini seulement si q > 13/10. On s'attend donc à ce que la plupart des triplets aient B = +∞.

## Définitions (celles du plan de ChatGPT)
θ = 3/13, N = abc. Pour S ⊂ {p : v_p(N) ≥ 2} : M_S = ∏ p, E_S = ∏ p^(v_p(N)−1). S est un certificat si E_S > ab · c^θ, test exact en entiers : E_S^13 > (ab)^13 · c^3. B(a, b, c) = min M_S sur les certificats, +∞ s'il n'y en a pas. On note aussi s_min = le plus petit |S| d'un certificat, et le |S| du certificat qui atteint B.

## Calcul
Factorisation exacte (PARI ou division d'essai), énumération de tous les sous-ensembles des premiers répétés (au plus 2^r, r petit).

## Sorties
1. Nombre de triplets avec B fini, dans chaque tranche (c ≤ 10^6, c ≤ 3·10^7). Contrôle C0 : B fini ⇔ q > 13/10, vérifié triplet par triplet.
2. Parmi les B finis : distribution de s_min (1, 2, 3, ...) ; part avec un certificat à deux premiers ; pour ceux-là, vérifier que les deux premiers sont sur b et c (pas a), un par terme (énoncé démontré du plan : contrôle C1).
3. Distribution de η = log B / log c : min, médiane, max ; nombre avec η ≤ 1/13 ; nombre avec η ≤ 10/13 (doit être tous : contrôle C2, car B ≤ rad(N) < c^(10/13)).
4. Liste complète des triplets à B fini (a, b, c, q, B, η, S).

## Critère (écrit avant)
- Question principale : « deux premiers mobiles couvre la plupart des hits » est VRAI si au moins la moitié des triplets à B fini (sur 3·10^7) ont s_min = 2, FAUX sinon.
- Secondaire : le filtre η ≤ 1/13 est NON VIDE sur le catalogue s'il contient au moins un triplet.
- Si moins de 10 triplets ont B fini, le verdict est INDÉTERMINÉ (échantillon trop petit), quel que soit le résultat.

## Paris de Claude (avant calcul)
- P1 : entre 5 et 40 triplets ont q > 13/10 jusqu'à 3·10^7.
- P2 : s_min = 2 pour la majorité d'entre eux.
- P3 : aucun n'a η ≤ 1/13.

## Ce que le test ne dit pas
Un catalogue jusqu'à 3·10^7 ne dit rien d'asymptotique ; il décrit la forme des hits connus, pas une borne.
