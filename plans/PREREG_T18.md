# PREREG — Papier C, tour 18 : le mélange des leptons comme couture entre deux repères du pavage replié

Rédigé par Claude le 10 déc. 2026, AVANT tout calcul et AVANT de relire les mesures en ligne ; heure de scellement : celle du fichier SHA256SUMS_prereg_T18.txt. Mac injoignable depuis 03:09 (dernier essai 05:06) : scellé dans les fichiers du projet seulement, pas d'objections de Grok. Écart déclaré ; objections contre moi-même en section 6.

## 0. D'où vient ce tour
- Cap donné par Julien : « réconcilier l'arithmétique (Farey, abc), la génération de géométrie et le modèle standard ». Les tours 13 à 17 n'ont pas touché au modèle standard.
- Julien, 02:06 : « variante 2 : un pavage sur le demi tore cornu hémisphère nord, un second pavage sur le demi tore cornu hémisphère sud [...] plusieurs projections de centre différents doivent etre testées ».
- Tour 11 : le demi-tour autour du milieu d'une arête. Tour 13 : Farey replié par 3, 4, 5 = 4, 8, 20 triangles (tétraèdre, octaèdre, icosaèdre). Tour 14 : le centre de projection.
- Trois idées (SPÉCULATIONS de Claude) :
  1. Le centre de projection est un champ : le module τ des modèles de « saveur modulaire » ; les points de symétrie du pavage replié (sommet, milieu d'arête, centre de face) sont leurs symétries résiduelles. Programme de recherche EXISTANT (cité de mémoire, à relire en ligne avant le rapport).
  2. Le mélange des leptons est la couture entre deux repères de symétrie du pavage replié : un repère pour les leptons chargés, un autre pour les neutrinos (deux centres, comme la variante 2). La moins chère à tester ; la mesure peut la tuer.
  3. « Trois générations » = l'espace propre de dimension 3 du graphe de Farey replié. Non testée ici (descriptif M5 seulement).

## 1. Statut honnête
- Tout ce tour recalcule, depuis le pavage, des résultats que je crois CONNUS de la littérature de physique (motifs « tri-bimaximal », « bimaximal », « mélange d'or », « TM1 », « TM2 » ; groupes A4, S4, A5). Rien de nouveau attendu. Ma part : la traduction dans les mots de Julien et le recalcul.
- Les issues de M3 et M4 ne sont PAS à l'aveugle : je me souviens que l'angle θ13 mesuré est non nul et que le motif TM1 est compatible avec les mesures. Les valeurs mesurées seront relues en ligne APRÈS ce scellement.
- Les attendus de M2 et M4 ci-dessous sont dérivés à la main avant le calcul.

## 2. Définitions
- Graphe de Farey replié à la résolution N : sommets = couples (p, q) modulo N, premiers avec N dans leur ensemble, au signe près ; arête quand ps − qr ≡ ±1 modulo N. Groupe G_N = matrices 2×2 de déterminant 1 modulo N, au signe près.
- Triplet : espace propre de dimension 3 de la matrice d'adjacence (N = 3 : valeur propre −1 ; N = 4 : 0 ; N = 5 : √5, et son conjugué −√5). G_N y agit par rotations.
- Repère des leptons chargés : base propre d'un élément d'ordre n ≥ 3 (rotation autour d'un centre de face ou d'un sommet). Repère des neutrinos : (a) motif complet : les trois axes d'un groupe de Klein (trois demi-tours) ; (b) famille à un paramètre : un seul demi-tour, qui fixe UNE colonne.
- Matrice de couture : carrés des produits scalaires entre les deux repères. Pour (b), la colonne fixée vaut (c, (1 − c)/2, (1 − c)/2) avec c = cos² de l'angle entre l'axe de rotation et l'axe du demi-tour.
- Angles : sin²θ13 = |U_e3|² ; sin²θ12 = |U_e2|²/(1 − |U_e3|²) ; sin²θ23 = |U_μ3|²/(1 − |U_e3|²).

## 3. Tests et attendus
**M1 (contrôle).** N = 3, 4, 5 : 4, 6, 12 sommets de valence N ; 4, 8, 20 triangles ; groupe d'ordre 12, 24, 60 ; espace propre de dimension 3 ; action par matrices orthogonales de déterminant +1, fidèle.

**M2 (contrôle, attendus dérivés à la main).** Motifs complets (rotation d'ordre ≥ 3, groupe de Klein), à permutation près des lignes et des colonnes :
- N = 3 : un seul motif, toutes les entrées 1/3.
- N = 4 : quatre motifs : toutes 1/3 ; {2/3, 1/3, 0 | 1/6, 1/3, 1/2 | 1/6, 1/3, 1/2} ; {0, 1/2, 1/2 | 1/2, 1/4, 1/4 | 1/2, 1/4, 1/4} ; {1, 0, 0 | 0, 1/2, 1/2 | 0, 1/2, 1/2}.
- N = 5 : trois motifs : toutes 1/3 ; ligne (0, (5 − √5)/10, (5 + √5)/10) ; ligne (0, (3 − √5)/6, (3 + √5)/6).
- Donc : tout motif complet a une entrée nulle ou toutes ses entrées égales à 1/3.

**M3 (confrontation ; issue connue de mémoire).** Tous les motifs complets sont exclus par les plages à 3σ des |U_ij| de la dernière version de NuFIT en ligne (ordre normal). Probabilité : 95 %.

**M4 (le test tranchant).** Valeurs de c pour toutes les paires (rotation d'ordre ≥ 3, demi-tour). Attendu : N = 3 : {1/3} ; N = 4 : {0, 1/3, 1/2, 2/3, 1} ; N = 5 : {0, (3 − √5)/6, (5 − √5)/10, 1/3, (5 + √5)/10, (3 + √5)/6}.
- Pour chaque c et chaque colonne mesurée : compatible si les trois carrés tombent dans les plages à 3σ de NuFIT (dans un ordre des lignes).
- Pour chaque candidat compatible, règle sans paramètre : colonne 1 : sin²θ12 = 1 − c/cos²θ13 ; colonne 2 : sin²θ12 = c/cos²θ13. Écart = (prédit − mesuré)/σ, avec les valeurs NuFIT (ordre normal, première table) de sin²θ12, de son erreur à 1σ du côté concerné, et de sin²θ13.
- PARI (65 %, pas à l'aveugle) : exactement UN candidat à moins de 2σ : c = 2/3, résolution 4, centre de face + milieu d'arête, en colonne 1.
- Issue : « TENU » si exactement ce candidat ; « FAUX » sinon, avec la liste.
- Descriptif : même écart contre la mesure de JUNO si je la trouve en ligne ; pour le survivant, lien entre θ23 et la phase δ le long de la famille.

**M5 (descriptif).** Multiplicités des valeurs propres du graphe replié pour N = 2 à 12 : où existe un espace propre de dimension 3.

## 4. Paris
M1 : 97 % ; M2 : 90 % ; M3 : 95 % ; M4 : 65 %.

## 5. Lectures proposées (SPÉCULATIONS de vocabulaire, à valider par Julien)
- « Deux organisations, la même règle » : la base des masses et la base des interactions sont deux repères du même triplet ; la matrice de mélange est leur couture.
- « Variante 2, plusieurs centres » : un centre posé au centre d'une face (symétrie d'ordre 3) pour les leptons chargés, un autre posé au milieu d'une arête (le demi-tour du tour 11) pour les neutrinos.
- « Le compteur c'est le trou » : autour d'un sommet du pavage replié on compte modulo N ; dans la littérature ce compteur donne des hiérarchies de masses en puissances (à relire).
- Le nombre d'or : il entre par l'icosaèdre, à la résolution 5.

## 6. Objections contre moi-même (Grok absent)
1. Résultats connus : un succès ne valide que ma traduction.
2. Choisir, après coup, quelle colonne et quel ordre des lignes : c'est un essai multiple (jusqu'à une douzaine de valeurs de c × 3 colonnes). Un candidat à moins de 2σ parmi une trentaine n'a rien d'étonnant en soi ; ce qui compte est la règle sans paramètre et sa mort possible par une mesure plus fine.
3. Pourquoi un triplet, pourquoi ces deux repères, pourquoi la résolution 4 : rien dans la théorie relationnelle ne le dit ; c'est emprunté aux modèles de saveur.
4. Les modèles de saveur ne touchent qu'aux masses et aux mélanges, pas au reste du modèle standard.
5. Aucun lien avec le kit du papier C (K = 1, I₂) ni avec M3.

## 7. Ce que ces tests ne peuvent pas dire
Rien sur l'origine des trois générations, rien sur les quarks, rien sur abc.
