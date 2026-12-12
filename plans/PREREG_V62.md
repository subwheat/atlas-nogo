# PREREG V62 : le prisme. Le partage du stock refoulé tient-il à type de classe d'isogénie fixé ?

Écrit par Claude le 12 déc. 2026, de 09:19 à 09:20 (heures de Paris), avant tout calcul de V62 sur les niveaux neufs. Scellé par
sha256 (SHA256_PREREG_V62.txt), copié et vérifié sur le Mac avant le calcul, puis publié dans l'atlas (section « en cours »).
GO du projet à 08:48 (« oui », pour le test « prisme »). Données : celles de V60, aucune courbe recalculée.

## 0. Origine

Le projet (08:48) : « à part imaginer que le canal agirait comme un prisme à 6 faces qui dispatch les fuites vers des
géométries des familles je ne vois plus grand chose ici » ; « ce prisme agit quasiment à l'identique sur les courbes témoins
[…] mais ce prisme dit quelquechose sur tous les nombres... c'est quand même non trivial ». Un second assistant, dans le même
message : l'identité de BSD impose que la somme se conserve, pas les proportions du partage ; ces proportions pourraient venir du
seul comptage des classes à 2- et 3-isogénies dans la plage ; « Si le partage reste stable même à type de classe d'isogénie fixé,
là tu tiens quelque chose qui dépasse le simple effet de comptage. »
Question fixée par le coordinateur (08:49) : le partage du stock refoulé (Sha, L(E, 1), torsion) reste-t-il stable à type de
classe d'isogénie fixé (taille et degrés de la classe), sur toutes les courbes, hits et témoins ? Ou se déduit-il du seul
comptage des types de classes ? Lire d'abord les modèles publiés pour savoir ce qui serait déjà prédit.
Textes gelés : journal/papierC_V62_origine_prisme_2026-12-12.txt.
Remarque : le triplet 29 / 47 / 20 est celui de V59 (N ≤ 10^5, avec ln aire). Sur les niveaux neufs de V60 (avec ℓ = ln Ω) il
vaut 0,428 / 0,476 / 0,096 ; avec ln aire, 0,417 / 0,473 / 0,094. Il a donc déjà bougé d'un jeu de niveaux à l'autre.

## 1. Ce que les modèles publiés prédisent déjà (lectures de Claude avant le scellé)

1. Dans une classe d'isogénie. L(E, 1) est le même pour tous les membres et le quotient de BSD est invariant par isogénie
   (Cassels). Pour une p-isogénie, les rapports c_v/c′_v et Ω/Ω′ sont donnés place par place : T. et V. Dokchitser, « Local
   invariants of isogenous elliptic curves », Trans. AMS 2015, arXiv 1208.5519 (tableau 1, th. 6.1, 8.2 et 8.7 ; par exemple,
   à une place déployée c/c′ = p^{±1} ; à une place non déployée c/c′ = 1 si p est impair, et 2, 1 ou 1/2 si p = 2). L'échange entre Sha et torsion à
   l'intérieur d'une classe est donc imposé (V60, Q1 : 0,534 / 0,466). V62 ne teste rien à l'intérieur d'une classe.
2. Valeurs de L. Watkins, « Some heuristics about elliptic curves », Exp. Math. 17 (2008), arXiv math/0608766 : L(E, 1) est
   modélisé par les matrices aléatoires, avec un facteur arithmétique fait de facteurs locaux ; aux places de mauvaise
   réduction, L_p(1) = (1 − a_p/p)^(−1) (son éq. 2) ; Sha est discrétisé par la condition L < Ω·τ/T². Prédiction tirée par
   Claude (spéculation, testée en P3) : la part de L du stock refoulé est celle des facteurs d'Euler de mauvaise réduction.
   Basculer une place de déployée à non déployée change ln L_p(1) de −ln((p + 1)/(p − 1)) : −1,10 en 2, −0,69 en 3, −0,41
   en 5, −0,29 en 7.
