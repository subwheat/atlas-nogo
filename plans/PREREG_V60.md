# PREREG V60 : le stock refoulé passe-t-il dans Sha ? (version complète, niveaux neufs)

Écrit par Claude le 12 déc. 2026, avant tout calcul de S, L, T, Ω ou ρ sur les niveaux neufs. Heures de Paris. Scellé par
sha256 (SHA256_PREREG_V60.txt), copié et vérifié sur le Mac avant le calcul, puis publié dans l'atlas (section « en cours »,
accord de Julien à 08:15). GO de calcul de Julien à 07:54 (« ok pour lancer la prochaine piste mais pas en version peu
coûteuse »). Réplication aveugle : Grok (onglet de Claude), après le scellé.

## 0. Origine, et ce qui a été vu avant le scellé
- V58 (fait vérifié) : courbe de Frey semi-stable, n_p = 2·v_p(abc) (n_2 = 2·v_2(abc) − 8) ; c_p = n_p si la réduction est
  déployée (a_p = +1), c_p = 2 sinon. Note du coordinateur (07:54) : aux places déployées, c_p = v_p(Δ) par définition, donc une
  partie de V58 est imposée ; le vrai test porte sur les places non déployées et sur Sha.
- V59 (N ≤ 10^5, 311 hits de rang 0) : ln S = 1,49 + 0,287·ρ − 0,290·ln aire − 0,449·Π, p = 5·10^-5. Partage du refoulé :
  Sha 0,29, L 0,47, torsion 0,20 (somme 0,96 avec ln aire). Témoins : 0,10 (le « facteur 3 »).
- Textes gelés (journal/papierC_V60_objections_grok_et_questions_julien_2026-12-12.txt) : objections de Grok (onglet de
  Claude, A à D) ; objections du Grok de Julien (collées par Julien à 08:00:46 : le nerf du test est que le facteur 3 et la part
  de Sha survivent à Ω égal et N égal sur niveaux neufs ; Goldfeld–Szpiro à ne pas sur-interpréter : mesure d'allocation, pas
  borne sur Sha) ; questions de Julien de 08:06:07 (Q1 et Q4 verrouillées ici, Q2, Q3, Q5 gardées pour la suite).
- Vu avant le scellé (déclaré) :
  (i) toutes les sorties de V58 et V59 ;
  (ii) validation du code de calcul sur les niveaux anciens N ≤ 10^5 (v60_valide_ancien_sortie.txt) : identique à V58
      (511 hits, 1 258 témoins, invariants entiers identiques, ln aire et L identiques) ; ℓ de PARI = ln(ω1 × composantes
      réelles) à 2·10^-15 ; tous les S de rang 0 carrés (écart max 2·10^-37) ; 547 hits à N ≤ 10^5 dans la liste à 3·10^7 ;
  (iii) calibrage de l'appariement sur les niveaux anciens seulement (v60_calibrage_anciens_niveaux_sortie.txt) : à N égal,
      ln Ω des hits (médiane −2,57) et des témoins (−0,82) se recouvrent peu (19 hits sur 335 à ±0,25 ; 38 à ±0,5) ; avec
      ln N à ±ln 2 et ln Ω à ±0,25, 184 hits sur 335 trouvent un témoin (médiane 7 candidats) ; classes de 4, 6 ou 8
      courbes, degrés 2 (314 classes) ou 2 et 3 (21) ; écart-type de ρ dans la classe : médiane 0,74 ;
  (iv) rejeu de V59 par v60_stats.py (C2 : γ = 0,2872176484, p = 4,99975·10^-5, identique) et un essai de fumée de
      v60_stats.py sur les niveaux anciens qui n'affiche que « section OK » (aucun nombre lu ; v60_fumee_sortie.txt) ;
  (v) une estimation de taille sur les niveaux neufs (v60_taille_avant_scelle_sortie.txt) : 3 614 hits semi-stables à
      N > 10^5 (3 071 niveaux), 61 291 triplets témoins candidats (2 799 niveaux en ont au moins un). Aucune courbe de témoin
      calculée ; aucun S, L, T, Ω, ρ, rang ni signe des niveaux neufs calculé ou lu.

