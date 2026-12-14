---
id: CAT01
titre: Catalogue abc, bloc 1 : un second programme, par paires de radicaux, retrouve-t-il les 5 529 hits c ≤ 3·10⁷ de V51 ? (oui, fichier identique ligne à ligne)
section: abc
case: b
date: 2026-12-14
verdict: vrai (connu)
enonce: —
---

## Question
L'atlas peut-il produire lui-même un catalogue de hits abc dont la couverture est garantie ? Premier pas : refaire, par une autre méthode, le recensement des hits (a + b = c, pgcd 1, a < b, rad(abc) < c) jusqu'à c = 3·10⁷, et le comparer au fichier de V51 (data/v51_hits_c3e7.txt). Chantier CAT-01 de la note de ChatGPT (IA) « Un catalogue indépendant pour l'Atlas abc » (14 déc. 2026).

## Plan scellé
- Fichier : plans/PREREG_CAT01.md (14 déc. 2026, 01:33 Paris)
- Empreinte SHA-256 : 7e94c1930a633ec2d2a476e81417ca77c90a66f2c666f6675c23951dc4b1d808

Scellé avant l'exécution. La sortie a été triée et son empreinte prise avant toute comparaison avec V51.

## Témoin
Parcours direct de tous les couples a < b premiers entre eux jusqu'à c = 10⁵ (data/cat01_temoin_v01.c). Chaque ligne de la sortie est aussi revérifiée par PARI.

## Verdict
**vrai (connu) — le fichier est identique ligne à ligne à celui de V51.**

- Méthode (note de ChatGPT, § 2, qui cite Palenstijn) : dans un hit, les radicaux r < s < t des trois termes vérifient r s² < r s t < c ≤ H. Il suffit donc de parcourir les paires (r, s) sans carré, premières entre elles, avec r s² < H, puis les entiers x de radical r et y de radical s, et d'essayer x + y et |x − y|. La condition rad(z) > s donne à chaque hit un seul propriétaire.
- Décompte à H = 3·10⁷ : 41 500 paires de radicaux, 23 956 585 couples (x, y), **5 529 hits**, aucun doublon. Temps : une seconde.
- Empreinte de la sortie triée (a b c rad, sans ligne d'en-tête) : dc34279885e3c7254aa7dfa80b8df961572a169e12cc4f7493e1c0a67f7a5e01. Comparaison faite ensuite : identique au fichier de V51 privé de son en-tête.
- Témoin direct jusqu'à 10⁵ : 419 hits, identiques. Les 5 529 lignes revérifiées par PARI (somme, pgcd, radical exact).

- Témoin tiers, ajouté après coup (hors plan) : la base de von Känel et Matschke (tous les triplets de radical ≤ 10⁷, obtenus par une méthode sans rapport, la résolution d'équations aux S-unités) contient 4 584 hits avec c ≤ 3·10⁷. Ce sont exactement les 4 584 lignes de notre sortie dont le radical est ≤ 10⁷ : aucun manque, dans aucun sens.

Paris de Claude : 2 tenus sur 2.

Paris de Claude : 2 tenus sur 2.

**Ce que le test ne dit pas.** Les deux programmes sont de la même main (Claude) et partagent un crible de radicaux ; l'indépendance porte sur la génération des candidats. Le théorème 7.10 et l'algorithme 7.11 de Palenstijn n'ont pas été lus : seule la justification donnée dans la note a été vérifiée. Le coût comparé des cribles (CAT-02) n'est pas mesuré.

**En marge : la proposition des trois bits.** La note affirme que le partenaire de Farey F(a, b, c) = (b − a, 2a + b, a + 2b)/pgcd(b − a, 3) inverse les trois bits « 3 | abc, 4 | abc, 5 | abc ». Preuve relue par Claude : elle tient (modulo 3 par l'orientation, modulo 4 parce que les deux termes pairs diffèrent de 2 modulo 4, modulo 5 parce que les six formes a, b, c, d, u, v s'annulent sur six points distincts de la droite projective). Contrôle : 1 368 093 triplets primitifs, c ≤ 3000, aucune exception (data/cat_farey_bits_v01.py). Elle n'est pas utilisée ici.

## Énoncé bordé (archive d'Alpöge)
—

## Réplication
Programmes data/cat01_v01.c (sha256 8b049766…) et data/cat01_temoin_v01.c (sha256 fb63d2bd…). Compiler avec gcc -O2, lancer « cat01 30000000 sortie », trier par (c, a). Réplication par un tiers : à faire.
