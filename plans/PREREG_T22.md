# PREREG_T22 — l'oracle Farey au sens propre dans le 12-gone : distance = dénombrement ; ce que le voisinage rend de ce que la lecture locale laisse échapper

Rédigé par Claude, 2026-12-10, avant tout calcul. ÉCART DÉCLARÉ : Mac injoignable, ni objections ni réplication de Grok.

## Origine
- Oracle Farey (fil d'origine f3, texte écrit par un assistant à partir des idées de Julien, DEFINITIONS §17) : « métrique relationnelle mesurable dans le cône de visibilité : arêtes, sommets, surfaces, voisinages, dénombrement par pas » ; « sous zoom dyadique, le voisinage prédit une partie de ce que la lecture locale laisse échapper ». Noté « jamais testé dans C » ; retour du 9 décembre : oracle sous-exploité.
- Tour 20 : le 12-gone du pupate est un polygone de Farey ; m(i, j) = dénominateur de j vu depuis i.

## Source relue en ligne (par résumé de l'outil)
- Baur, « Frieze patterns of integers », arXiv:2101.05676, théorème 2.5, qui cite Broline, Crowe, Isaacs, « The geometry of frieze patterns », Geometriae Dedicata 3 (1974) 171–176, théorème 1 : l'entrée a_ij de la frise est le nombre d'appariements entre les sommets {i+1, …, j−1} et des triangles. Le résumé ne dit pas en toutes lettres « triangles deux à deux distincts, chacun touchant son sommet » : c'est ma lecture, mise en contrôle.
STATUT : théorème de 1974. Nouveau : la mesure d'information sur le 12-gone de Julien.

## Définitions (de Claude)
- Lecture locale en i : c_i = nombre de triangles en i (degré − 1).
- Voisinage de rayon r : W_r = (c_(i−r), …, c_(i+r)). Par symétrie, i = 0.
- Mesure : les 16 796 états équiprobables (mon choix). Ce qui échappe : H(état | W_r) en bits. Information I_r = log2(16 796) − H(état | W_r).
- Cible Q_0 = ordre de Farey qu'il faut au sommet 0 pour tout voir (tour 20). Part récupérée = I(Q_0 ; W_r) / H(Q_0).
- « Zoom dyadique » lu comme rayon 1, 2, 4 (ma lecture).

## Attendus
H1 (contrôle de théorème, exhaustif : 16 796 états × 12 × 11 couples) : m(i, j) = nombre de façons de donner à chaque sommet strictement entre i et j (dans le sens croissant) un triangle qui le touche, tous différents. 0 exception.
H1b (contrôle) : m(i, j) est le déterminant de la matrice tridiagonale de diagonale (c_(i+1), …, c_(j−1)) et de bords 1 ; il ne dépend donc ni de c_i ni de c_j. 0 exception.
H2 (profil d'information, pari à 60 % sur les trois premiers intervalles) : I_0 entre 1,8 et 2,4 bits ; I_1 entre 4,5 et 6,5 ; I_2 entre 7,5 et 10 ; I_3 < 14,04 ; I_4 = I_5 = 14,04 (dérivé à la main : 9 valeurs consécutives fixent les 3 autres par l'identité des matrices).
H3 (cible Q_0, pari à 60 %) : la lecture locale c_0 seule récupère entre 20 % et 50 % de H(Q_0) ; le rayon 1 entre 40 % et 75 %.
H4 (descriptif) : même chose pour la cible « 0 est un meilleur centre » ; nombre de fenêtres distinctes par rayon.

## Ce qui tuerait la phrase de l'oracle dans ce labo
- I_1 − I_0 < 0,5 bit, ou part(rayon 1) − part(rayon 0) < 0,05 : le voisinage n'apprendrait presque rien de plus que la lecture locale.
- H1 faux : ma lecture du théorème (« dénombrement ») est fausse.

## Objections contre moi-même
- Plus de données donnent toujours plus d'information : la phrase est vraie par construction, seul son montant est un résultat.
- La mesure uniforme est mon choix ; la dynamique du labo d'origine en a une autre.
- Aucun lien attendu avec abc, le kit (K = 1, I₂) ni M3.
scellé à 06:04:00 (Paris)
