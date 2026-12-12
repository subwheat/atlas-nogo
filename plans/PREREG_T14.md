# PREREG — Papier C, tour 14, partie B : probabilités dorées contre dénombrement, géométrie statistique de la projection

Rédigé par Claude le 10 déc. 2026 (nuit), AVANT tout calcul des tests T2, T5, T7 et avant le calcul des tests T1, T3, T4, T6 sur les cinq centres de la liste.

## 0. D'où vient ce tour
- Julien, 02:06 : « cliquet sur le tore cornu avec 2 variantes et labos exacts simulés pas des toys […] plusieurs projections de centre différents doivent etre testées ».
- Julien, 02:16 : collage d'un résultat de laboratoire (texte attribué à Gemini ; pas de mots propres de Julien).
- Julien, 02:17, mot pour mot : « À rejouer et compter les probabilités dorées vs dénombrement et en déduire une géométrie statistique de projection du pavage ».
- Lecture choisie par Claude (à valider par Julien) : (1) rejouer le protocole du texte de 02:16 avec un code indépendant (fait : partie A, t14_replay.py, t14_replay2.py) ; (2) « probabilité » = mesure des directions tirées uniformément depuis le trou (angle u uniforme) ; « dénombrement » = comptage, soit des chemins (suites d'arêtes) de même profondeur, soit des sommets du pavage rangés par leur norme vue du centre ; « doré » = chemin dont les crans alternent à chaque pas, comme la direction 1/φ ; (3) « géométrie statistique de la projection » = la loi qui donne, pour un centre de projection, la probabilité de chaque arête et de chaque chemin, et son lien avec l'horloge du cliquet.

## 1. Statut honnête de chaque test
- T1, T2a, T4 : IDENTITÉS de géométrie élémentaire (démonstrations de quelques lignes dans le journal). Un échec tuerait le code, pas une idée. Elles ne sont sûrement pas nouvelles ; ne jamais les dire nouvelles.
- T2b, T2e, T3, T6 : conséquences attendues de faits classiques (équirépartition, loi de Gauss–Kuzmin citée de mémoire) ; contrôles de chaîne.
- T2c, T2d, T5, T7 : PRÉDICTIONS de Claude dont l'issue n'est pas connue d'avance. Ce sont les seuls vrais paris.
- Rien ici ne touche à abc ni aux nombres premiers.

## 2. Ce qui a été vu avant de sceller
- Partie A (rejeu) : tableaux de la variante 1, de la direction d'or (5 centres, 4 projections), du contact à l'équateur, des 200 directions. En particulier la part des pas en ralentissement mise en commun sur la fenêtre k = 3..13 : conforme 9 à 10 %, ortho-Klein 9 à 10 %, ortho-Poincaré 22 à 23 %.
- Essai à blanc de t14_stats.py sur un centre HORS LISTE (1/5 + 0,7 i), tailles réduites, tests T1, T3, T4, T6 seulement : T1 écart 1e-16 ; T3 rapports 0,9993 à 1,0001 ; T4 formules exactes à 1e-15, rapports asymptotiques dans [0,99984 ; 1,00015], [1,00000 ; 1,00016], [0,99495 ; 1,00000] ; T6 fréquence du chiffre 1 : 0,4153, part des crans alternés 0,275 (n = 10) à 0,151 (n = 200).
- T2, T5, T7 : jamais exécutés, sur aucun centre.

## 3. Définitions
- Variante 2, hémisphère nord : disque de centre τ0 = x0 + i·y0 (le trou), horizon = équateur. Centres : C1 = i ; C2 = e^{iπ/3} ; C3 = 2i ; C4 = 1/3 + 0,25 i ; C5 = 1/φ + 0,25 i.
- Direction : angle u ; point d'arrivée sur l'horizon x(u) = x0 − y0·cot(u/2). « Uniforme » : u_j = 2π(j + 1/2)/M.
- Cran k d'une direction : k-ième arête de Farey traversée par le rayon géodésique (τ0 → x), à distance d_k > 0. E_k = exp(2 d_k), rationnel exact (formule de t14_lib.py).
- Projections (v = angle méridien, π au trou, 0 à l'équateur) : conforme r_P = exp(−tan(v/2)) ; ortho-Poincaré cos²(v/2) = r_P ; ortho-Klein cos²(v/2) = r_K ; r_P = tanh(d/2), r_K = tanh(d). Écart Δv_k = v_k − v_{k+1}.
- Forme du centre : Q(p, q) = ((p − q·x0)² + q²·y0²)/y0 ; pour C1 : Q = p² + q².
- Arc d'une arête e = (p/q, r/s) : directions qui la traversent. P(e) = sa mesure (u uniforme).
- Pivot : sommet commun à deux arêtes consécutives. Éventail : suite maximale de pivots égaux ; son chiffre a = nombre de pivots égaux (= nombre de triangles). Cran alterné : le pivot change.
- Chemin de profondeur m : suite e_1, …, e_m d'arêtes consécutives possibles depuis le centre. Chemin doré : tous ses pivots sont distincts (alternance pure). Éventail pur : tous ses pivots sont égaux.
- P_dorée(m) : probabilité qu'une direction uniforme suive un chemin doré jusqu'au cran m.

## 4. Tests, critères, issues
**T1 (contrôle).** P(e) = arcsin(1/√(Q(v1)·Q(v2)))/π. Contre l'arc mesuré directement, toutes arêtes de profondeur ≤ 12 : écart < 1e-12 ; somme des probabilités par profondeur = 1 à 1e-12 ; tirage de 200 000 directions, arêtes de profondeur ≤ 4 : |z| maximal < 4,5.

**T2 (chemins dorés), profondeurs m = 1..16, cinq centres.**
- T2a (identité) : centre i, chemin vers 1/φ : P(e_m) = arctan(1/F_{2m})/π, m = 1..30, écart relatif < 1e-12 ; et Q(v1)·Q(v2) = F_{2m}² + 1 exactement.
- T2b (attendu) : survie s_m = P_dorée(m+1)/P_dorée(m) → 1/φ² = 0,381966… : |s_10 − 1/φ²| < 1e-3 et |s_15 − 1/φ²| < 1e-5, chaque centre.
- T2c (PARI) : à chaque profondeur m = 2..16 et pour chaque centre, le chemin le MOINS probable est doré (comparaison exacte des produits Q(v1)·Q(v2)). Issue « TENUE » si vrai pour les 75 couples (centre, m) ; sinon « FAUSSE », avec la liste.
- T2d (PARI) : le chemin le PLUS probable est un éventail pur, mêmes couples. Même règle d'issue.
- T2e (descriptif) : tableau probabilité dorée / part des chemins dorés en dénombrement ; attendu : le rapport décroît comme (2/φ²)^m, soit un facteur 0,7639 par cran.

**T3 (dénombrement par la norme).** Sommets primitifs (p, q), au signe près, de norme Q ≤ R². Fréquence de ceux qui tombent strictement dans les arcs dorés de profondeur m, divisée par P_dorée(m). R² = 10^4, 10^5, 10^6, 10^7 ; m = 2..10. Critère : à R² = 10^7, rapport dans [0,99 ; 1,01] pour toute profondeur où la plus grande norme d'un sommet d'arête dorée est ≤ 100. Au-delà : descriptif (l'écart doit grandir avec m).

**T4 (contrôle : l'horloge est une probabilité).** Pour chaque cran, a et b = angles, vus du centre, entre la direction et les deux bouts de l'arête. Identités : 1 − r_K = 2·sin(a/2)·sin(b/2)/cos((a−b)/2) ; 1 − r_P = (√(sin a·sin b) − 2·sin(a/2)·sin(b/2))/cos((a+b)/2). Écart relatif < 1e-9 sur 2 000 directions × 16 crans × 5 centres. Conséquence (P = (a+b)/(2π), t = (a−b)/(a+b), s = √(1−t²)), pour P < 0,01 : v_conforme/(2π·P·s) et v_orthoKlein/(√2·π·P·s) dans [0,995 ; 1,005] ; v_orthoPoincaré²/(4π·P·s) dans [0,99 ; 1,001].

**T5 (PARI : où un grand éventail ralentit).** Dérivation : dans un éventail, l'angle b_j entre la direction et le bout mobile de la j-ième arête varie comme 1/(j+β) − 1/A (β = rapport des dénominateurs, A = ξ + β, ξ = quotient complet), l'angle a est fixe ; l'horloge vaut f = (a·b_j)^γ avec γ = 1/2 (conforme, ortho-Klein) ou 1/4 (ortho-Poincaré) ; f est convexe (les écarts raccourcissent) tant que (j+β)/A < (1+γ)/2, concave ensuite (les écarts rallongent). Prédiction : le premier ralentissement d'un grand éventail tombe en σ = (j+β)/A ≈ 3/4 (conforme, ortho-Klein) et 5/8 (ortho-Poincaré), à environ +1/(2A) près, et tout ralentit ensuite.
Mesure : centres C1 et C4 ; 2 000 directions uniformes ; 700 crans au plus ; éventails complets de chiffre 40 ≤ a ≤ 400, commencés après le 6e cran, pivot et premier bout finis, dénominateurs croissants (les autres sont écartés et comptés).
Critères : médiane de σ dans [0,745 ; 0,775] (conforme et ortho-Klein) et dans [0,620 ; 0,650] (ortho-Poincaré), pour C1 et pour C4 ; bascule nette dans au moins 99 % des éventails. Issues : « TENUE » si les six médianes sont dans leur intervalle ; « FAUSSE » si l'une en sort de plus de 0,02 ; sinon « À LA MARGE ». Descriptif : part des pas intérieurs en ralentissement (attendue un peu sous 1/4 et sous 3/8, correction d'ordre 1/a).

**T6 (par passage contre par arête ; descriptif avec attendu).** 4 000 directions par centre, 3 000 crans au plus, directions gardées si 9 éventails complets. Fréquence du chiffre 1 parmi les chiffres n° 3 à 8 : attendue dans [0,400 ; 0,430] (Gauss–Kuzmin, log2(4/3) = 0,4150, formule citée de mémoire). Part des crans alternés parmi les n premiers crans, n = 10, 20, 50, 100, 200 : attendue décroissante en n.

**T7 (PARI : entropie de la projection).** H(m) = −Σ P·ln P sur les chemins de profondeur m, m = 1..16. Pari : les accroissements H(m+1) − H(m) décroissent strictement pour m ≥ 3, pour chaque centre. Issue « TENUE » ou « FAUSSE ». Descriptif : H(m) contre ln(nombre de chemins).

## 5. Paris de Claude, écrits avant
T2c tenue (confiance 75 %) ; T2d tenue (85 %) ; T5 tenue (80 %) ; T7 tenue (70 %).

## 6. Ce que ces tests ne peuvent pas dire
- Aucun ne peut confirmer ni réfuter une lecture physique (cliquet, tension, résolution) : ils fixent seulement la géométrie de la projection.
- L'« indépendance du centre » du tableau A du texte de 02:16 est vraie par construction (même point d'arrivée 1/φ pour tous les centres) ; elle n'est pas testée ici.
- Le lien « amplitude (Poincaré) / probabilité (Klein) » est une SPÉCULATION de vocabulaire tant qu'aucun calcul d'interférence ne l'utilise.

## 7. Réplication
Grok : objections sur ce plan, puis réplication à l'aveugle de T2 (tableau, T2c, T2d), T5 (médianes), T6, T7 avec son propre code. Les résultats de Claude ne lui sont pas donnés avant.
