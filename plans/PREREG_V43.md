# PREREG V43 : recompte de Sha avec PARI (hits contre témoins au même conducteur)

Rédigé par Claude le 10 décembre 2026, de 22:00 à 22:00 (Paris), avant tout calcul. Deux scellés ont été annulés avant tout calcul et avant la copie sur le Mac : 22:00:26 (sha256 d1b08175af222ad42cfb757f490754066116030e5321b38f86c8438169862c96), pour corriger une approximation (32 016 au lieu de 32 054 ; la borne utilisée, 32 100, ne change pas) ; 22:00:35 (sha256 0c60f70379be20b586cc5727e46395c38fe77d6e88d06ba4b6f7542edc5519fa), parce que l en-tête donnait une heure de fin écrite sans lire l horloge. Scellé par empreinte sha256 et copié sur le Mac avant le lancement.

## 0. Origine et accords

- 21:54:45 : texte de l'autre assistant collé par Julien (gelé : journal/julien_2154_test_2_sha_visibilite_2026-12-10.txt, sha256 086915ba…) : après retrait des « ombres de 2-isogénie » (Vélu), 12 hits sur 202 de rang 0 gardent |Sha| > 1 contre 3 témoins sur 352 (N ≤ 40 000), dont 10 contre 3 à |Sha| impair. Non recompté.
- 21:54:56 le coordinateur propose de recompter Sha avec PARI sur un plus grand catalogue ; 21:55:28 Julien : « Yes ». Le téléchargement de PARI (cypari2 2.2.9 et cysignals 1.13.1, pypi.org, 10,5 Mo) est soumis à l'accord explicite de Julien (carte de 21:58). Sans cet accord, rien n'est calculé.
- Avis : resultats/AVIS_test_2_sha_visibilite_2154_2026-12-10.md (ombres de 3-isogénie, pas de BSD, taille de l'échantillon).

## 1. Courbes

- Hits : catalogue V40 (code/v40/v40_catalogue_hits_c1e6.txt, sha256 000461715d48…92df, 1 269 hits, c ≤ 10^6 ; empreinte vérifiée par le script).
- Courbe d'un triplet (a, b, c) : parmi y² = x(x − a)(x + b) et y² = x(x − b)(x + a) (tordu par −1), celle de plus petit conducteur N (ellglobalred de PARI sur le modèle minimal) ; à égalité, la première. On garde les courbes semi-stables (N sans facteur carré) avec N ≤ 100 000.
- Rang 0 analytique : signe de l'équation fonctionnelle +1 (ellrootno) et L(E, 1) > 10⁻⁶ (lfun). Les autres sont écartées et comptées.
- Classe d'isogénie : ellisomat (toutes les courbes de la classe et les degrés).
- Témoins : triplets premiers entre eux a′ < b′, a′ + b′ = c′, de qualité q′ < 0,85 (c′^100 < rad(a′b′c′)^85, entiers exacts), dont la courbe (même règle de torsion) a exactement le conducteur N d'un hit, est de rang 0, et dont la classe d'isogénie ne contient aucun hit (comparaison des signatures a_p de V42, p impair ≤ 97, puis de la classe PARI). Énumération exhaustive des triplets avec c′ ≤ 32 100 (au-delà, q′ < 0,85 est impossible pour N ≤ 100 000 : rad ≤ 2N ≤ 200 000 et 200 000^0,85 ≈ 32 054).
- Un hit par classe d'isogénie (celui de plus grand q) ; pour chacun, 2 témoins tirés au hasard parmi les candidats de même N (random.Random(9000), dans l'ordre des hits triés par N puis c) ; moins s'il en manque. Les témoins sont aussi pris un par classe.

## 2. Quantités

- Sha analytique : S(E) = L(E, 1)·T²/(Ω·∏c_p), avec Ω la période réelle multipliée par le nombre de composantes réelles, c_p les nombres de Tamagawa et T l'ordre de la torsion (fonctions PARI à vérifier sur leur documentation avant d'écrire le code). Contrôles : S arrondi doit être un carré parfait à 10⁻³ près sur chaque courbe (sinon la courbe est signalée et écartée) ; calibration sur la courbe 11a1 (y² + y = x³ − x² − 10x − 20), qui doit donner S = 1, et sur 1 + 2400 = 2401 (N = 210, S = 4 selon le texte).
- S_min = minimum de S sur toute la classe d'isogénie ; S_min2 = minimum sur les courbes reliées par des isogénies de degré puissance de 2.
- Catégories : brut (S > 1) ; ombre (S > 1 et S_min = 1) ; vrai2 (S_min2 > 1, la définition du texte) ; vrai (S_min > 1) ; impair (S_min impair > 1).
- Décomposition : ln S = ln L(E, 1) − ln pas, avec pas = Ω·∏c_p/T², pour la courbe de la classe qui réalise S_min.

## 3. Tests et verdicts

- T0 (reproduction, sans décider) : sur N ≤ 40 000, toutes courbes de rang 0 (pas un par classe, comme le texte) : effectifs des catégories chez les hits et les témoins, tests de Fisher.
- T1 (verdict) : sur N ≤ 100 000, un hit par classe : catégorie « vrai », hits contre témoins, Fisher unilatéral (excès chez les hits). SURVIT si p < 0,01 et rapport des cotes ≥ 2 ; TUÉE si p > 0,1 ou rapport ≤ 1,5 ; INDÉCISE sinon. Mêmes calculs pour « vrai2 » et « impair », sans décider.
- T2 (verdict : l'excès est-il global ?) : moyennes de ln L(E, 1) et de ln pas, hits contre témoins (z de Welch). « Excès global, porté par L(E, 1) » SURVIT si z_L ≥ 3 ; TUÉE si |z_L| < 2 et z_pas ≤ −3 (pas plus petit chez les hits) ; INDÉCISE sinon.

## 4. Paris de Claude (avant calcul)

- S1 : T0 reproduit l'excès brut (rapport des cotes ≥ 2 sur N ≤ 40 000).
- S2 : T1 est INDÉCISE ou TUÉE (peu d'événements une fois les ombres de 3-isogénie retirées).
- S3 : T2 est TUÉE : L(E, 1) typique, pas plus petit chez les hits.

## 5. Sorties

- code/v43/ : v43_sha.py, v43_verdicts.py (écrit avant le lancement), v43_resultats.json, v43_sortie.txt, v43_verdicts.txt, SHA256SUMS_V43.txt ; fiche resultats/V43_recompte_sha_2026-12-10.md ; JOURNAL section 40.
