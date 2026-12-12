# PREREG V61 : dans quelles composantes primaires du Sha analytique retrouve-t-on l'association avec le stock refoulé ?

Écrit par Claude le 12 déc. 2026, de 09:45 à 09:49 (heures de Paris), avant tout calcul de V61 sur les niveaux neufs.
Scellé par sha256 (SHA256_PREREG_V61.txt), copié et vérifié sur le Mac avant le calcul, puis publié dans l'atlas (section
« en cours »). GO du projet à 08:14 (« oui », pour V61). Données : celles de V60, aucune courbe recalculée.

## 0. Origine

V59 et V60 : chez les hits abc de rang 0, ln S monte avec le stock refoulé ρ (V60 : γ = 0,428, p = 5·10^-5) ; dans une classe
d'isogénie l'échange est mécanique (pente 0,79), entre classes 0,45 ; à Ω et N comparables, les hits ne font pas mieux que les
témoins (Δγ = +0,017, p = 0,18). V62 : à type de classe fixé, la face Sha du partage tient (0,47 chez les hits).
Question proposée au projet, acceptée à 08:14 (« oui ») : à quelle descente le stock refoulé devient-il visible dans Sha ? La
2-partie est polluée par la 2-torsion complète des courbes de Frey : le test porte sur les parties impaires.
Le plan (version 1) a été envoyé à ChatGPT pour objections avant tout calcul (journal/papierC_V61_suggestion_chatgpt_ENVOYEE_2026-12-12.txt,
sha256 32e9614c…ef9c). Ses objections et critères de mort sont gelés dans journal/papierC_V61_objections_chatgpt_RECU_2026-12-12.txt
(sha256 1f13dad5…f4d1). Ce plan les reprend ; ses critères de mort sont recopiés tels quels en annexe.
Reformulation (objection A1 de ChatGPT) : l'ordre de Sha ne donne pas la profondeur de descente ((Z/ℓ)^4 et (Z/ℓ²)² ont le même
ordre ; le premier est vu dès la ℓ-descente, le second demande une ℓ²-descente). V61 identifie des composantes primaires, pas une
profondeur de descente. Question de V61 : « Dans quelles composantes primaires de Sha analytique retrouve-t-on l'association
avec le stock refoulé ? » Portée : Sha analytique (le S de V60) ; aucun groupe de Selmer n'est calculé.

## 1. Ce qui est déjà su, et ce que les modèles publiés prédisent

1. (Fait standard.) Au rang 0, si E(Q)[ℓ] = 0, la suite 0 → E(Q)/ℓ^r → Sel_{ℓ^r} → Sha[ℓ^r] → 0 donne Sel_{ℓ^r} ≅ Sha[ℓ^r].
   Si BSD est vraie, la ℓ-partie de Sha est d'ordre ℓ^{v_ℓ(S)}. Son ordre est mesuré ici, pas sa structure.
2. (Fait standard, preuve en une ligne.) Si φ : E → E′ est une isogénie de degré d premier à ℓ, φ̂∘φ = [d] et φ∘φ̂ = [d] sont
   inversibles sur les groupes de ℓ-torsion primaire ; φ induit donc une bijection Sha(E)[ℓ^∞] → Sha(E′)[ℓ^∞]. Conséquences : la partie
   impaire de S est la même sur une composante connexe du graphe des 2-isogénies ; la partie première à tous les degrés de la
   classe est la même sur toute la classe. L'échange interne de V60 (pente 0,79) est donc 2-primaire, et 3-primaire en plus dans
   les classes à 3-isogénie. Contrôlé par C-iso (§ 10).
3. (BSD en valuations, rappel de ChatGPT, A3.) v_ℓ(S) = v_ℓ(L(E,1)/Ω) + 2·v_ℓ(T) − Σ_{p | N} v_ℓ(c_p). Pour ℓ impair, une place non
   déployée ne contribue pas au dernier terme (c_p = 2). Chez les hits de V60, T ∈ {4, 8, 12, 16} (V62, D7) : 2·v_ℓ(T) ≠ 0 pour ℓ
   impair seulement si 3 | T.