## 1. Données et méthode exacte
- Hits : code/v60/v60_hits_c3e7.txt (copie de code/v51/v51_hits_c3e7.txt, sha256 983b9cb6…37a6), 5 529 triplets a < b,
  pgcd 1, rad(abc) < c, c ≤ 3·10^7 (recensement exact de V51). C0 (fait) : chaque triplet vérifié, et la partie c ≤ 10^6 est
  identique au catalogue V40 (1 269). L'exhaustivité au-delà de 10^6 repose sur l'outil V51 (non refaite indépendamment).
- Courbe de Frey (règle de V43) : y² = x(x − a)(x + b) ou son tordu par −1, celle de plus petit conducteur, modèle minimal.
- Critère de sélection : courbe semi-stable (N sans facteur carré) et N > 100 000. Ces niveaux n'ont jamais servi pour Sha
  (V43, V58, V59 : N ≤ 100 000).
- Rang 0 : signe w = +1 et L(E, 1) > 10^-10 (PARI lfun, 60 chiffres).
- Méthode de Sha : S = L(E, 1)/ellbsd(E), où ellbsd(E) = Ω·∏c_p/T² sur le modèle minimal (Ω = période réelle × nombre de
  composantes réelles, contrôlé en C4). S arrondi à l'entier s ; gardé (« S carré ») si |S − s| < 10^-6, s ≥ 1, s carré.
  C'est l'ordre de Sha prédit par BSD (Sha analytique), pas un Sha prouvé.
- Témoins (règle de V58) : pour chaque N de hit, les triplets a′ + b′ = c′ N_t-friables (N_t = N si N pair, 2N sinon),
  pgcd 1, rad(a′b′c′) = N_t, c′ < N_t (donc non-hits), dont la courbe de Frey a le conducteur N ; classes des hits exclues.
- Classe d'isogénie (ellisomat, tous les membres en modèle minimal) : pour chaque membre, n_p, c_p, T, Ω, aire, et
  S_m = L(E, 1)/ellbsd(E_m) (L(E, 1) et les a_p sont ceux de la classe).
- Code (empreintes au scellé) : v60_calc.py e317763a…53f8b ; v60_stats.py d158dbe5…e3fa5. Données anciennes :
  v60_ancien.json efa00e7b…25ae. Lancement : v60_calc.py neuf v60_neuf.json, puis v60_stats.py plan.

## 2. Variables
- Par courbe : n_p (type I_n), c_p, a_p ; ρ = somme sur les places non déployées de ln(n_p/c_p) (= ln(n_p/2) pour une courbe
  de Frey ; un membre de la classe peut avoir n_p impair et c_p = 1) ; Π = somme sur p | N de ln n_p ; Σ ln c_p = Π − ρ ;
  ℓ = ln Ω ; ln aire (E.area, comme V58) ; ln S ; ln L = ln L(E, 1) ; 2 ln T.
- Identité de BSD (rang 0) : ln S − ln L − 2 ln T = −ℓ − Π + ρ.
- Covariables : ln N ; ω(N) ; ln P+(N) (plus grand premier de N) ; Λ_ns = somme des ln p sur les places non déployées.
- Classe : moyennes sur tous ses membres, à poids égaux (ρ̄, ℓ̄, Π̄, moyenne de ln S, moyenne de 2 ln T) ; écarts de la
  courbe de Frey à ces moyennes (ρ_dev = ρ − ρ̄, ℓ_dev, Π_dev).
- Place dominante : celle du plus grand n_p (à égalité, le plus petit p) ; D = 1 si elle est non déployée.
- Échantillons : H1 = hits des niveaux neufs, rang 0, S carré ; W1 = témoins des niveaux neufs, rang 0, S carré.

