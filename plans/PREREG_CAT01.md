# PLAN CAT01 — catalogue abc : reconstruction indépendante des hits c ≤ 3·10^7 par paires de radicaux (scellé avant calcul)
Claude (fil « Construire le catalogue abc de l'atlas », projet FAREY), 14 décembre 2026, 01:33 Paris. Demande de Julien (01:26 Paris) : premier chantier CAT-01 de la note de ChatGPT (IA) « Un catalogue indépendant pour l'Atlas abc » (Atlas_ABC_catalogue_Farey.md, 14 décembre 2026). Protocole : ChatGPT. Programmes : écrits par moi.

## Déjà vu (déclaré)
- La note de ChatGPT en entier.
- L'en-tête de data/v51_hits_c3e7.txt (5 529 triplets) et ses quatre premières lignes ; le programme data/v51_hits.py (méthode : entiers triés par radical, test du complément). Le fichier n'a pas été parcouru.
- Palenstijn, thèse, th. 7.10 et alg. 7.11 : NON LUS (l'hôte est refusé par le réseau du conteneur et le lecteur de pages coupe le PDF au chapitre 4). Je m'appuie seulement sur la justification du § 2 de la note, que j'ai vérifiée : dans un hit, les trois radicaux r < s < t sont distincts et premiers entre eux, donc r s² < r s t < c ≤ H.
- Contrôles logiciels faits avant scellement, hors comparaison : à H = 20 000, cat01 et le parcours direct donnent le même fichier (204 hits).

## Question
Un programme indépendant de celui de V51, par une autre méthode, retrouve-t-il exactement les hits de data/v51_hits_c3e7.txt (empreinte 983b9cb6f21a7205984de93f0c7300f677357a01bdeb8946818cfffcbe9637a6) ?

## Définitions
Hit : 0 < a < b, pgcd(a, b) = 1, c = a + b, rad(abc) < c. Fenêtre : 3 ≤ c ≤ 3·10^7 (borne incluse).

## Méthode
Programme data/cat01_v01.c. Pour r < s sans carré, premiers entre eux, r s² < H : tout x ≤ H de radical r, tout y ≤ H de radical s ; z = x + y (si ≤ H) et z = |x − y| ; garder si rad(z) > s et r·s·rad(z) < c, c le plus grand des trois. Entiers exacts sur 64 bits. Sortie triée par (c, a), au format de V51 (a b c rad(abc)).
Ordre des opérations : (1) exécuter ; (2) trier, vérifier l'absence de doublon, prendre l'empreinte SHA-256 de la sortie et la consigner ; (3) seulement ensuite, comparer ligne à ligne au fichier de V51.

## Témoins
1. Parcours direct (data/cat01_temoin_v01.c) de tous les couples a < b premiers entre eux avec c ≤ 10^5 : doit coïncider avec la sortie de cat01 restreinte à c ≤ 10^5.
2. Chaque ligne de la sortie est revérifiée par un troisième chemin (Python, radicaux par PARI) : a + b = c, pgcd 1, radical exact, rad < c.

## Critère
- Fichiers identiques ligne à ligne, témoins passés : VRAI (CONNU), réplication indépendante de V51 acquise.
- Un seul écart : garantie de couverture suspendue, verdict INDÉTERMINÉ jusqu'à explication de l'écart (triplet par triplet).

## Paris de Claude
1. Identité ligne à ligne avec V51. (97 %)
2. Le témoin direct coïncide à 10^5. (99 %)

## Ce que le plan ne dit pas
- Rien sur le coût comparé des cribles (CAT-02), ni sur le mode Farey par signatures. La proposition « le partenaire de Farey inverse les bits 3, 4, 5 » a été relue (preuve correcte) et contrôlée sur les 1 368 093 triplets primitifs de c ≤ 3000 (data/cat_farey_bits_v01.py) ; elle n'est pas utilisée ici.
- Les deux programmes partagent la définition du hit et un crible de radicaux ; l'indépendance porte sur la génération des candidats.

## Empreintes des sources
- cat01_v01.c : 8b049766ff83403170aa8a2c0642344feb9a82221f98bc9e0aff5a5661844638
- cat01_temoin_v01.c : fb63d2bdccf4bfc0b2406fca69424e02484f7545528876793de465ade1de5163
- cat_farey_bits_v01.py : 330cce237bb62731d939f8eaafa0a8b4fd850032103e989cfe7aece051bff7fc