4. (Lecture de Claude, à ne pas prendre pour un énoncé du papier.) D'après la lecture faite pour V62, le modèle de Bhargava, Kane,
   Lenstra, Poonen et Rains (arXiv 1304.3971), en accord avec les heuristiques de Delaunay, donne la loi de Sha[p^∞] selon le rang
   seul, sans dépendance aux données locales. Pris à la lettre pour p = 3, 5, 7, il prédit γ_3 = γ_5 = γ_7 = 0 (aucune association
   de ces parties avec ρ) et θ = 0 (P3). L'association de ln S avec ρ, imposée par l'identité de BSD, devrait alors passer par
   la 2-partie, les grands premiers (y_≥11), L et la torsion.
5. (Idée folle, spéculation : le « canal ℓ-adique ».) Si ℓ divise l'exposant n_p d'une place non déployée p ≠ ℓ (stock refoulé,
   c_p = 2), ce contenu ℓ-adique passe dans Sha[ℓ]. Heuristique contraire (spéculation : descente de niveau de Ribet et parité) :
   si ℓ | n_p, E est congrue mod ℓ à une forme F de niveau N/p, de signe −a_p·w(E) ; en place déployée F est de signe −1 et
   L(F, 1) = 0 force ℓ | L^alg(E, 1), absorbé par ℓ | c_p ; en place non déployée rien n'est forcé ; elle prédit θ ≈ 0.
   ChatGPT (A6) y voit quatre trous (irréductibilité de E[ℓ], conservation des autres signes, congruence des valeurs centrales,
   absorption par Tamagawa) : « θ ≈ 0 doit rester le pari d'une heuristique concurrente, et non une conséquence démontrée du
   théorème de Ribet. »
6. (A3, A5, A7 de ChatGPT.) Une association n'est pas un transfert ; un θ positif établirait une association propre au premier
   considéré, pas un transfert arithmétique. Les rapports γ_ℓ/γ sont des contributions signées à une pente, pas des proportions
   physiques d'un stock.

## 2. Ce qui a été vu avant le scellé (déclaré)

(i) Toutes les sorties de V58 à V62 (fiches ; code/v60/v60_sortie_plan.txt ; code/v62/v62_sortie_plan.txt), dont : P2 de V60
(1 390 hits appariés, 916 témoins utilisés, Δγ = +0,017, p = 0,18) ; Q1 de V60 (41 classes de hits avec une 3-isogénie, 1 661
sans) ; D7 de V62 (T chez les hits : 4 pour 1 562, 8 pour 121, 12 pour 16, 16 pour 3).
(ii) Des valeurs de Sha impaires aux niveaux anciens, vues dans des tests plus anciens (V43 : Sha = 9 au conducteur 2 310 ;
V58 : Sha = 9 pour une courbe de conducteur 2 534).
(iii) La version 1 de v61_stats.py (écrite vers 08:50, avant les objections) n'a jamais été lancée, même en fumée. Elle est gardée
telle quelle : code/v61/v61_stats_v1_avant_objections.py (sha256 46c0a4f7…5bee).
(iv) Version 2 (ce plan) : essai de fumée sur les niveaux anciens (N ≤ 10^5) qui n'affiche que « section : OK »
(code/v61/v61_fumee_sortie.txt, sha256 2c0f5709…bdb : 12 sections OK, sorties vérifiées sérialisables) ; validation du bootstrap sur données SIMULÉES, sans aucune donnée de V60
(code/v61/v61_simu_wcr.py, sha256 3a0076b6…c265, et sa sortie v61_simu_wcr_sortie.txt, 9f1d5a40…42e5 : sous H0, rejet à 5 % dans 4,3 % des cas sans effets fixes et 6,0 % avec effets fixes non
emboîtés ; couverture de U95 : 93,7 % et 93,7 % ; 300 répétitions, 999 tirages).
(v) Aucune statistique de V61, aucun compte de parties impaires, aucune fréquence de ℓ | S, aucun compte de A ou de B n'a été
calculé ou lu, ni sur les niveaux neufs ni sur les anciens.
(vi) Les règles sont passées de la version 1 (Freedman–Lane, verdict au seuil de p) à la version 2 (effets minimaux, bootstrap
par classe) après les objections de ChatGPT, sans aucun nombre de V61.

## 3. Données, et état de la réplication de V60

