# PREREG V49 : r_new impair des hits, signal propre ou ombre de la période ? (plan scellé)
Rédigé par Claude, 11 déc. 2026, 19:15–19:19 (Paris). Scellé avant tout calcul de r_new, d_ch ou aire sur le recensement.
GO de calcul : Claude (cadre de Julien : « le GO de calcul t'appartient »). Ni Grok ni Gemini.

## Origine
- Texte collé par Julien à 18:50:35 (gel journal/julien_1850_rnew_impair_chambres_AL_2026-12-11.txt, corps sha256 83a478fa39d5dd3d…) :
  « seul r_new^odd sépare les hits des témoins au même N : rang centile intra-niveau 64,2 % (z = +2,61), 20 hits contre 123 témoins, 16 niveaux » ;
  chambres d'Atkin–Lehner « étanches » aux premiers impairs.
- Texte collé par Julien à 19:10:23 (gel journal/julien_1910_chambres_AL_intra_chambre_2026-12-11.txt, corps sha256 94bf2e19a30b497b…) :
  d_ch = dim S_new(ε_f) prédit ln r_new^odd ; « dès que d_ch ≥ 3, le hit est en tête de sa chambre, 6 sur 6 (p = 1/288) » ; résidu à d_ch fixé
  z = +2,56 ; il propose une réplication sur 1518, 1830, 1974, 1995, 2090, 2145. Ses 16 niveaux (lus dans son tableau) :
  210, 330, 570, 690, 714, 770, 834, 897, 930, 1045, 1110, 1218, 1230, 1430, 2414, 2534.
- Demandes du coordinateur (18:50 et 19:10) : tester à aire égale (comme degré × aire en V45, z = −0,7) ; vérifier que l'étanchéité est un fait
  standard ; le seuil d_ch ≥ 3 a été choisi après coup ; réplication sur des niveaux neufs, scellée avant calcul.
- Hypothèse à tuer ou confirmer : l'avantage des hits vient de leur période minuscule (aire petite, donc degré modulaire grand).

## Données
- Catalogue V40 des hits c ≤ 10^6 (code/v40/v40_catalogue_hits_c1e6.txt, sha256 00046171…).
- Table de Cremona allcurves.00000-09999 (dépôt GitHub JohnCremona/ecdata, branche master), téléchargée à 19:12 avec l'accord de Julien
  (carte, réponse 19:10:32) dans /tmp/v49_cremona/ : 2 146 401 octets, 64 687 lignes, sha256 259f3846329395b3….
- Recensement (code/v49/v49_niveaux.py, étape 0 : aucune grandeur mesurée) : tous les N sans facteur carré ≤ 2534 qui sont le conducteur de la
  courbe de Frey (fonction courbe(a, b) de V43–V48) d'au moins un hit du catalogue : 49 niveaux, 80 triplets, 448 formes nouvelles rationnelles.
  D16 = les 16 niveaux du texte ; R33 = les 33 autres (dont les 6 proposés).

## Mesures (code/v49/v49.gp, v49_calcul.py)
- Espace nouveau seul : mfinit([N,2],0), B = max(mfsturm + 10, 100) coefficients, mfsplit. L_new = vecteurs entiers de l'espace (matrixqz).
- r_new(f) = [L : Zf ⊕ sat(X)], L = sat(f, X), X = toutes les autres orbites nouvelles. y = ln r_new^odd (partie impaire).
- Chambre : signes w_q (mfatkineigenvalues) pour q | N ; d_ch = somme des degrés des orbites de mêmes signes que f ; r_ch = même indice dans la chambre.
- Hit = forme rationnelle dont les a_p (p ≤ 97, p ∤ N) sont ceux de la courbe de Frey d'un hit ; témoin = autre forme rationnelle.
- Classe de Cremona appariée par la même signature ; courbe Γ0(N)-optimale = paire [1,1] de ellweilcurve ; aire = E.area ; deg = ellmoddegree.

## Tests principaux (avec verdict)
- T1, réplication intra-chambre (le test tueur proposé) : sur R33 seulement, chambres avec d_ch ≥ 3 contenant au moins un hit et un témoin
  rationnels. Pour chaque hit : rang centile mid-rank de y parmi les formes rationnelles de sa chambre. Statistique : moyenne. Nul : place des hits
  tirée au hasard parmi les formes rationnelles de chaque chambre (200 000 tirages). Rapporté aussi : nombre de hits en tête (strict, ex æquo).
- T2, à aire égale : sur les 49 niveaux (niveaux avec au moins un hit et un témoin). Résidu de y après ln d_ch et ln aire (pente commune, effets
  fixes de niveau, ajustés sur les témoins seuls) ; rang centile intra-niveau des hits sur le résidu ; moyenne. Nul : étiquettes permutées dans
  chaque niveau, réajustement à chaque tirage (20 000 tirages).
- Verdicts (T1 et T2) : SURVIT si p ≤ 0,01 ; TUÉE si p > 0,05 ; INDÉCISE sinon. T1 avec moins de 4 chambres utilisables : INDÉCISE (trop peu).
  Le signal « propre aux hits » ne tient que si T1 et T2 SURVIVENT.

## Contrôles (attendus)
- C1 : r_new des hits de V46 = c(R ∪ H) de V46 (réseau complet) aux niveaux communs.
- C2a : d_ch et r_new^odd des 20 hits du tableau de 19:10 ; C2b : r_new^odd des témoins des 6 chambres de son tableau intra-chambre.
- C3 (étanchéité) : a_q = −w_q pour tout q | N et toute forme rationnelle ; partie impaire de r_ch = r_new^odd pour toute forme rationnelle.
- C4 : chaque forme rationnelle appariée à une seule classe de Cremona (autant de classes que de formes) ; chaque hit à une forme.
- C5 : r_new divise deg(optimale) (r_full = degré modulaire en niveau sans facteur carré, vérifié 61/61 en V46).

## Secondaires (sans verdict)
- T0 (statistique brute du texte, rang centile intra-niveau de y) : 49 niveaux, D16, R33.
- S1 : T1 et T2 sur D16, T2 sur R33. S2 : T1 sur les 6 niveaux proposés. S3 : produit ln(r_new^odd × aire) comme V45 (biaisé vers la mort si
  l'élasticité est < 1). S4 : T2 avec ln d_ch seul (son kill-test A). S5 : T2 avec ln aire seule. S6 : T1 sur les résidus de T2 (aire égale,
  pente fixée). S7 : Spearman de y avec d_ch et dim S_new sur D16 (texte : +0,81 et +0,50). S8 : T1 avec d_ch ≥ 2 sur R33.

## Paris de Claude (avant calcul)
- P1 : C3 et C5 tiennent partout.
- P2 : T1 se reproduit dans le sens du texte (p ≤ 0,05) : à chambre égale les hits sont devant, parce que leur degré est grand.
- P3 : T2 TUÉE (p > 0,05) : à aire égale l'avantage disparaît.
- P4 : S3 (produit) : hits en dessous des témoins.
- P5 : S4 (d_ch seul) : p ≤ 0,05, c'est l'aire qui efface l'avantage.

## Déjà vu avant le scellé (déclaré)
- Étape 0 (niveaux, nombres de formes rationnelles, dimensions). Test d'outillage au niveau 506 (hors recensement) : r_new, r_ch, signes, a_q
  de ses 6 formes ; aire de 11a1 = 1,8515 ; ellweilcurve de 11a1. Temps de mfpetersson (210 et 1155, interrompu). Lignes de la table de Cremona
  pour N = 2534 (coefficients seulement). Valeurs de V46 pour le hit de 2534 (c(R∪H) = 1 125) et celles des deux textes.
