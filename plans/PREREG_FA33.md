# PREREG FA33 — Rang 17 : recompte indépendant et bruit attendu des doubles répétitions

Scellé le 12 déc. 2026 à 22:01 (Paris), avant tout calcul. Demande de Julien (12 déc. 21:58, « oui les deux »).

## Questions
1. Recompte indépendant (notre code, pas celui de ChatGPT, qui n'est pas exécuté) du calcul « Lucas17 » de ChatGPT.
2. Les 36 lignes « à double répétition » sont-elles du bruit ? Autrement dit, leur nombre est-il celui qu'on attend si chaque facteur a ses carrés indépendamment, avec les densités locales exactes ?

## Boîte et définitions (celles de la note Lucas17)
- Lignes : couples d'entiers P > 0, 2 ≤ Q ≤ 20 000, P² < 4Q, pgcd(P, Q) = 1. D = 4Q − P².
- U, V : W_{j+2} = P W_{j+1} − Q W_j, (U₀, U₁) = (0, 1), (V₀, V₁) = (2, P). f = |U₁₇| (facteur F₁₇), g = |V₁₇/P| (facteur F₃₄).
- Triplet : (P²g², D f², 4Q¹⁷) divisé par son pgcd (calculé en entiers) ; c = troisième terme réduit ; R = rad(2·P·Q·D·f·g) ; q = log c / log R.
- Décision q ≥ 1,2 : comparaison entière R⁶ ≥ c⁵. q > 1,3 : R¹³ < c¹⁰ (comparaisons exactes).
- « Répétition dans un facteur » : un premier p avec p² | f (resp. g). « Double répétition » : une répétition dans f ET une dans g.
- Factorisation : PARI (cypari2) factor ; tout facteur > 2⁶⁴ est soumis à isprime (preuve de primalité).

## Calcul 1 (recompte)
Sorties : N lignes ; nombre de lignes avec q ≥ 1,2 ; avec q > 1,3 ; liste des doubles répétitions (P, Q, premiers répétés) ; q maximal parmi elles ; plus grand premier répété parmi elles ; N₁₇ (lignes avec répétition dans f), N₃₄ (dans g). Exploratoire (hors verdict) : q maximal sur toute la boîte et nombre de lignes avec q > 1.
Critère de concordance : CONCORDE si N = 2 292 619, 0 ligne avec q ≥ 1,2, même ensemble de 36 lignes (fichier Lucas17_doubles.csv), record q = 1,030129 en (75, 1901), plus grand premier répété 38 693. Sinon : DISCORDE, avec la liste des écarts.

## Calcul 2 (modèle de bruit)
- Densité locale exacte, pour p ≡ ±1 mod 34 : P(p² | F_s) = δ_p = 8(1 − 1/p)/p² (p ∤ P : facteur 1 − 1/p ; 8 racines simples de F_s en Q/P² mod p, chacune relevée en une classe mod p² ; c'est la densité 8(1−1/p)/p de p | F_s multipliée par la proportion 1/p de FA26). Pour p = 17 : pas de carré (v₁₇ ≤ 1).
- Modèle : pour chaque ligne, π(P, Q) = 1 − Π_{p ≡ ±1 mod 34, p² ≤ (4Q)⁸} (1 − δ_p), le même pour les deux facteurs ; indépendance entre f et g. Attendu : E = Σ_lignes π(P, Q)².
- Test secondaire, sans modèle : E' = N₁₇·N₃₄/N (indépendance seule, fréquences observées).
- Critère : BRUIT (H₀ survit) si 36 est dans l'intervalle de Poisson à 95 % autour de E (p bilatéral ≥ 0,05) ; sinon EXCÈS (si 36 > E) ou DÉFICIT (si 36 < E). Même lecture pour E' (secondaire).
- Contrôle du modèle (C1) : N₁₇ et N₃₄ observés doivent être dans l'intervalle de Poisson à 95 % autour de Σ π(P, Q). Si C1 échoue, le verdict du calcul 2 est INDÉCIS.

## Paris de Claude (avant calcul)
- Recompte : CONCORDE (probabilité 0,8).
- E entre 25 et 50 ; verdict BRUIT.

## Hors du plan
T4 n'est pas touché. Le code de ChatGPT n'est pas exécuté (lu seulement si un écart l'exige).