Niveaux neufs : code/v60/v60_neuf.json (sha256 5ff3d8527dd9fb3655d87fb7f999ff0dc2357f1ba85f68d64ba00ff71ddee7d8) ; niveaux anciens
(fumée seulement) : code/v60/v60_ancien.json (efa00e7bc6c7f082751d9143772f9dfbc9c0f72d01bf479b9f09ba88ecf725ae).
H1 = hits des niveaux neufs (10^5 < N ≤ 3·10^7), rang 0, S carré : 1 702. W1 = témoins des niveaux neufs, rang 0, S carré : 6 721.
Classe d'isogénie : celle de V60 (PARI ellisomat : membres en modèle minimal, matrice des degrés, degrés premiers). S de chaque
membre : L(E, 1)·T²/(Ω·∏c_p) arrondi, contrôlé entier carré (V60).
Réplication de V60 : l'étape 1 de Grok est NON CONCORDANTE après quatre essais (N, Π et le comptage des a_p aux places impaires
concordent ; le choix du tordu, a_2, T, ℓ, L et S ne sont pas calculés par Grok). V61 repose donc, comme V62, sur les valeurs de
PARI de V60, contrôlées en interne, pas encore répliquées de l'extérieur.

## 4. Variables

S : entier, Sha analytique de V60. Pour ℓ = 2, 3, 5, 7 : v_ℓ(S) ; reste = S/(2^{v_2} 3^{v_3} 5^{v_5} 7^{v_7}), premier à 210.
y_ℓ = v_ℓ(S)·ln ℓ ; y_≥11 = ln(reste) ; y_impair = ln(S/2^{v_2(S)}) = y_3 + y_5 + y_7 + y_≥11 ; ln S = y_2 + y_impair (arithmétique
entière exacte, puis logarithmes).
ρ, ℓ = ln Ω, Π : comme V60, pour la courbe de Frey (ρ = Σ_{a_p = −1} ln(n_p/c_p), Π = Σ ln n_p).
Classe : clé = liste triée des modèles minimaux de ses membres. 2-graphe : arête entre deux membres si la matrice des degrés
vaut 2 ; « 2-connexe » = 2-graphe connexe.
P3, pour ℓ ∈ {3, 5, 7} : Y_ℓ = 1[ℓ | S] ; A_ℓ = 1 si une place non déployée p ≠ ℓ (a_p = −1) a ℓ | n_p ; B_ℓ = 1 si une place
déployée p ≠ ℓ (a_p = +1) a ℓ | n_p. La place 2 compte (n_2 = 2·v_2(abc) − 8) ; variante sans la place 2 en descriptif.
Contrôles par premier : N_ℓ = 1[ℓ | N] ; irr_ℓ = 1 si ℓ n'est pas un degré premier de la classe (E[ℓ] réductible sur Q si et
seulement s'il existe une ℓ-isogénie rationnelle, fait standard) ; vc_ℓ = v_ℓ(∏_{p | N} c_p).

## 5. Inférence (critères de ChatGPT, annexe)

Principale : bootstrap sauvage restreint regroupé (WCR), statistique t studentisée, 20 000 tirages, graine 20261212.
- Modèle y = Xβ (+ effets fixes à une dimension, absorbés par centrage dans le groupe). β̂ par moindres carrés.
- Variance regroupée CR1 du coefficient j : se_j² = G/(G − 1) · Σ_g (Σ_{i ∈ g} P_ji û_i)², P = (X̃′X̃)^(−1) X̃′, X̃ = X centré
  par les effets fixes, û les résidus, G le nombre de grappes.
- Grappes : P1, la classe d'isogénie du hit. P2, la classe d'isogénie de la courbe de chaque ligne empilée (un témoin réutilisé
  dans plusieurs ensembles reste dans sa grappe ; les ensembles sont des effets fixes, non emboîtés dans les grappes). P3, la
  classe d'isogénie de la courbe (ses trois lignes dans la même grappe ; effet fixe de courbe emboîté). Numérotation : rang de la
  clé de classe dans la liste triée des clés distinctes.
- Poids : rng = numpy.random.default_rng(20261212) ; V = 2·rng.integers(0, 2, size=(20 000, G), dtype=int8) − 1 ; le tirage b
  donne le poids V[b, g] à toutes les lignes de la grappe g. Une matrice V par analyse, la même pour tous les η0 de l'analyse.
- Sous H0 : β_j = η0, résidus restreints ũ = M(y − η0·x_j) (M : projection orthogonale aux autres régresseurs, après les effets
  fixes) ; y* = (y − ũ) + ũ·v_g ; réajustement complet, effets fixes réestimés ; t* = (β*_j − η0)/se*. Statistique observée :
  t(η0) = (β̂_j − η0)/se.
