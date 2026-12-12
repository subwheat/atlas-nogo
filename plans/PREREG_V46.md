# PREREG V46 : CONGRUENCE-02 (saturation collective)

Écrit par Claude le 11 déc. 2026 vers 01:50 (Paris), avant tout calcul de congruence aux niveaux du test (exceptions sous « Transparence »). Scellé par empreintes sha256 (SHA256_AVANT_LANCEMENT_V46.txt) et copie sur le Mac avant le lancement.

## Origine
- Julien, 11 déc. 01:06:23 (autre fil, relayé par le coordinateur) : « Lance la nuit avec grok et Gemini Oui. Je propose de baptiser ce test CONGRUENCE-02 — saturation collective. », suivi du texte d'un autre assistant. Gelé : journal/julien_0106_congruence02_2026-12-11.txt (sha256 ab16bc25…). Renvoyé tel quel dans ce fil à 01:37:28 : journal/julien_0137_congruence02_renvoi_2026-12-11.txt (sha256 30f263af…).
- Note du coordinateur (ses mots, pas ceux de Julien) : témoins de même N (courbes de Frey non-hits, comme V43), contrôle à aire égale, plan scellé avant calcul, Grok pour le calcul, Gemini pour l'exploration, bilan le matin.
- Objections de Grok (nouvel onglet, 01:43 à 01:46) : journal/grok_0145_objections_congruence02_2026-12-11.txt (sha256 cb51a1cd…). Objection principale : l'abaissement de niveau de Ribet (grands exposants des hits) peut rendre α_imp > 1 plus fréquent de façon mécanique. Intégrée par le test T4. Grok déconseille d'élargir les témoins de T1 au-delà des Frey non-hits de même N : suivi.

## Question
V45 : à N égal, l'excès de degré modulaire des hits vient entièrement de la période (deg × aire ne sépare pas). Au-delà du degré, la congruence de la forme f d'un hit avec le reste de S_2(Γ0(N)) est-elle plus souvent « collective », c'est-à-dire plus profonde que toutes ses congruences avec un seul bloc, que celle des témoins de même N ?

## Définitions (code/v46/congruence02.gp, PARI 2.19.1 par cypari2 2.2.9)
- S = S_2(Γ0(N), Z) : q-développements entiers, coefficients 0 à B, B = max(mfsturm([N,2]) + 1, 101). S est la saturation dans Z^(B+1) de la somme des blocs.
- Blocs : orbites de Galois des formes nouvelles de niveau N (mfsplit) ; pour chaque orbite g de niveau M | N, M < N, le bloc ancien engendré par les g^σ(q^d), d | N/M. S_X = matrixqz(bloc, −2) = S ∩ (X ⊗ Q).
- f : forme nouvelle rationnelle (bloc de niveau N et de degré 1), normalisée a_1 = 1.
- r(f) = [S : Zf ⊕ (S ∩ f^⊥)] = inverse du contenu de la ligne de f dans les coordonnées de S sur la base des blocs (nombre de congruence).
- c(f,X) = [sat(Zf ⊕ S_X) : Zf ⊕ S_X] pour chaque bloc X ≠ f ; r_ind = ppcm des c(f,X) ; α = r/r_ind (entier).
- α_imp = partie impaire de α (observable principale) ; α₂ = partie 2 (décrite à part).
- Premiers de Ribet d'une courbe E (modèle minimal de la courbe de Frey de V43) : premiers impairs p qui divisent v_ℓ(Δ_min(E)) pour au moins un ℓ | N. α_imp^¬R = α_imp privé de ses facteurs p^k pour ces p.
- Familles (niveaux R0, et niveaux de dimension ≤ 500, pour les formes appariées à une courbe) : c(f,L) = [sat(Zf ⊕ S_L) : Zf ⊕ S_L], S_L = S ∩ (L ⊗ Q), pour L = R∖{f}, H, O, R∖{f} ∪ H, R∖{f} ∪ O, H ∪ O, tout le reste. R : nouvelles rationnelles ; H : nouvelles de dimension ≥ 2 ; O : anciennes. K(A,B) = c(f, A ∪ B)/ppcm(c(f,A), c(f,B)) ; K(nouveau, ancien) = c(f, tout)/ppcm(c(f, R∖{f} ∪ H), c(f, O)). C'est la définition du texte gelé de 01:06 (r_E(L) de la forme du hit), pas l'indice propre de la famille (erreur de la suggestion envoyée à Grok, corrigée ici).