3. Sha. Delaunay (Exp. Math. 10, 2001), lu à travers Bhargava, Kane, Lenstra, Poonen et Rains (arXiv 1304.3971), dont le modèle
   (conoyau d'une matrice alternée aléatoire) concorde avec celui de Delaunay : la loi des parties p-primaires de Sha y est
   indépendante des données locales ; ces auteurs notent que des familles restreintes peuvent se comporter très différemment.
   Le texte de Delaunay lui-même n'a pas été lu. Prédiction : la partie impaire de Sha ne suit pas ρ (c'est l'objet de V61).
4. 2-Selmer dans les familles à 2-torsion. Klagsbrun et Lemke Oliver, arXiv 1406.6745 : le rapport de Tamagawa
   |Sel_φ|/|Sel_φ̂| = ∏_v |H¹_φ(Q_v)|/2 (Cassels) a des termes locaux aux places multiplicatives impaires donnés par des
   symboles de Legendre (prop. 4.2). Prédiction : la part de Sha du stock refoulé est surtout 2-primaire (V61 la mesure).
5. Torsion. Pour y² = (x − e1)(x − e2)(x − e3), le point (e1, 0) est dans 2E(Q) si et seulement si e1 − e2 et e1 − e3 sont des
   carrés (fait standard). Pour une courbe de Frey, cela donne (Claude, contrôlé en D7) : T multiple de 8 si et seulement si
   (courbe non tordue, a et c carrés) ou (courbe tordue par −1, b et c carrés). Et alors (calcul de la tangente au nœud) les
   places impaires divisant c sont déployées. La part de torsion est donc portée par une condition de carrés, liée au type.
6. Statistiques de Tamagawa. Angdinata, Lau, Ono, Swaminathan et Vemulapalli, arXiv 2610.10243 : en ordre de hauteur naïve,
   produit eulérien, et δ_p(I_n déployé) = δ_p(I_n non déployé) pour p ≥ 5. Nos courbes ne sont pas ordonnées ainsi : contexte
   seulement.
Ce qui serait donc déjà prédit : l'échange interne (1), la face L par les facteurs d'Euler (2, testé en P3), la face torsion
par les carrés (5, descriptif D7), une face Sha surtout 2-primaire (4, V61). Ce qui serait neuf : une part de Sha stable à type
fixé, la même dans tous les types, et que les facteurs d'Euler n'expliquent pas.

## 2. Ce qui a été vu avant le scellé (déclaré)

(i) Toutes les sorties de V58, V59 et V60 (fiches ; code/v60/v60_sortie_plan.txt), dont : partages ci-dessus ; Q1 entre classes
0,391 / 0,498 / 0,112, dans la classe 0,534 / 0,466 ; 41 hits de H1 dont la classe a une 3-isogénie, 1 661 sans ; P2 de V60
(1 390 hits appariés, Δγ = +0,017, p = 0,18).
(ii) Les lectures du § 1.
(iii) v62_stats.py : essai de fumée sur les niveaux anciens (N ≤ 10^5) qui n'affiche que « section : OK »
(code/v62/v62_fumee_sortie.txt), passé deux fois (avant et après le changement des règles, ci-dessous). Vérification des
chemins du code sur les niveaux anciens sans lire de nombre, sauf un fait : sur les témoins anciens, moins de 2 types de classe
ont au moins 100 courbes.
(iv) Aucune statistique de V62 et aucun compte de types de classe n'a été calculé ou lu sur les niveaux neufs (hors le compte de
3-isogénies de V60).
(v) Les règles de verdict ont été changées une fois avant le scellé, sans aucun nombre de V62 sur les niveaux neufs : ajout de
seuils d'amplitude, après l'objection de ChatGPT sur V61 (« p > 0,05 ne signifie pas que l'hypothèse est morte », gelée dans
journal/papierC_V61_objections_chatgpt_RECU_2026-12-12.txt).

## 3. Données, et état de la réplication de V60

Niveaux neufs : code/v60/v60_neuf.json (sha256 5ff3d8527dd9fb3655d87fb7f999ff0dc2357f1ba85f68d64ba00ff71ddee7d8) ; niveaux anciens :
code/v60/v60_ancien.json (efa00e7bc6c7f082751d9143772f9dfbc9c0f72d01bf479b9f09ba88ecf725ae). Aucune courbe recalculée.
H1 = hits des niveaux neufs (10^5 < N ≤ 3·10^7), rang 0, S carré : 1 702. W1 = témoins des niveaux neufs, rang 0, S carré : 6 721.
Classe d'isogénie : celle de V60 (ellisomat ; matrice des degrés, position de la courbe de Frey dans la classe).
Réplication de V60 : l'étape 1 de Grok est NON CONCORDANTE après quatre essais (N, Π et le comptage des a_p aux places impaires
concordent ; le choix du tordu, a_2, T, ℓ, L et S ne sont pas calculés par Grok). V62 repose donc sur les valeurs de PARI de V60,
contrôlées en interne (C1 à C6 de V60), pas encore répliquées de l'extérieur. La réplication continue à part.

