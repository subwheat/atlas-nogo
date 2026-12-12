# PREREG_T23 — rejouer exactement la règle du pupate sur tout le 12-gone : cristal ou verre ? seuil de focus par état

Rédigé par Claude, 2026-12-10, avant tout calcul. ÉCART DÉCLARÉ : Mac injoignable, ni objections ni réplication de Grok.

## Origine (fil d'origine f3, lignes 9640 à 9941 ; réponse d'un assistant à la phrase de Julien sur le pupate)
- Julien : « il y a une phase pupate du monde quand O se concentre sur le nouveau centre si le focus atteint un certain seuil la reconfiguration a lieu de manière irréversible et pas besoin d'injecter de raideur, la règle est inhérente au pavage ».
- Règle du labo : retourner la diagonale (u, v) du quadrilatère (u, a, v, b) vers (a, b) dès que (d(a) + F(a)) + (d(b) + F(b)) > (d(u) + F(u)) + (d(v) + F(v)), où d = degré et F = focus f sur le seul sommet O.
- Ce que le fil affirme : depuis le cristal en M, 0 retournement pour f = 0..8 ; seuil f_c = 9 ; avalanche de 8 retournements jusqu'au cristal en O ; au retour f → 0, aucun retournement ; focus coupé aux étapes 1 à 3 : retour au cristal en M ; à l'étape 4 ((7,7)) : gelé ; aux étapes 5 à 7 : finit seul vers O. Le labo n'a exploré que le couloir entre les deux éventails.
- Limite dite au tour 20 : « la règle du labo d'origine n'a pas été rejouée ».

## Définitions (de Claude)
- Graphe G_f : un arc T → T' par retournement permis au focus f. Fait dérivé : chaque retournement permis augmente Φ_f = Σ d_i² + 2 f d_O (variation 2(d_a + d_b − d_u − d_v) + 4 + 2 f δ_O avec la condition d_a + d_b − d_u − d_v + f δ_O > 0), donc pas de cycle.
- État gelé : aucun retournement permis. Depuis T : « peut atteindre » une cible (au moins une suite d'ordres de retournement y mène) ; « finit sûrement » sur une cible (toutes les suites maximales y mènent).
- Seuil de capture de T : plus petit f (entier, 0 à 14) tel que T finit sûrement sur l'éventail en O.
- R = rayon de résolution du tour 20.

## Attendus
P1 (rejeu du labo, dérivé à la main pour les mouvements du couloir) : depuis l'éventail en M, aucun retournement permis pour f ≤ 8, un permis à f = 9 ; à f = 9, 70 trajectoires maximales, toutes de 8 retournements, toutes finissant sur l'éventail en O ; à f = 0, l'éventail en O est gelé ; focus coupé dans l'état à deux éventails (t, s) : t + s ≥ 7 finit sûrement en M, t + s = 6 gelé (5 états), t + s ≤ 5 finit sûrement en O.
P2 (pari 60 %) : le nombre d'états gelés à f = 0 est entre 500 et 4 000.
P3 (pari 60 %) : à f = 0, moins de la moitié des 16 796 états peuvent atteindre un éventail ; moins de 10 % finissent sûrement sur un éventail.
P4 (pari 60 %) : à f = 9, au moins 95 % des états finissent sûrement sur l'éventail en O.
P5 (dérivé à la main pour les éventails, pari 60 % pour le reste) : l'éventail en M a le seuil 9 ; les éventails centrés sur un voisin de O (sommets 5 et 7) ont le seuil 10 ; aucun état n'a un seuil supérieur à 10.
P6 (pari 60 %) : parmi les retournements permis à f = 0, R augmente dans moins de 10 % des cas.
Descriptif sans attendu : états gelés par R et par nombre de centres ex aequo ; courbe de capture f = 0..14 ; loi des seuils ; bassins sûrs des 12 éventails à f = 0.

## Ce qui tuerait
- P1 faux : les affirmations du fil d'origine ne se rejouent pas.
- P6 largement faux : la règle des degrés n'a rien à voir avec la résolution de Farey (ma lecture du tour 20 tombe pour la dynamique).

## Objections contre moi-même
- « Toutes les suites d'ordres » est mon choix d'exhaustivité ; le labo d'origine ne précise pas l'ordre.
- Les paris P2 à P6 sont des estimations grossières faites de tête : s'ils tombent, c'est une information, pas un drame.
- Aucun lien attendu avec abc, le kit (K = 1, I₂) ni M3.
scellé à 06:12:00 (Paris)