## Données (code/v46/v46_donnees.py → v46_niveaux.json)
- Hits et témoins de V43 (code/v43/v43_resultats.json, paires_T1) : un hit par classe d'isogénie (rang 0, semi-stables) ; témoins = courbes de Frey non-hits de même N, hors classe d'un hit, dédoublonnés par classe.
- Niveaux du test : au moins un hit et un témoin, dimension ≤ 1000 : 21 niveaux, 25 classes de hits, 36 classes de témoins. Dans l'ordre des dimensions : 330 (65), 390 (77), 510 (101), 570 (113), 690 (137), 930 (185), 1155 (185), 1122 (209), 1218 (233), 1995 (313), 1590 (317), 2145 (329), 2010 (401), 2490 (497), 2310 (561), 2730 (657), 4515 (697), 3570 (849), 4746 (905), 3990 (945), 4290 (993).
- R0 : 210 (4 classes de hits, dont celle de 1 + 2400 = 2401), 930 (1 hit, 1 témoin), 1230 (1 hit), 2534 (7 + 32761 = 32768).
- Unité : la forme f (classe d'isogénie). Appariement courbe → forme par les a_p (p ≤ 97 premier, p ∤ N) : exactement une forme, sinon la courbe est exclue et signalée.

## Échantillon (règle fixée avant tout résultat, indépendante des résultats)
- Trois processus PARI (code/v46/v46_calcul.py) calculent les niveaux du test et de R0 dans l'ordre des dimensions, avec reprise sur disque (un fichier JSON par niveau dans code/v46/res/).
- Échantillon des verdicts : le plus long préfixe de la liste des 21 niveaux (ordre des dimensions) dont tous les niveaux sont terminés à 07:30:00 (Paris, 11 déc.). Verdicts plus tôt si les 21 niveaux sont faits avant.
- Les 14 niveaux de dimension ≤ 500 (15 hits, 19 témoins) sont obligatoires : s'ils ne sont pas tous faits à 07:30, pas de verdict (INCOMPLET), description seulement.
- Pendant le calcul, seuls N, dimension, durée et nombres de formes et de courbes sont affichés ; aucun r, c(f,X) ni α n'est regardé avant les verdicts (code/v46/v46_verdicts.py, écrit avant le lancement).

## Contrôles bloquants
- C1 (hors test, avant le calcul) : v46_calibration.py 12 160 (12 niveaux de courbes de Frey, dimension 10 à 160, hors niveaux de V43 et de R0) : partie impaire de r(f) = partie impaire du minimum de ellmoddegree sur la classe, pour chaque courbe. Un seul échec : rien n'est rendu.
- C2 (échantillon) : la même égalité pour chaque courbe appariée (hits et témoins). Un seul échec : verdicts SUSPENDUS.
- C3 (internes au code) : somme des dimensions des blocs = dim S_2(Γ0(N)) ; r entier ; r_ind | r ; a_1 = ±1 ; c(f, tout le reste) = r(f).

## Tests
- T1 (verdict) : Y = [α_imp > 1]. Hits contre témoins, même N. Test exact stratifié : à chaque niveau, conditionnellement au nombre m de formes positives parmi hits et témoins, le nombre de hits positifs suit une loi hypergéométrique ; convolution sur les niveaux ; p = P(≥ observé) ; attendu = Σ m·n_h/(n_h + n_t). SURVIT si p < 0,01 et observé ≥ 2 × attendu ; TUÉE si p > 0,1, ou observé ≤ 1,5 × attendu, ou aucun hit positif ; INDÉCISE sinon.
- T2 (verdict, contrôle à aire égale, réalisé à r égal puisque deg × aire ne sépare pas à N égal) : classes de log10 de la partie impaire de r(f) : [0,1), [1,2), [2,3), [3,∞) ; une classe de moins de 5 formes de base est fusionnée avec la classe inférieure (la classe [0,1) avec la supérieure). Taux de base = part de α_imp > 1 parmi toutes les formes nouvelles rationnelles non-hits des niveaux de l'échantillon (témoins et autres formes). Attendu des hits = somme des taux de leurs classes ; p par la loi de Poisson-binomiale ; seuils de T1.
- T4 (verdict, tueur proposé par Grok) : comme T1 avec Y = [α_imp^¬R > 1]. Lecture fixée d'avance : T1 SURVIT et T4 TUÉE : l'excès vient des premiers de Ribet, donc des exposants des hits, pas d'une saturation collective au-delà ; T1 et T4 SURVIVENT : effet collectif au-delà de Ribet ; T1 TUÉE ou INDÉCISE : pas d'excès établi.
- T3 (descriptif) : pour chaque forme appariée avec α_imp > 1 et chaque premier p | α_imp : v_p(r), max_X v_p(c(f,X)), blocs X avec p | c(f,X) (niveau M, degré, copies, v_p), les ℓ avec p | v_ℓ(Δ_min), p-isogénie dans la classe.
- α₂ (descriptif) : parts de α₂ > 1, hits contre témoins.
- R0 (descriptif) : r, r_ind, α, degré modulaire de la classe, familles et K, dimensions R/H/O.

## Paris de Claude (avant calcul)
- S1 : à 2534, r(f) = 49 500 pour la forme de 7 + 32761 = 32768.
- S2 : T1 INDÉCISE ou TUÉE.
- S3 : T2 TUÉE.
- S4 : T4 TUÉE.

## Transparence
- Avant le scellement, Claude a lancé : un prototype à N = 330 (niveau du test : dimension, nombre de blocs et temps seulement, aucune congruence) ; la calibration hors test sur 8 niveaux (dimension 13 à 69 : partie impaire 8 sur 8, égalité complète 7 sur 8, facteur 2 à N = 161) ; le chrono à 2431 (hors test : 66 s pour mfsplit, 77 s en tout) ; un essai des familles à 105, 465, 494 (hors test, la famille « tout le reste » redonne r) ; une fumée des scripts de calcul et de verdict sur 345, 435, 455 (hors test ; sur ces trois niveaux, un témoin a α_imp = 5, avec deux blocs congrus mod 5, dont un ancien de niveau 345/3, et 5 | v_3(Δ_min)). Les dimensions de 210, 930, 1230, 2534 ont été vues (identiques au texte de Julien). Aucun r, c(f,X) ni α d'un niveau du test ou de R0 n'a été vu.
- Énoncés de la littérature non vérifiés en source au scellement (Agashe–Ribet–Stein : r = degré modulaire quand p² ∤ N ; théorème de Sturm ; abaissement de niveau de Ribet) : demandés à Gemini cette nuit. Les contrôles C1 et C2 remplacent l'énoncé d'Agashe–Ribet–Stein pour la partie impaire.
- Les ordres de grandeur de temps sont incertains au-delà de la dimension 500 : la règle du préfixe complet à 07:30 en tient compte.

## Fichiers (empreintes dans SHA256_AVANT_LANCEMENT_V46.txt)
- code/v46/ : PREREG_V46.md, congruence02.gp, v46_donnees.py, v46_niveaux.json, v46_calibration.py, v46_calcul.py, v46_verdicts.py.
- journal/ : julien_0106_congruence02_2026-12-11.txt, julien_0137_congruence02_renvoi_2026-12-11.txt, grok_0145_objections_congruence02_2026-12-11.txt.

## Amendement 1 (01:52:33, avant tout calcul du test)
- v46_calibration.py appelait encore niveau(N, 0), ancienne signature de la fonction (devenue niveau(N) quand les familles ont été séparées) : erreur PARI « too many parameters » au premier niveau, aucune valeur calculée. Corrigé en niveau(N). Rien d'autre ne change. Nouvelles empreintes ajoutées à SHA256_AVANT_LANCEMENT_V46.txt.

## Amendement 2 (02:19:09, pendant le calcul, sans aucun résultat regardé)
- Le travailleur A s'est arrêté au niveau 2310 (dimension 561) : pile PARI pleine à 5 Go dans matrixqz. Le travailleur C, qui avait repris ce niveau avec la même limite, a été arrêté par Claude à 02:19:09. Changement : le plafond de pile de v46_calcul.py se règle par la variable V46_SIZEMAX (5 Go par défaut) ; le niveau 2310 est relancé avec 9 Go, et il ne reste que deux processus (mémoire de la machine : 15 Go). Rien d'autre ne change : mêmes calculs, même règle d'échantillon, même heure limite.

## Amendement 3 (02:50:56, pendant le calcul, sans aucun résultat regardé)
- Le niveau 2310 (dimension 561) a de nouveau débordé la pile à 9 Go. Diagnostic (sans aucune congruence affichée) : les blocs sont petits (16 colonnes au plus, entrées de 8 bits au plus) ; c'est la saturation globale matrixqz(P, −2) (matrice 1154 × 561) qui déborde, alors que mathnf(P~) (forme de Hermite du réseau R des lignes de P) prend 13 s.
- Changement dans congruence02.gp : r(f) = ordre de e_f dans Z^d/R (H = mathnf(P~)), au lieu de 1/contenu(ligne de f dans matinverseimage(P, matrixqz(P, −2))). Même quantité par dualité : la projection de sat(P) sur la coordonnée de f est (1/m)Z, m = ordre de e_f modulo R. Familles : c(f, L) = ordre de e_f modulo le réseau des lignes des blocs {f} ∪ L rangés dans leur ordre naturel (f placé en tête a débordé 8 Go à 2431, hors test). c(f,X) pour un bloc X : inchangé.
- Validation hors test, avant relance : sur 12 niveaux (105, 138, 161, 174, 345, 377, 435, 455, 465, 494, 561, 2431), r, r_ind, tous les c(f,X) et les 7 familles de chaque forme rationnelle sont identiques entre l'ancien et le nouveau code ; la calibration C1 redonne exactement la même sortie (12 sur 12).
- Le travailleur B (niveau 2490, ancien code, 58 min) est arrêté ; les niveaux restants sont relancés avec le nouveau code, trois processus à 4 Go de pile chacun. Les 16 niveaux déjà faits (ancien code) sont gardés. Rien d'autre ne change.

## Note d'exécution (03:11:00, aucun résultat regardé)
- Le niveau 4290 (dimension 993, le dernier du test) a débordé la pile à 4 Go dans mathnf (travailleur F, arrêt à 03:08:27). Il est relancé seul avec un plafond de 12 Go (paramètre V46_SIZEMAX de l'amendement 2, code inchangé) ; le travailleur exploratoire X1 (familles des grands niveaux, hors verdicts) est arrêté pour libérer la mémoire et sera relancé après. 23 niveaux sur 24 sont faits. Rien d'autre ne change : l'échantillon reste le plus long préfixe des niveaux finis avant 07:30.
