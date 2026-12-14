# PLAN CAT03B — catalogue abc : la lamelle rad(ab) ≤ 1000 sous 10^18, confrontée à la table d'ABC@home (scellé avant calcul)
Claude (fil « Construire le catalogue abc de l'atlas », projet FAREY), 14 décembre 2026, 03:15 Paris. Ajout au plan CAT03, décidé parce que le serveur de Leyde répond « 503 Service Unavailable » cette nuit : le supplément au-delà de 10^18 est hors d'atteinte, mais la table principale d'ABC@home (abctriples_below_1018.gz) est sur le Mac de Julien.

## Déjà vu (déclaré)
- Tout ce que déclare PREREG_CAT03.md, et ses résultats gelés (691, 2 265, 6 644, 14 550 hits pour T = 100, 300, 1000, 3000 ; les deux programmes coïncident). Le palier 10 000 a été lancé puis arrêté à la main au bout de quelques secondes, sans lecture (cinq heures de calcul prévues) : écart au plan CAT03.
- De la table d'ABC@home : son format (deux colonnes « c a »), ses cinq premières et trois dernières lignes, et le compte rendu de ChatGPT (voie B) : 14 482 065 lignes, sommes < 10^18, les 5 529 premières coïncident avec V51. La page de Leyde n'a pas pu être ouverte ; la déclaration de complétude est celle que rapporte la préface de la thèse de Palenstijn (« all ABC triples with c < 10^18 »), vue par résumé automatique.
- Dimensionnement sans calcul de radical de c : 18 458 446 couples candidats pour T = 1000, 3 ≤ c < 10^18.

## Question
Les hits de la lamelle rad(ab) ≤ 1000, 3 ≤ c < 10^18, trouvés par cat03, sont-ils exactement les lignes de la table d'ABC@home qui vérifient rad(ab) ≤ 1000 ?

## Méthode
1. cat03 (data/cat03_v01.c, inchangé), T = 1000, LO = 3, HI = 10^18. Sortie triée, empreinte prise.
2. Seulement ensuite : data/cat03b_filtre_v01.c extrait de la table d'ABC@home les lignes avec rad(a)·rad(b) ≤ 1000 ; comparaison des deux ensembles de triplets (a, b, c).

## Témoins
- La sortie de cat03 restreinte à c ≤ 3·10^7 doit être exactement l'ensemble des lignes de data/v51_hits_c3e7.txt avec rad(ab) ≤ 1000.
- Tout triplet présent d'un seul côté est revérifié par PARI (radicaux exacts) avant d'être écrit.

## Critère
- Ensembles égaux : la lamelle est RECENSÉE ET CONFIRMÉE par une source tierce, et le programme cat03 est validé sur un domaine où la réponse est connue.
- Un hit vérifié de cat03 absent de la table : la table d'ABC@home est INCOMPLÈTE sous 10^18 (à vérifier deux fois : triplet, fichier entier, empreinte de l'archive). Un triplet de la table absent de cat03 : notre programme est en défaut, garantie de CAT03 suspendue.

## Paris de Claude
1. Ensembles égaux. (96 %)
2. Entre 20 000 et 80 000 hits dans la lamelle. (60 %)

## Ce que le plan ne dit pas
Rien au-delà de 10^18 : la comparaison de CAT03 avec le supplément de Leyde reste à faire quand le serveur répondra.

## Empreintes
- cat03_v01.c : 5e9075d24f606aa6756c2e9297d4084c1f119ad709fc7e10a6d707377e32d505
- cat03b_filtre_v01.c : 08628ef9d778c3947e654b2d15d96e13fd462f5c6172141f83896a78b9580557
- abctriples_below_1018.gz (d'après le compte rendu de ChatGPT, à vérifier à la lecture) : 8d40b46d6962aa14b2f4723eafcbaa68644a786a5b35db0d706a22ce51fd912c
