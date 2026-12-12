# PREREG V41 : tests tueurs des deux survivants de V40

Rédigé par Claude le 10 décembre 2026, de 21:27 à 21:28 (Paris), avant tout calcul. Scellé par empreinte sha256 et copié sur le Mac avant le lancement.

## 0. Origine

- V40 (resultats/V40_trois_pistes_folles_2026-12-10.md) : piste 1 TUÉE ; piste 2 SURVIT à la règle, mais avec un nul qui ne garde pas les fréquences des premiers ; piste 3 SURVIT par K3-A (R_A = 4,71, p ≈ 9·10⁻²⁰).
- Annoncé à Julien à 21:26 : « Je scelle maintenant les deux tests tueurs (V41) ». GO de calcul : le mien (cadre fixé par Julien : « le GO de calcul t'appartient »), dans le prolongement de « Teste les 3 ».
- Données : catalogue V40, code/v40/v40_catalogue_hits_c1e6.txt (sha256 000461715d48182ffdf401ee3a8c6ed0bd4886ada28f1650c090e1666d4692df, 1 269 hits). Le script vérifie l'empreinte et le nombre de lignes, sinon arrêt.

## 1. Piste 2 : un nul qui garde la loi des premiers

- Graphe biparti hits × premiers p ≥ 11, comme dans V40.
- Nul N2c : matrices binaires de mêmes marges (chaque premier garde son nombre de hits, chaque hit son nombre de premiers), tirées par une chaîne « Curveball » : à chaque pas, deux hits distincts tirés au hasard mettent en commun leurs premiers non partagés et se les redistribuent au hasard, chacun gardant son nombre. Seuls les hits qui ont au moins un premier p ≥ 11 entrent dans la chaîne (n′ hits). Départ du graphe réel, 50·n′ pas de chauffe, puis un tirage tous les 5·n′ pas, 1000 tirages. Générateur random.Random de Python, graine 8000.
- M (plus grand nombre de hits par premier) est fixé par construction. Statistiques : E2 = nombre de paires de hits partageant au moins deux premiers (grappes) ; L = taille de la plus grande composante connexe (chaînes) ; E (paires partageant au moins un premier) rapporté sans décider.
- Ensemble du verdict : un hit par valeur de c (celui de plus grand q, comme V40 s2), car des hits de même c partagent tous les premiers de c.
- Verdict : SURVIT si E2 ou L dépasse le centile 99 du nul ; TUÉE si E2 et L sont tous deux ≤ centile 95 ; INDÉCISE sinon. Centiles numpy, interpolation linéaire.
- Sensibilités sans décider : tous les hits (p ≥ 11) ; un hit par c avec p ≥ 29. Même chaîne, même graine.
- Diagnostic de la chaîne : autocorrélation de E2 entre tirages successifs, et moyennes des 100 premiers et des 100 derniers tirages.

## 2. Piste 3 : le carré agit-il au-delà de ses résidus ?

- Lecture à tuer (SPÉCULATION) : c = y^m fait plus de hits (1, c − 1, c) parce que c − 1 = y^m − 1 est plus souvent divisible par les petits premiers ; pour un carré, 8 divise c − 1 si y est impair, 3 divise c − 1 si 3 ne divise pas y, et un premier impair p ∤ y divise c − 1 deux fois plus souvent qu'au hasard (y ≡ ±1 mod p). C'est un effet local : il ne dépend que de c modulo de petits nombres.
- Test : K3-A refait comme dans V40 (triplets (1, c − 1, c), 3 ≤ c ≤ 10^6, groupe PP : c puissance parfaite, groupe NP : les autres ; O, E, R = O/E, p = P(Poisson(E) ≥ O) sur les strates où NP a au moins un triplet), avec des strates (⌊log2 c⌋, ⌊log2 K_c⌋, c mod Q).
- Verdict à Q = 24 : SURVIT si R ≥ 2 avec p < 0,005 ; TUÉE si R ≤ 1,25 ou p > 0,05 ; INDÉCISE sinon. Sensibilités sans décider : Q = 8, 120, 840.
- Descriptif sans décider, strates de V40 : K3-A et K3-B avec le groupe PP restreint aux carrés, puis aux puissances parfaites qui ne sont pas des carrés (les autres puissances parfaites sont alors retirées des deux groupes).

## 3. Paris de Claude (avant calcul)

- Q1 : piste 2 TUÉE (grappes et chaînes dans le nul de mêmes marges).
- Q2 : piste 3 à Q = 24 : R < 2 ; à Q = 840 : R ≤ 1,5.
- Q3 : chez les carrés, K3-A a R ≥ 2 et K3-B a R ≤ 1,25.

## 4. Sorties

- code/v41/ : v41_tueurs.py, v41_verdicts.py (écrit avant le lancement), v41_resultats.json, v41_sortie.txt, v41_verdicts.txt, SHA256SUMS_V41.txt ; fiche resultats/V41_tests_tueurs_2026-12-10.md ; JOURNAL section 37.
