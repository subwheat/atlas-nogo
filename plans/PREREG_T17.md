# PREREG — Papier C, tour 17 : l'oracle Farey compte (Euler, les cornes et abc pour les polynômes)

Rédigé par Claude le 10 déc. 2026, AVANT tout calcul ; heure de scellement : celle du fichier SHA256SUMS_prereg_T17.txt (lue à l'horloge au moment de la copie). Le Mac ne répond plus depuis 03:09 (dernier essai 04:42) : plan scellé dans les fichiers du projet seulement, pas d'objections de Grok. Écart déclaré ; objections contre moi-même en section 6.

## 0. D'où vient ce tour
- Oracle Farey (texte d'un assistant à partir des idées de Julien, fil d'origine f3 ; DEFINITIONS.md §17) : « métrique relationnelle mesurable dans le cône de visibilité : arêtes, sommets, surfaces, voisinages, dénombrement par pas ». Jamais testé dans C.
- Julien, 02:06 : « variante 2 : un pavage sur le demi tore cornu hémisphère nord, un second pavage sur le demi tore cornu hémisphère sud, l'équateur est la zone de contact de l'horizon infini (cercle extérieur du pavage) pour les deux ».
- Julien, 02:01 : « le compteur est naturel c'est le trou... le pavage de la surface reste Farey ».
- Tour 16, idée 3 renvoyée ici.
- Trois idées du tour (SPÉCULATIONS de Claude) :
  1. L'oracle Farey (compter sommets, arêtes, faces) démontre abc pour les polynômes : c'est la formule d'Euler du monde à deux hémisphères.
  2. Ce même compte prédit la qualité typique des triplets entiers qu'une formule fabrique : faces / (2 × sommets finis). La moins chère à tester, et la seule qui puisse échouer.
  3. Chaque premier de abc est une corne (tore pincé) de compteur n_p ; sa « courbure » est 6 − n_p ; les entiers peuvent avoir une courbure totale négative, les polynômes jamais.
- Piste « modèle standard » (le centre de projection comme module τ des modèles de saveur modulaires) : renvoyée au tour 18, à vérifier dans les sources.

## 1. Statut honnête
- E1 est un CONTRÔLE : c'est la formule de Riemann–Hurwitz, qui donne le théorème de Mason–Stothers. Source relue cette nuit : Wikipédia, « Mason–Stothers theorem » (polynômes premiers entre eux, a + b = c, dérivées non toutes nulles : le plus grand degré est au plus le nombre de racines distinctes de abc, moins 1 ; égalité pour a = t^n, c = (t + 1)^n ; preuve citée : wronskiens). La preuve par Riemann–Hurwitz est ma dérivation, classique, non relue dans une source cette nuit.
- E2 est un PARI, mais sur une heuristique classique (les identités polynomiales fabriquent des triplets de qualité proche de degré / degré du radical). Rien de nouveau.
- E3 est descriptif.
- Topologie citée : Wikipédia, « Pinched torus » : le tore pincé est homéomorphe à une sphère dont deux points sont identifiés. Cités DE MÉMOIRE, non vérifiés cette nuit : le tore cornu (rayon intérieur nul) est un tore dont un cercle est écrasé en un point, donc un tore pincé ; les points complexes d'une cubique nodale forment un tore pincé (fibre de Kodaira I_1) ; la fibre I_n est un collier de n sphères.

## 2. Définitions
- Monde à deux hémisphères : la sphère des valeurs λ, hémisphère nord Im λ > 0, hémisphère sud Im λ < 0, équateur = droite réelle fermée par ∞, avec trois points marqués 0, 1, ∞. C'est un pavage par 2 triangles, 3 arêtes, 3 sommets.
- Triplet polynomial : a + b = c, polynômes à coefficients entiers, premiers entre eux, non tous constants. Application λ = a/c, de degré d = le plus grand des trois degrés.
- Pavage tiré en arrière : F = 2d faces (d nord, d sud), E = 3d arêtes, V = nombre de points de la sphère au-dessus de 0, 1, ∞ = N_0(a) + N_0(b) + N_0(c) + δ, où N_0 compte les racines distinctes et δ = 1 si les trois degrés ne sont pas tous égaux (le point à l'infini est alors un sommet), 0 sinon.
- Compte de l'oracle : χ_F = V − E + F = V − d.
- Points de branchement cachés : R = nombre, avec multiplicité, des points critiques de λ hors de 0, 1, ∞. Calcul indépendant : degré de la partie du wronskien W = a′c − ac′ première avec abc, plus, si δ = 0, d − deg(a·dom(c) − c·dom(a)) − 1 pour le point à l'infini.
- Sommets finis : V_fini = N_0(abc). Qualité prédite d'une formule : q_préd = d / V_fini = F / (2·V_fini).
- Triplet entier, gagnant, qualité q = ln c / ln rad(abc) : comme au papier A.
- Courbure totale d'un triplet entier : D = Σ_p (3 − v_p(abc))·ln p = 3·ln rad(abc) − ln(abc). (Pour un polynôme, la même somme sur les sommets, sans les ln p, vaut 6 + 3R.)

## 3. Tests et prédictions
**E1 (contrôle). χ_F = 2 + R.** Échantillon : (i) 300 triplets au hasard (graine 17001) : a = k_a·Π(x − r_i)^(m_i), c = k_c·Π(x − s_j)^(n_j), 1 à 3 racines entières distinctes dans [−6 ; 6] de chaque côté, disjointes, multiplicités 1 à 3, constantes non nulles dans [−3 ; 3], b = c − a non nul ; (ii) familles : étoile (1, x^n − 1, x^n) ; puissances (x^n, (x + 1)^n − x^n, (x + 1)^n) ; Tchebychev (1, (x² − 1)·U_(k−1)², T_k²) ; carré décalé (1, (x^k + x)(x^k + x + 2), (x^k + x + 1)²) ; (x^n, x + 1, x^n + x + 1) ; (x^n, x² + 1, x^n + x² + 1) ; n, k de 2 à 8 ; et ((x³ + 3x)², 3x² + 8, (x² + 2)³).
- Prédiction : χ_F = 2 + R et R ≥ 0 pour tous. Issue : « TENUE » ou « FAUSSE » avec la liste.
- Attendu descriptif : R = 0 pour l'étoile, les puissances, Tchebychev et le dernier triplet ; R = k − 1 pour le carré décalé ; R = 1 et R = 2 pour les deux dernières familles (quand les polynômes sont sans facteur carré).

**E2 (PARI : l'oracle prédit la qualité typique).** Treize formules : étoile n = 2, 3, 4, 6 ; Tchebychev k = 2, 3, 4 ; carré décalé k = 2, 3 ; (x^n, x + 1, x^n + x + 1) pour n = 3, 4, 6 ; (x^n, x² + 1, x^n + x² + 1) pour n = 3, 4, 6. Pour chaque formule et chaque entier x de 1 000 000 à 1 000 999 : qualité q(x) du triplet entier (factorisation complète, PARI).
- Prédiction : pour chacune des treize formules, |médiane de q − d/V_fini| ≤ 0,04.
- Issue : « TENUE » si les treize sont dans la tolérance ; « FAUSSE » sinon, avec le détail.
- Probabilité que je donne : 85 %. Attendu : la médiane dépasse la prédiction de 0,01 à 0,03 (petits facteurs répétés).
- Descriptif : nombre de gagnants par formule (attendu : aucun ou presque) ; corrélation de rang entre médiane et prédiction.

**E3 (descriptif). La courbure totale des 169.** D pour chacun des 169 triplets du papier A ; nombre de D < 0 ; les cinq plus négatifs ; même calcul sur 20 000 triplets premiers entre eux tirés au hasard (graine 17003, 32 < c ≤ 16384, a uniforme dans [1 ; c/2]). Pas de critère.

**Figure.** Trois pavages de degré 6 tirés en arrière : étoile x^6, Tchebychev k = 3, et (x^6, x² + 1, x^6 + x² + 1). Nord et sud en deux couleurs, sommets marqués.

## 4. Paris
E1 : 97 % ; E2 : 85 %.

## 5. Lectures proposées si les tests tiennent (SPÉCULATIONS de vocabulaire, à valider par Julien)
- « Oracle Farey » : compter sommets, arêtes, faces du pavage. Pour un triplet polynomial, ce compte vaut 2 plus le nombre de points de branchement cachés ; abc pour les polynômes dit que ce nombre n'est jamais négatif.
- « Le pavage de la surface reste Farey » : c'est le cas d'égalité (aucun point caché).
- « Variante 2 » : nord et sud collés le long de l'équateur, c'est la sphère des valeurs de λ = a/c ; un triplet est un point de l'équateur.
- « Le compteur c'est le trou » : en chaque premier p de abc la courbe de Frey est un tore pincé de compteur n_p = v_p(Δ) (tour 13 : 672 sur 672) ; Szpiro borne la moyenne des compteurs par 6, et 6 triangles autour d'un sommet, c'est le plat.
- Lien avec les tours 14 et 16 : l'éventail (x^n) et la chaîne (Tchebychev, donc les lacets et les tours du tour 16) sont deux pavages purement Farey ; la formule seule donne une qualité juste sous 1 ; c'est le cliquet p-adique qui fait gagner.
- « Deux organisations, la même règle » : deux formules différentes qui ont le même pavage (mêmes comptes, même dessin).

## 6. Objections contre moi-même (Grok absent)
1. E1 ne peut échouer que par erreur de code.
2. E2 teste une heuristique connue avec une tolérance large ; un succès ne dit rien de la conjecture abc.
3. Lire « oracle Farey » comme la formule d'Euler est MA lecture ; le texte d'origine parle de dénombrement par pas de zoom dans un cône de visibilité.
4. « Tore cornu » = « tore pincé » = cubique nodale : identification topologique, citée de mémoire ; Julien pense peut-être au tore cornu avec sa métrique.
5. Pour les entiers il n'existe pas de formule de Riemann–Hurwitz : l'analogie dit pourquoi le cas polynomial est facile, pas pourquoi le cas entier serait vrai.
6. Aucun lien avec le kit du papier C (K = 1, I₂) ni avec M3 dans ce tour.

## 7. Ce que ces tests ne peuvent pas dire
Rien sur la conjecture abc pour les entiers, rien sur le modèle standard, rien sur le kit.