## 3. Freedman–Lane (partout)
Résidus du modèle réduit (sans le terme testé) permutés (dans les strates ou ensembles quand il y a des effets fixes, absorbés
par centrage), ajoutés aux valeurs ajustées, modèle complet réajusté ; 20 000 tirages, numpy default_rng(20261212) ;
p unilatéral = (1 + #{stat* ≥ stat})/(1 + 20 000) ; bilatéral avec |stat|.

## 4. PRINCIPAL P1 : Sha prend-il une part du refoulé ? (principal de Grok, ses critères recopiés tels quels)
Modèle (celui de V59) sur H1 : ln S = α + γ·ρ + δ·ln aire + κ·Π. Statistique γ, FL unilatéral.
Critères de mort de Grok, tels quels :
1. « PRINCIPAL : SURVIT seulement si γ > 0 et Freedman–Lane p ≤ 0,01 ; TUÉE si p > 0,05 ; INDÉCISE sinon. »
2. « Si le filtre « S carré à 10^−6 » rejette plus de 5 % des courbes de rang 0, le principal est rendu « sous réserve » et
   le modèle sans filtre est rapporté. »
3. « Si le secondaire (a) (modèle avec ln Ω) donne un γ de signe opposé ou un p > 0,05, le principal est TUÉE. »
4. « Si la différence hits − témoins pour γ a p > 0,05 (secondaire f), le principal est INDÉCISE. »
5. « Si moins de 200 hits de rang 0 passent le filtre, NON CONCLUANT. »
Lectures fixées par Claude :
- (a) : même modèle avec ℓ à la place de ln aire, même FL.
- (f), « même N » : strates N ayant au moins un hit de H1 et un témoin de W1 ; effets fixes de N, modèle entièrement croisé
  avec l'indicateur de hit H : ln S = μ_N + γ_W·ρ + δ·ln aire + κ·Π + H·(η + Δγ·ρ + Δδ·ln aire + Δκ·Π) ; statistique Δγ ;
  FL dans les strates, p unilatéral (Δγ > 0). Moins de 50 strates mixtes : (f) NON CONCLUANT, la règle 4 ne peut pas être
  passée (P1 au mieux INDÉCISE). Version avec ℓ rapportée, sans effet sur le verdict.
- « Courbes de rang 0 » de la règle 2 : hits et témoins des niveaux neufs. Modèle sans filtre : ln S réel (non arrondi) de
  tous les hits de rang 0.
- Ordre : NON CONCLUANT (règle 5), puis TUÉE (règles 1 ou 3), puis INDÉCISE (règles 1 ou 4), sinon SURVIT ; « sous réserve »
  ajouté si la règle 2 joue.
Portée : SURVIT veut seulement dire : chez les hits c ≤ 3·10^7 dont la courbe de Frey est semi-stable, de niveau
10^5 < N ≤ 3·10^7 et de rang analytique 0, à aire (et à Ω) et potentiel égaux, plus de stock refoulé va avec plus de Sha
analytique, et plus que chez les témoins de même N. C'est une mesure d'allocation dans l'identité de BSD, pas une borne sur
Sha ; rien sur une cause, rien en rang ≥ 1, rien au-delà de ces tailles. Goldfeld–Szpiro (1995) ne sera cité qu'après lecture
du texte.

## 5. PRINCIPAL P2 : le facteur survit-il à Ω égal et à N comparable ? (le « nerf » selon le Grok de Julien)
Règle d'appariement à aire égale : pour chaque hit h de H1, les témoins w de W1 (tous niveaux neufs) avec |ℓ_w − ℓ_h| ≤ 0,25
et |ln N_w − ln N_h| ≤ ln 2 ; au plus 5 témoins, les plus proches selon d² = (Δℓ/0,25)² + (Δ ln N/ln 2)² (à égalité : N, a,
b croissants) ; avec remise. Raison (§ 0 iii) : à N strictement égal, les Ω des hits et des témoins se recouvrent à peine.
Modèle sur les ensembles appariés empilés, effets fixes d'ensemble : ln S = μ_j + γ_W·ρ + δ·ℓ + κ·Π + H·(η + Δγ·ρ + Δδ·ℓ +
Δκ·Π). Statistique Δγ (γ_H = γ_W + Δγ ; facteur γ_H/γ_W descriptif). FL dans les ensembles, p unilatéral.
SURVIT si Δγ > 0 et p ≤ 0,01 ; TUÉE si p > 0,05 ; INDÉCISE sinon ; NON CONCLUANT si moins de 100 hits appariés.
Équilibre rapporté (|Δℓ| et |Δ ln N| moyens).
Portée : TUÉE veut seulement dire : à Ω et N comparables (fenêtres ci-dessus), la pente de Sha sur le refoulé n'est pas plus
forte chez les hits que chez les non-hits ; le facteur de V59 viendrait alors de la géométrie (Ω petit devant N), pas du statut
de hit. SURVIT ne dit rien au-delà de ces fenêtres.

