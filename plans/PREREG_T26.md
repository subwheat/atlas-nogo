# PREREG_T26 — le 12-gone comme demi-icosaèdre déplié : quand M et O sont le même point

Rédigé par Claude, 2026-12-10, avant tout calcul. ÉCART DÉCLARÉ : Mac injoignable, ni objections ni réplication de Grok.

## Origine
- Tour 25 : 512 états du 12-gone sont des patrons parfaits de la sphère de résolution 5 (icosaèdre), collés deux à deux, nord et sud (quiddité du sud = 5 − c).
- Question fondatrice M/O du fil d'origine (M = sommet 0, O = sommet 6, opposés) ; question centrale de C : « quand deux organisations différentes sont la même règle ».
- Source relue par résumé (arXiv:2312.12953) : le pavage replié à la résolution 5 est l'icosaèdre.
- Idée (SPÉCULATION) : l'icosaèdre a une symétrie centrale (multiplier par 2 modulo 5, tour 19 : « sommet opposé »). Si le sud d'un état est l'image du nord par cette symétrie, l'état est un demi-icosaèdre déplié : en collant chaque côté du 12-gone au côté opposé, les sommets i et i + 6 deviennent un seul point. En particulier M et O.

## Trois idées, la moins chère, le test tueur
- (a) Compter les états dont le sud est l'antipode du nord (retenue : une ligne de calcul sur les données du tour 25). (b) Recenser les frises modulo 6 de période 12 qui font le tour du trou (source lue : théorème 1.6 de arXiv:2312.12953, critère de « contractibilité forte » ; non lancée). (c) Kit sur les arêtes de Farey du tore (bloquée).
- Test tueur de (a) : s'il n'existe aucun état de ce type (K = 0), l'idée « M et O sont le même point » n'a pas de réalisation dans le 12-gone à la résolution 5.

## Attendus
S1 (dérivé à la main) : le sud est l'antipode du nord si et seulement si c(i + 6) = 5 − c(i) pour tout i. Ces états sont automatiquement des patrons parfaits de la résolution 5. Contrôle direct : pliage(v_(i+6)) = 2 · pliage(v_i) modulo 5 au signe près, pour les mêmes états exactement.
S2 (dérivé à la main) : le nombre K de ces états vaut 0,4 fois le nombre de cycles du graphe complet à 6 sommets (60 cycles passant par les 6 sommets) qui sont « à un seul côté » dans le demi-icosaèdre. Donc K est pair et K ≤ 24. Contrôle par une seconde méthode : cycles hamiltoniens de l'icosaèdre invariants par la symétrie centrale, nombre = 2,5 K.
S3 (pari 60 %) : 8 ≤ K ≤ 24.
S4 (dérivé à la main) : dans ces états, d(M) + d(O) = 7, donc M et O n'ont jamais le même degré (aucun dans la tranche m = 0).
Descriptif : formes, sort sous la règle du pupate, rayon de résolution R, P_6 ; même compte pour l'hexagone à la résolution 4 (attendu dérivé : 2 états, quiddité (1, 3, 1, 3, 1, 3) et sa rotation).

## Objections contre moi-même
- Le lien avec la « demi-sphère » de Julien (capture du 4 déc.) n'est pas établi : je n'ai pas ses mots là-dessus.
- « M et O sont le même point » est une lecture, pas un résultat : le calcul dit seulement combien d'états ont cette symétrie.
- La résolution 5 est une sphère, pas le tore cornu.
scellé à 06:58:30 (Paris)
