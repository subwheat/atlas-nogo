# PLAN CAT03 — catalogue abc : tous les hits avec 10^18 ≤ c < 2^63 et rad(ab) ≤ T, T = 100 puis paliers croissants (scellé avant calcul)
Claude (fil « Construire le catalogue abc de l'atlas », projet FAREY), 14 décembre 2026, 01:33 Paris. Demande de Julien (01:26 Paris) : chantier CAT-03 de la note de ChatGPT (IA) « Un catalogue indépendant pour l'Atlas abc » (§ 4). Protocole : ChatGPT. Programmes : écrits par moi.

## Déjà vu (déclaré)
- La note de ChatGPT en entier.
- Le supplément de Leyde (pages de B. de Smit, ABC@home) : NON OUVERT dans ce fil. Je ne sais pas ce que la page déclare au-delà de 10^18. Vu seulement : la préface de la thèse de Palenstijn, par résumé automatique (« ABC@home has enumerated all ABC triples with c < 10^18 »).
- Dimensionnement, sans aucun calcul de radical de c : nombre de couples (a, b) candidats = 61 050 (T = 100), 590 840 (T = 300), 4 239 207 (T = 1000), 24 463 969 (T = 3000).
- Contrôles logiciels faits avant scellement, hors domaine : sur la fenêtre 1000 ≤ c ≤ 20 000, T = 50, cat03, sa réplique PARI et le parcours direct donnent les mêmes 49 hits ; le radical de cat03 coïncide avec PARI sur 30 000 entiers difficiles tirés au hasard (carrés et cubes de grands premiers, semi-premiers), 0 désaccord.

## Question
Quels sont tous les hits abc avec 10^18 ≤ c < 2^63 et rad(ab) ≤ T ? Sont-ils tous dans le supplément de Leyde ?

## Définitions
Hit : 0 < a < b, pgcd(a, b) = 1, c = a + b, rad(abc) < c. Domaine D(T) : 10^18 ≤ c < 2^63, rad(ab) ≤ T. Paliers : T = 100, 300, 1000, 3000, 10 000. Règle d'arrêt : on ne lance pas un palier si le précédent a pris plus de deux heures de calcul ; tout palier lancé est mené au bout et publié.
Garantie annexe (note § 4, vérifiée : pour un hit, rad(ab) < c / rad(c)) : D(T) contient tous les hits de la tranche avec c / rad(c) ≤ T + 1.

## Méthode
Programme data/cat03_v01.c. Pour chaque m sans carré, 2 ≤ m ≤ T, et chaque partage de ses facteurs premiers en deux supports disjoints (A, B), éventuellement vides : tous les a de support exactement A, tous les b de support exactement B, a < b, 10^18 ≤ a + b < 2^63. Chaque couple du domaine est engendré une fois et une seule. Hit si m·rad(a + b) < a + b, en entiers exacts (128 bits). rad(c) par factorisation complète (premiers < 1000, Miller–Rabin sur les bases 2 à 37, rho de Pollard).
Sortie triée par (c, a) : a b c rad(abc) rad(ab).
Ordre des opérations, par palier : (1) exécuter cat03 ; (2) exécuter la réplique ; (3) comparer les deux sorties ; (4) consigner l'empreinte SHA-256 de la sortie ; (5) seulement après le gel de tous les paliers lancés, ouvrir le supplément de Leyde, relever mot pour mot ce que la page déclare sur sa complétude, et comparer.

## Témoins
1. Réplique indépendante data/cat03_pari_v01.py : autre programme (Python), autre énumération, radical par PARI (factor, primalité prouvée), sur tout le domaine de chaque palier. Les nombres de candidats et les fichiers de hits doivent coïncider.
2. Chaque hit est revérifié à part : a + b = c, pgcd 1, radicaux de a, b, c par PARI, rad < c.
3. Contrôle positif à la comparaison : si le supplément de Leyde contient des triplets de D(T), ils doivent tous être dans notre sortie. Un triplet de Leyde dans D(T) absent de notre liste suspend notre garantie.

## Critère
- Les deux programmes coïncident : le bloc D(T) est déclaré RECENSÉ ET RÉPLIQUÉ (deux programmes, une seule main).
- Un hit de notre liste absent du supplément de Leyde : avant de l'écrire, vérifier (a) le triplet par un calcul indépendant, (b) que la table consultée est la bonne et entière (tous les fichiers, bonne tranche), (c) ce que la page déclare. Si la page déclare la complétude sur cette tranche : résultat VIVANT, « supplément incomplet », à faire répliquer par un tiers. Si la page ne la déclare pas : les absences sont attendues et ne réfutent rien ; on publie seulement le décompte.
- Écart entre les deux programmes : INDÉTERMINÉ, bloc ouvert.

## Paris de Claude
1. Les deux programmes coïncident à tous les paliers lancés. (95 %)
2. Nombre de hits de D(100) entre 500 et 4000. (65 %)
3. La page de Leyde ne déclare pas la complétude au-delà de 10^18. (70 %)
4. Si elle la déclare : aucun hit de D(100) n'y manque. (90 %)
5. Meilleure qualité dans D(100) inférieure à 1,5. (80 %)

## Ce que le plan ne dit pas
- Rien sur les hits de la tranche avec rad(ab) > T : le bloc est une lamelle, pas la tranche entière.
- Une seule main a écrit les deux programmes ; une réplication par un tiers reste à faire.
- Les partenaires de Farey des hits trouvés ne sont pas étudiés ici (plans PF2, PF3).

## Empreintes des sources
- cat03_v01.c : 5e9075d24f606aa6756c2e9297d4084c1f119ad709fc7e10a6d707377e32d505
- cat03_pari_v01.py : a6841c46fe5bb9690d343a37dbac978a3ccb5582e7ccf196a9d4800251d7b249
- cat03_radtest_v01.c : 366449ea6d0d3d656982aad18e66bfd89e3e42757c7977bd40fa07481737da91