## 6. Q1 (Julien, verrouillée) : effet de courbe ou effet de classe d'isogénie ?
Fait mathématique (rappel) : dans une classe, L(E, 1) est fixe ; l'identité de BSD impose donc, membre par membre,
ln S_dev − 2 ln T_dev = −ℓ_dev − Π_dev + ρ_dev : l'échange interne est mécanique (invariance du quotient de BSD par isogénie,
Cassels). La question est de savoir d'où vient la part de Sha : de cet échange interne, ou d'un excès entre classes.
(a) Part de Sha chez les hits : hits de H1 dont tous les membres de la classe ont S carré (exclus comptés) :
ln S = α + γ_C·ρ̄ + γ_I·ρ_dev + δ_C·ℓ̄ + δ_I·ℓ_dev + κ_C·Π̄ + κ_I·Π_dev. FL unilatéral pour γ_C (modèle sans ρ̄) et pour γ_I
(modèle sans ρ_dev).
Lecture : ENTRE CLASSES si γ_C > 0, p_C ≤ 0,01 et p_I > 0,05 ; DANS LA CLASSE si γ_I > 0, p_I ≤ 0,01 et p_C > 0,05 ; LES DEUX
si les deux sont > 0 à p ≤ 0,01 ; AUCUN si les deux p > 0,05 ; INDÉCIS sinon.
Partages rapportés : entre classes (moyennes de classe : Sha, L, torsion ; Sha − L − torsion = 1 à 10^-6) et dans la classe
(tous les membres : Sha et torsion ; Sha − torsion = 1 à 10^-6).
(b) Le facteur : ensembles appariés de P2 restreints aux hits et témoins à classe complète ; même décomposition, croisée avec H
(effets fixes d'ensemble) ; Δγ_C et Δγ_I, FL dans les ensembles, p unilatéraux ; même grille de lecture ; NON CONCLUANT si
moins de 100 hits appariés.
Descriptif (lien avec V42 et V43, Sha = 9 « ombres de 3-isogénie ») : classes avec ou sans 3-isogénie, part de celles où S
varie dans la classe.

## 7. Q4 (Julien, verrouillée) : la pente en N tient-elle en grand ?
(a) Tendance sur H1 : ln S = α + θ·ρ·(ln N − m) + γ·ρ + δ·ℓ + κ·Π + λ·(ln N − m), m = moyenne de ln N sur H1 ; FL pour θ,
p bilatéral ; D = écart entre les centiles 90 et 10 de ln N sur H1.
Lecture : GRANDIT si θ > 0 et p ≤ 0,01 ; RETOMBE si θ < 0 et p ≤ 0,01 ; PLAT si p > 0,05 et |θ|·D < 0,10 ; INDÉCIS sinon.
(b) Tranches : tertiles de N sur H1 (coupures prises sur N seul) : γ du modèle ℓ et son p par tranche ; référence N ≤ 10^5
(données anciennes, même modèle, 335 hits). « Plafonne » se lit sur les tranches (descriptif).
(c) Retombe vers les témoins ? Δγ de P2 par tranche (ensembles dont le hit est dans la tranche, si au moins 30 hits
appariés) ; « retombe vers les témoins » si p(T3) > 0,05 alors que p(T1) ≤ 0,01 (descriptif).

## 8. Secondaires (sans verdict ; objections A1 à A5 de Grok et suggestions de Claude)
- S1 (A1) filtre : rejets comptés (hits, témoins, membres) ; modèle sans filtre si au moins un hit rejeté.
- S2 (A2) covariables : modèle P1 + ln N, ω(N), ln P+(N), Λ_ns.
- S3 (A4) valeurs discrètes : logistique 1[S > 1] ~ ρ + ℓ + Π (rapport de vraisemblance) ; régression de √S ; modèle ℓ sans
  les S ≥ 100.
- S4 (A5) distribution de ρ (moyenne, variance, part ρ > 0, places non déployées, dont celles à n_p ≥ 4), hits et témoins.
- S5 expérience naturelle : ln S ~ D + ℓ + Π (le type de la place dominante est fixé par un symbole de Legendre) ; FL
  unilatéral pour D.
- S6 les signes sont-ils au hasard ? part des places dominantes déployées, hits et témoins, tous rangs et rang 0, test
  binomial bilatéral contre 1/2.
- S7 un hit par classe d'isogénie (le premier dans l'ordre du catalogue), modèle P1.
- S8 partage S, L, T avec ℓ (identité = 1 à 10^-6, contrôle) et avec ln aire (comme V59).
- S9 témoins seuls (W1) : modèle P1 et modèle ℓ.
- S10 N strictement égal et |Δℓ| ≤ 0,5 : nombre de hits appariés ; Δγ si au moins 30.
- Hors V60, pour la suite : Q2 (rang ≥ 1, régulateur), Q3 (résidu 1,45 de V54 et les 66 de T10), Q5 (ce qui borne Sha),
  V61 (à quelle descente Sel_n le stock devient visible, parties impaires).