- p unilatéral (H0 β_j = 0 contre β_j > 0) = (1 + #{t*(0) ≥ t(0)})/(1 + 20 000).
- U95, borne supérieure unilatérale à 95 % par inversion du test : plus petit η0 ≥ β̂_j tel que
  p_inf(η0) = (1 + #{t*(η0) ≤ t(η0)})/(1 + 20 000) ≤ 0,05 ; doublement du pas (départ se), puis dichotomie, tolérance 10^-5.
Descriptifs seulement : Freedman–Lane de V60 (P1, P2) et permutation des trois premiers dans chaque courbe (P3, version 1).

## 6. PRINCIPAL P1 : association impaire

Sur H1 : y_impair = α + γ_imp·ρ + δ·ln Ω + κ·Π (modèle de V60, réponse y_impair). Paramètre γ_imp ; effet minimal η_min = 0,10.
C-effectif : au moins 30 classes d'isogénie distinctes avec partie impaire > 1. Règle commune (§ 11).

## 7. PRINCIPAL P2 : spécificité abc

Ensembles appariés de V60, gelés (fonction apparie de V60 : |Δ ln Ω| ≤ 0,25, |Δ ln N| ≤ ln 2, au plus 5 témoins par hit, les plus
proches, égalités départagées par (N, a, b)) ; contrôle : 1 390 hits appariés et 916 témoins utilisés, sinon arrêt.
Modèle empilé de V60, réponse y_impair : effets fixes d'ensemble ; régresseurs ρ, ln Ω, Π, H (1 pour le hit), H·ρ, H·ln Ω, H·Π.
Paramètre Δγ_imp (coefficient de H·ρ) ; effet minimal η_min = 0,10. Pondération : une ligne par courbe et par ensemble ; un
témoin réutilisé compte dans chaque ensemble où il figure (comme V60) ; la dépendance qui en résulte est prise par les grappes.
C-effectif : au moins 30 classes distinctes avec partie impaire > 1 chez les hits appariés, et autant chez les témoins appariés.

## 8. PRINCIPAL P3 : canal ℓ-adique (test tueur de l'idée folle du § 1.5)

Panel (courbe i de H1, ℓ ∈ {3, 5, 7}), probabilité linéaire à double effet fixe : Y_iℓ = α_i + β_ℓ + θ·A_iℓ + φ·B_iℓ + ε_iℓ
(effet fixe de courbe par centrage, indicatrices de 5 et 7). Paramètre θ, à B fixé ; effet minimal η_min = 0,02 (deux points
de probabilité absolue). C-effectif : au moins 30 classes avec variation de Y entre les premiers et au moins 30 classes avec
variation de A entre les premiers.

## 9. Descriptifs (sans verdict ; la règle commune est appliquée pour information, marquée « lecture_regle »)

D1 : parts par premier (pentes de y_2, y_3, y_5, y_7, y_≥11, y_impair sur le modèle de P1, rapportées à γ de ln S), parts
cumulées, courbes avec ℓ | S, courbes et classes à partie impaire > 1 ; chez les hits, les témoins, les hits et les témoins
appariés ; chez les hits, WCR (p) pour chaque partie.
D2 : dans la classe (version 1) : pentes de ln S, y_2, y_3 sur les écarts à la moyenne de classe (classes sans et avec 3-isogénie).
D3 (P1, contrôles demandés par ChatGPT et autres) : (a) avec ln N ; (b) classes 2-connexes ; (c) une observation par classe
(moyennes des hits de la classe), grappes singletons ; (d) Freedman–Lane de V60 ; (e) sans 3-isogénie ni 3-torsion ;
(f) logistique de 1[partie impaire > 1], rapport de vraisemblance ; (g) même modèle sur les témoins W1.
D4 (P2) : Freedman–Lane de V60 ; grappes = composantes connexes des ensembles reliés par une classe commune (si au moins 30).
D5 (P3) : permutation de la version 1 ; exclusion de 3, de 5, de 7 tour à tour ; avec 1[ℓ | N] en régresseur ; courbes à E[3],
E[5], E[7] irréductibles ; premier par premier (Y_ℓ sur A_ℓ, B_ℓ, ρ, ln Ω, Π), sur toutes les courbes, sur ℓ ∤ N, sur E[ℓ]
irréductible ; sans la place 2 ; sur les témoins W1.
D6 (support et absorption) : fréquence de Y par premier ; pour chaque configuration (A, B) : nombre de courbes, taux de Y,
moyenne de v_ℓ(∏c_p) ; nombres de courbes avec ℓ | N et avec E[ℓ] réductible ; hits et témoins.

## 10. Contrôles

Bloquants (un échec arrête tout, sans verdict, pour audit) :
- C-Sha : S entier exact (pas un flottant), ≥ 1, carré, pour chaque ligne et chaque membre de classe contrôlé.
- C1 : S = 2^{v_2} 3^{v_3} 5^{v_5} 7^{v_7}·reste exactement, reste premier à 210 ; ln S = Σ y à 10^-9.
- C-iso, sur chaque classe complète de H1 et W1 : matrice des degrés symétrique, diagonale de 1 ; (a) partie impaire de S
  constante sur chaque composante du 2-graphe ; (b) partie de S première à tous les degrés de la classe constante sur la
  classe ; (c) classe dont le seul degré premier est 2 : 2-graphe connexe.
- C-add : à lignes et régresseurs identiques, Σ_ℓ γ_ℓ + γ_≥11 = γ et γ_2 + γ_impair = γ à 10^-9 (H1, W1, empilement de P2).
- C-apparie : 1 390 hits appariés et 916 témoins utilisés (V60).
- C_inference : (1) coefficient et se CR1 de P1 contre une boucle naïve sur les grappes ; (2) θ et φ de P3 égaux au double effet
  fixe de la version 1 ; (3) coefficient de P2 égal à celui de la méthode de V60 ; (4) pour P1, P2, P3, le premier tirage
  bootstrap refait dans l'espace d'origine, effets fixes réestimés.
Non bloquants, donnant NON CONCLUANT pour le principal concerné (jamais TUÉE) : C-rang (rang plein, se finie et > 0) et C-effectif.

## 11. Règle de verdict et lecture (critères de ChatGPT, annexe)

SURVIT : η̂ ≥ η_min et p unilatéral ≤ 0,01. TUÉE : U95 < η_min. INDÉCISE : tous les autres cas. NON CONCLUANT : échec d'un
contrôle d'effectif ou d'identifiabilité. TUÉE signifie qu'un effet positif de l'amplitude préenregistrée est exclu au niveau de
confiance retenu ; cela ne démontre pas que l'effet est exactement nul.
Lecture d'ensemble : table de ChatGPT (annexe), appliquée telle quelle ; une combinaison absente de la table est lue « hors de la
table, au cas par cas, sans conclusion d'ensemble ».

## 12. Paris de Claude (avant calcul)

P1 : SURVIT 40 %, INDÉCISE 25 %, TUÉE 35 %. Raison (spéculation) : la face Sha de V62 est grande (0,47) ; si sa partie impaire en
porte un quart, γ_imp ≈ 0,10, juste au seuil.
P2 : TUÉE 60 %, INDÉCISE 35 %, SURVIT 5 %. Raison : Δγ total de V60 = +0,017.
P3 : TUÉE 50 %, INDÉCISE 40 %, SURVIT 10 %. Raison : lecture du § 1.4 et heuristique du § 1.5.
C-iso passe sur toutes les classes : 95 %.
D1 : part 2-primaire γ_2/γ ≥ 0,6 chez les hits : 60 % ; chez les hits, part de y_3 ≥ part de y_≥11 : 60 %.
Lecture d'ensemble : « écartées » (TUÉE, TUÉE, TUÉE) 25 % ; « association impaire générale » (SURVIT, TUÉE, TUÉE) 20 % ;
autre 55 %.

## 13. Réplication et publication

Le plan scellé est publié dans l'atlas (en cours) avant le calcul. Après le calcul, ChatGPT reçoit le GO et une table de H1
(colonnes de sa réponse C : a, b, c, N, S en entier décimal exact, ρ, ln Ω, Π, A_ℓ, B_ℓ, plus identifiant de courbe, de classe,
tordu, T, irréductibilité de E[3], E[5], E[7], v_ℓ(∏c_p)) ; les matrices des degrés pour C-iso ; pour P2, les témoins et la liste
gelée des ensembles appariés avec identifiants. ChatGPT refait P1 et P3 (et P2 s'il le peut) avec le même WCR (même numérotation
des grappes, même appel du générateur). Concordance : coefficients et se à 10^-6 ; p et U95 du même côté des seuils (0,01 ; η_min).
ChatGPT n'a pas PARI : S n'est pas recalculé de l'extérieur (déclaré).

## 14. Procédure

Code : code/v61/v61_stats.py (sha256 1ddca75977b4803130ccc330c5b897cefacd0ce2a4e004429e627cffc133bc56). Ses fonctions de lecture, de régression, de Freedman–Lane et d'appariement
sont copiées telles quelles de code/v60/v60_stats.py (d158dbe580c2cac3b1693daab9bb5db694b9627c2f845f1610f1ce9f095e3fa5).
Lancement : python3 -I v61_stats.py plan v60_neuf.json v60_ancien.json code/v61/ → v61_sortie_plan.txt, v61_resultats_plan.json.
Fiche : resultats/V61_… ; JOURNAL (paragraphe suivant) ; Mac ; atlas (verdict).

## Annexe : critères de mort de ChatGPT, texte gelé recopié tel quel

Source : journal/papierC_V61_objections_chatgpt_RECU_2026-12-12.txt (partie B). Ce sont ses mots ; les règles des § 5 à 11 en
sont la mise en œuvre.

```text
B. Mes critères de mort — texte à sceller

Mon objection fondamentale : p > 0,05 ne signifie pas que l'hypothèse est morte.

Je propose de définir un effet minimal scientifiquement pertinent, puis de chercher à exclure cet effet.

Les seuils d'amplitude proposés ci-dessous sont conventionnels et fixés avant observation des données V61.

V61 — Contrôles bloquants

C-iso : vérifier la connexité par chaînes de 2-isogénies des classes auxquelles l'invariance impaire est appliquée et l'égalité des parties impaires de Sha analytique. Toute exception à l'invariance attendue entraîne un arrêt pour audit.

C-Sha : S doit être un entier carré strictement positif, conservé en arithmétique entière exacte.

C-add : la somme des pentes primaires doit restituer la pente totale à 10⁻⁹ près en erreur absolue.

C-rang : vérifier l'identifiabilité des coefficients et la finitude des erreurs standards.

C-effectif :

P1 : au moins 30 classes d'isogénie distinctes avec partie impaire non triviale.

P2 : au moins 30 classes de ce type chez les hits et chez les témoins appariés.

P3 : au moins 30 classes présentant une variation de Y entre les premiers et au moins 30 classes présentant une variation de A entre les premiers.

Ces seuils sont des conditions minimales d'effectif, pas des garanties de puissance.

Un défaut d'effectif ou d'identifiabilité donne NON CONCLUANT, jamais TUÉE.

P1 — Association impaire

Paramètre : γ_imp.

Effet minimal pertinent : 0,10.

P2 — Spécificité abc

Paramètre : Δγ_imp.

Effet minimal pertinent : 0,10.

P3 — Canal ℓ-adique

Paramètre : θ, conditionnellement à B.

Effet minimal pertinent : 0,02, soit deux points de pourcentage de probabilité absolue.

Règle commune de décision

Soit η le paramètre testé, η_min son effet minimal pertinent et U95 sa borne supérieure de confiance unilatérale à 95 %.

SURVIT : η estimé ≥ η_min et p unilatéral ≤ 0,01.

TUÉE : U95 < η_min.

INDÉCISE : tous les autres cas.

NON CONCLUANT : échec d'un contrôle d'effectif ou d'identifiabilité.

TUÉE signifie qu'un effet positif de l'amplitude préenregistrée est exclu au niveau de confiance retenu. Cela ne démontre pas que l'effet est exactement nul.

Inférence

20 000 tirages, graine 20261212.

Wild cluster bootstrap restreint, statistique studentisée, regroupement par classe d'isogénie. Les intervalles sont obtenus par inversion du test correspondant.

Pour P2, tenir également compte des dépendances introduites par les ensembles appariés et les témoins réutilisés.

Les permutations originales de P3 entre les premiers sont conservées exclusivement comme descriptif, sans pouvoir décisionnel.

Les appariements V60 restent gelés.

Toute modification des critères après ouverture des données est interdite.

Lecture des verdicts

P1 | P2 | P3 | Interprétation
Survit | Tuée | Tuée | Association impaire générale
Survit | Survit | Tuée | Excès spécifique abc, sans canal détectable
Survit | Tuée | Survit | Canal possible, non spécifiquement abc
Survit | Survit | Survit | Les trois pistes restent ouvertes
Tuée | — | Survit | Canal ciblé sans effet agrégé substantiel
Tuée | Tuée | Tuée | Les trois hypothèses quantitatives sont écartées aux amplitudes fixées

Mon appréciation avant calcul : P3 est le test le plus discriminant de V61, à condition de corriger son inférence. Je ne parie pas sur son résultat.
```