## 4. Variables

ρ, ℓ = ln Ω, Π, ln S, ln L = ln L(E, 1), 2 ln T : comme V60.
Partage du stock refoulé : sur un même ensemble de courbes, régressions par moindres carrés de ln S, de −ln L et de −2 ln T sur
(1, ρ, ℓ, Π) ; la part de Sha, de L et de torsion est le coefficient de ρ dans chacune. Identité de BSD : la somme vaut 1
exactement, pour tout modèle qui contient ρ, ℓ et Π (avec ou sans effets fixes). Une part est une contribution signée à une
pente : elle peut être négative ou dépasser 1 (remarque A7 de ChatGPT sur V61, valable ici) ; ce n'est pas une proportion
physique d'un stock.
Type de classe : t(E) = taille de la classe | degrés premiers des isogénies | ligne de la courbe de Frey dans la matrice des
degrés, triée (exemple : « 4|2|1,2,2,2 »). Cela fixe la taille et les degrés de la classe, et la place de la courbe de Frey dedans.
ε = Σ_{p | N} ln(p/(p − a_p)) (facteurs d'Euler de mauvaise réduction en s = 1) ; ε_{2,3} : la même somme sur p ∈ {2, 3}.
crit8 = 1 si (courbe non tordue, a et c carrés) ou (courbe tordue, b et c carrés).

## 5. Inférence

Freedman–Lane comme V60 (§ 3 de PREREG_V60) : résidus du modèle réduit permutés (dans les groupes quand il y a des effets fixes,
absorbés par centrage), 20 000 tirages, numpy default_rng(20261212), p = (1 + #{stat* ≥ stat})/(1 + 20 000) ; bilatéral avec |stat|.
Effets fixes de type : centrage dans le type.

## 6. PRINCIPAL P1 : le partage tient-il à type de classe fixé ?

Sur H1 (P1-H, verdict principal) et sur W1 (P1-W, même règle, verdict rapporté à part) :
partage global (sans effet de type) et partage à type fixé (effets fixes de type) ; D = max sur les trois parts de
|part à type fixé − part globale|. c = part de Sha à type fixé ; Freedman–Lane dans les types, unilatéral (c > 0).
NON CONCLUANT si moins de 2 types ont au moins 30 courbes.
SURVIT si c > 0, p ≤ 0,01 et D ≤ 0,10 ; TUÉE si D > 0,20, ou si c < 0,10 et p > 0,05 ; INDÉCISE sinon.
Portée : SURVIT veut seulement dire que, dans cet échantillon, le partage ne vient pas de la composition en types de classe : à
type fixé, les trois parts restent à 0,10 près et Sha garde une part positive. TUÉE veut dire que le partage bouge de plus de 0,20
quand on fixe le type (une partie vient alors du comptage des types), ou que la part de Sha à type fixé est inférieure à 0,10
sans être significative. Rien sur une cause, rien en rang ≥ 1, rien au-delà de ces niveaux.

## 7. PRINCIPAL P2 : le même prisme dans tous les types ?

Sur H1, types d'au moins 100 hits (NON CONCLUANT s'il y en a moins de 2). Dans ces types, modèle complet : pentes de ρ, ℓ et Π
propres à chaque type (effets fixes de type) ; modèle réduit : pente de ρ commune, pentes de ℓ et Π propres au type. Statistique
F de la différence ; Freedman–Lane : résidus du modèle réduit permutés dans les types ; p = (1 + #{F* ≥ F})/(1 + 20 000).
Parts de Sha type par type (rapportées avec L et torsion) ; d_max = max sur les types de |part de Sha du type − part de Sha à
type fixé (effets fixes, mêmes types)|.
HOMOGÈNE si d_max ≤ 0,15 ; HÉTÉROGÈNE si d_max > 0,15 et p ≤ 0,01 ; INDÉCIS sinon.
Portée : HOMOGÈNE veut dire que, dans les types assez peuplés, la part de Sha est la même à 0,15 près ; HÉTÉROGÈNE, que des types
différents ont des prismes différents (le « prisme à 6 faces » serait alors une famille de prismes).

## 8. PRINCIPAL P3 : la face L se déduit-elle des facteurs d'Euler de mauvaise réduction ?

Sur H1 : c = coefficient de ρ dans la régression de ε − ln L sur (1, ρ, ℓ, Π). C'est la part de L observée moins la part prédite
par les seuls facteurs d'Euler (coefficient de ρ pour −ε). Freedman–Lane, unilatéral (c > 0) et bilatéral.
EXPLIQUÉE si |c| ≤ 0,10 ; SUR-PRÉDITE si c < −0,10 et p bilatéral ≤ 0,01 ; NON EXPLIQUÉE si c ≥ 0,25 et p ≤ 0,01 ;
PARTIELLE si 0,10 < c < 0,25 et p ≤ 0,01 ; INDÉCISE sinon.
Rapportés : part de L observée, part prédite par ε, fraction expliquée 1 − c/(part de L), part de Sha « prédite »
= 1 − part prédite − part de torsion.
Portée : EXPLIQUÉE veut seulement dire que la face L du prisme est, à 0,10 près, celle des facteurs d'Euler aux places de
mauvaise réduction : elle serait alors déjà prévue par le facteur arithmétique des heuristiques de Watkins. Rien sur Sha.

## 9. Descriptifs (sans verdict)

D1 par type, hits et témoins : nombre de courbes, part avec T multiple de 8, ρ moyen, partage si au moins 30 courbes.
D2 P2 sur les témoins (part de Sha) ; P2 sur les hits pour les parts de L et de torsion.
D3 hits contre témoins : écarts des partages, global et à type fixé ; ensembles appariés de V60 restreints aux témoins du même
type que le hit : Δγ (Freedman–Lane dans les ensembles) s'il y a au moins 30 ensembles.
D4 niveaux anciens (N ≤ 10^5) : partage global (avec ℓ et avec ln aire), partage à type fixé si au moins 2 types d'au moins 30
courbes, composition en types (anciens contre neufs), P3 aux niveaux anciens ; partage avec ln aire aux niveaux neufs.
D5 variantes de P3 : coefficient libre de ε (−ln L sur ρ, ℓ, Π, ε) ; P3 sur les témoins ; P3 à type fixé ; part de L nette de
ε_{2,3} seulement.
D7 torsion : loi de T ; crit8 contre « T multiple de 8 » (tableau croisé, hits et témoins) ; part des places impaires divisant c
qui sont déployées quand T est multiple de 8.

## 10. Contrôles (bloquants : un échec arrête tout, sans verdict)

C_id : somme des trois parts = 1 à 10^-9 (H1 et W1, global et à type fixé).
C-type : matrice des degrés symétrique, diagonale de 1 ; la courbe de Frey a exactement trois voisines de degré 2 (2-torsion complète).
C-eps : a_p = ±1 à toutes les places de N.

## 11. Paris de Claude (avant calcul)

P1-H : SURVIT 40 %, INDÉCISE 35 %, TUÉE 25 %. Raison : T varie peu à type fixé, donc la part de torsion devrait tomber près de 0
à type fixé, ce qui met D près de 0,10.
P1-W : SURVIT 40 %.
P2 : HOMOGÈNE 35 %, HÉTÉROGÈNE 35 %, INDÉCIS 30 %.
P3 : EXPLIQUÉE 40 %, PARTIELLE 35 %, NON EXPLIQUÉE 10 %, autre 15 %.
D7 : crit8 coïncide avec « T multiple de 8 » sur toutes les courbes : 90 %.

## 12. Réplication et publication

Le plan scellé est publié dans l'atlas (en cours) avant le calcul. Après le calcul, la table de H1 et de W1 (a, b, c, N, tordu,
type, ρ, ℓ, Π, ln S, ln L, 2 ln T, ε) est donnée à un modèle externe pour refaire P1, P2 et P3 avec le même Freedman–Lane.
Concordance : coefficients à 10^-6 ; p du même côté des seuils 0,01 et 0,05.

## 13. Procédure

Code : code/v62/v62_stats.py (sha256 f645a5d0f6d196c30df3d821ee410f5bc71416e874030d28e39738ffe84b6d00). Ses fonctions de lecture,
de régression, de Freedman–Lane et d'appariement sont copiées telles quelles de code/v60/v60_stats.py
(d158dbe580c2cac3b1693daab9bb5db694b9627c2f845f1610f1ce9f095e3fa5), pour que H1, W1 et les ensembles appariés soient ceux de V60.
Lancement : v62_stats.py plan v60_neuf.json v60_ancien.json code/v62/ → v62_sortie_plan.txt, v62_resultats_plan.json.
Fiche : resultats/V62_le_prisme_2026-12-12.md ; JOURNAL (paragraphe suivant) ; Mac ; atlas (verdict).