## 9. Contrôles
- C0 liste (fait) ; C1 code de calcul = V58 sur les niveaux anciens (fait) ; C2 rejeu de V59 par v60_stats.py (fait).
- C3 formule locale sur toutes les courbes de Frey neuves (n_p = 2·v_p(abc), −8 en 2 ; c_p = n_p si a_p = +1, 2 sinon ;
  bloquant aux places impaires) et sur les membres des classes (c_p = n_p si a_p = +1 ; 2 si n_p pair, 1 sinon).
- C4 ℓ de ellbsd = ln(ω1 × composantes réelles) à 10^-9, toutes courbes et membres (modèle minimal : objection A3).
- C5 Σ ln c_p = Π − ρ, et ρ = Σ ln(n_p/2) pour les courbes de Frey, à 10^-9.
- C6 identités de BSD dans les partages (§ 6, S8) à 10^-6.

## 10. Paris de Claude (avant calcul)
- P1 : SURVIT (règles 3 et 4 passées) : 55 %.
- P2 : TUÉE (à Ω et N comparables, le facteur disparaît) : 60 %.
- Q1 (a) : LES DEUX : 50 % ; γ_I > γ_C : 75 %. Q1 (b) : AUCUN.
- Q4 : PLAT : 45 %.
- S5 : effet de D positif avec p ≤ 0,05 : 65 %.
- S6 : hits tous rangs, part des dominantes déployées non distincte de 1/2 (p > 0,05) : 60 %.

## 11. Réplication (Grok, aveugle) et publication
- Après le scellé, 30 courbes de contrôle tirées avec un seul numpy default_rng(20261212) : d'abord 20 hits de H1 (indices
  sans remise, dans l'ordre de la liste), puis 10 témoins parmi ceux qu'utilise P2 (sans doublon, triés par N, a, b). Seuls
  les triplets et ce protocole sont envoyés. Grok recalcule N, n_p, a_p, c_p, ρ, Π, T, Ω et, s'il le peut, L(E, 1) et S, et
  envoie son code. Concordance : invariants entiers identiques ; ℓ et L à 10^-6 près en relatif ; S identique.
- Ensuite la table de H1 (a, b, c, N, ρ, Π, ln aire, ℓ, S, L, T) : Grok refait P1 et (a). Concordance : γ à 10^-6 ; p du même
  côté des seuils 0,01 et 0,05.
- Le plan scellé est publié dans l'atlas (en cours) avant les résultats.

## 12. Procédure
Calcul : v60_calc.py neuf → code/v60/v60_neuf.json ; v60_stats.py plan → v60_sortie_plan.txt, v60_resultats_plan.json.
Fiche : resultats/V60_le_stock_refoule_niveaux_neufs_2026-12-12.md ; JOURNAL § 61 ; Mac.
