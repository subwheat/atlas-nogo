# PREREG_T25 — replier le 12-gone du pupate sur le tore de résolution 6 : qui s'étale, qui s'enroule

Rédigé par Claude, 2026-12-10, avant tout calcul. ÉCART DÉCLARÉ : Mac injoignable, ni objections ni réplication de Grok.

## Origine
- Mots de Julien (02:01) : « le compteur est naturel c'est le trou », « le pavage de la surface reste Farey », « compteur d'enroulement ». (02:06) : « plusieurs projections de centre différents doivent etre testées ». (02:17) : « en déduire une géométrie statistique de projection du pavage ».
- Tour 19 : le pavage de Farey replié à la résolution 6 est un tore plat à 12 sommets (les sites primitifs du tore 6×6 du kit, deux fois). Tour 20 : un état du 12-gone = un polygone de Farey à 12 sommets. Tours 23 et 24 : la règle du pupate.
- Idée (SPÉCULATION) : un état du 12-gone se projette sur ce tore en réduisant ses 12 sommets modulo 6. 12 sommets d'un côté, 12 de l'autre. Les états qui « s'étalent » (12 images distinctes) sont des patrons du tore ; ceux qui « s'enroulent » repassent sur leurs propres sommets.

## Trois idées, la moins chère, le test tueur
- (a) Replier les 16 796 états sur le tore de résolution 6 et croiser avec la règle du pupate (retenue : quelques secondes). (b) Même pliage sur la sphère de résolution 5 (12 sommets aussi) et sur la résolution 7 (descriptif, dans le même code). (c) Kit sur les arêtes de Farey de ce tore (bloquée : code du kit absent).
- Test tueur : si le pliage n'a aucun rapport avec la règle (R4 et R5 ratés tous les deux) ou si les seuls patrons sont les 12 zigzags, le pont entre le 12-gone et le tore du kit est une curiosité sans contenu.

## Définitions (de Claude)
- Sommets du polygone : vecteurs entiers primitifs v_0..v_11 au signe près, v_0 = (1, 0), v_1 = (0, 1), troisième sommet du triangle posé sur le côté (0, 1) = (1, 1), puis de proche en proche (l'autre sommet d'une arête (a, b) est v_a + v_b ou v_a − v_b). m(i, j) = |det(v_i, v_j)| (entrée de frise du tour 20).
- Pliage à la résolution N : v ↦ v modulo N au signe près. P_N(état) = nombre d'images distinctes des 12 sommets. Patron parfait à la résolution 6 : P_6 = 12.
- Dépliage : chaque état se déplie triangle par triangle dans le réseau triangulaire (dev(c) = dev(a) + dev(b) − dev(x) de part et d'autre d'une arête (a, b)). L = sous-réseau des translations qui respectent le pliage.

## Attendus
R1 (dérivé à la main) : pour N = 6, deux sommets i, j ont la même image si et seulement si 6 divise m(i, j) (car les seules unités modulo 6 sont ±1). Contrôle sur les 16 796 × 66 paires : 0 exception. P_6 ne dépend pas du côté choisi comme base (12 bases par état) : 0 exception. L est d'indice 12 et P_6 = nombre de classes des sommets dépliés modulo L : 0 exception.
R2 (dérivé à la main) : éventail → P_6 = 7 (les 12 éventails). Zigzag → P_6 = 12 (les 12 zigzags), parce que les entrées du zigzag sont des nombres de Fibonacci d'indice ≤ 11 et que le premier multiple de 6 est F_12 = 144 (rang d'apparition du tour 15). Patron parfait ⟹ tous les degrés ≤ 6. À la résolution 5 : éventail → 6, zigzag → 10 (tour 19 : le lacet d'or y est de longueur 10).
R3 (pari 60 %) : le nombre de patrons parfaits (P_6 = 12) est entre 100 et 1 000.
R4 (pari 60 %) : la règle enroule. Parmi les 20 502 retournements permis sans focus, P_6 baisse au moins deux fois plus souvent qu'il ne monte.
R5 (pari 60 %) : parmi les patrons parfaits, la part d'états gelés dépasse la part générale (19,5 %).
Descriptif : loi de P_6 ; P_6 moyen selon le sort du tour 24 (sûrement, selon l'ordre, jamais) et pour les gelés ; P_6 le long du couloir du labo (les 25 états à deux éventails) ; coïncidences dans le plan (dépliage qui se recouvre) contre coïncidences seulement modulo L (tour du tore) ; lois de P_5 et P_7 ; nombre d'états parfaits à la fois pour 5 et pour 6.

## Objections contre moi-même
- « 12 sommets des deux côtés » peut être une coïncidence : le 12-gone vient de TEDEO (fractions de Farey d'ordre 8), pas de la résolution 6.
- Mes intuitions sur la règle du pupate ont été fausses deux fois (tours 23 et 24) : R4 et R5 sont des paris faibles.
- Le pliage dépend de la résolution choisie ; 6 est choisi à cause du tore 6×6 du kit et du tour 19.
- Aucune dynamique du kit n'est testée.
scellé à 06:38:12 (Paris)
