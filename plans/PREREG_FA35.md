# PREREG FA35 — Hits forts aux rangs premiers 5 à 23 : 17 est-il un seuil ?

Scellé le 12 déc. 2026 à 23:07 (Paris), avant tout calcul. Demande de Julien (12 déc. 23:03, « ok go »).

## Question
Dans la boîte exhaustive de FA33 (lignes de Lucas imaginaires primitives), à partir de quel rang premier n les hits de qualité q ≥ 1,2 (et q > 1,3) disparaissent-ils ? Le rang 17 (0 hit, FA33) est-il un vrai seuil ?

## Boîtes (choisies d'après le coût mesuré avant scellement : 0,9 ms, 11 ms et 64 ms par ligne à Q ≈ 20 000 pour n = 13, 19, 23)
- n = 5, 7, 11, 13, 19 : P > 0, 2 ≤ Q ≤ 20 000, P² < 4Q, pgcd(P, Q) = 1 (2 292 619 lignes, comme FA33).
- n = 23 : même définition, mais 2 ≤ Q ≤ 10 000 (coût), dit comme tel.
- n = 17 : repris de FA33 (pas recalculé).

## Définitions (celles de FA33, n à la place de 17)
U, V de Lucas ; f = |U_n| (facteur F_n), g = |V_n/P| (facteur F_2n) ; triplet (P²g², D f², 4Qⁿ) réduit par son pgcd ; R = rad(2·P·Q·D·f·g) ; q = log c / log R. Factorisation complète par PARI ; facteurs > 2⁶⁴ prouvés par isprime. Décisions par comparaisons entières : q ≥ 1,2 ⇔ R⁶ ≤ c⁵ ; q > 1,3 ⇔ R¹³ < c¹⁰.

## Sorties par rang
N lignes ; nombre de lignes avec q ≥ 1,2 ; avec q > 1,3 ; avec q > 1 ; q maximal et sa ligne ; liste des lignes q ≥ 1,2 (si moins de 1 000). Exploratoire : nombre de doubles répétitions (carré de premier dans f et dans g).

## Lecture (critère écrit avant)
- Le « seuil » est le plus petit rang n₀ testé tel que 0 hit q ≥ 1,2 pour tous les rangs testés ≥ n₀.
- 17 est un VRAI SEUIL si au moins un hit q ≥ 1,2 existe au rang 13 (le rang testé juste en dessous) et 0 aux rangs 19 et 23.
- 17 N'EST PAS UN SEUIL si le rang 13 a 0 hit q ≥ 1,2 (le seuil est alors plus bas) ou si 19 ou 23 en ont au moins un.
- Même lecture, secondaire, pour q > 1,3.

## Paris de Claude (avant calcul)
- Des hits q ≥ 1,2 existent aux rangs 5 et 7 (petites lignes), aucun aux rangs 11, 13, 19, 23. Donc : 17 n'est pas un seuil ; le seuil observé est ≤ 11.
- q maximal décroît avec n au-delà de 11.

## Hors du plan
T4 n'est pas touché. Aucune réduction de la boîte après scellement.
