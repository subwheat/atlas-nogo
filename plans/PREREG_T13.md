# PREREG — Papier C, tour 13 : « exposant divisible par ℓ ⟺ jumeau au niveau plus petit »

Écrit par Claude le 10 décembre 2026 (Paris), après les objections de Grok (01:57) et AVANT tout calcul sur les 169 triplets.

## 0. Statut (objection 1 de Grok, retenue)

P2, le losange et P1 contrôlent des théorèmes connus (abaissement de niveau de Ribet ; Agashe–Ribet–Stein). Un désaccord
tuerait mon code ou mon énoncé des hypothèses. Il ne tuerait pas la lecture, et un accord ne la prouve pas : la lecture
(« deux organisations différentes sont la même règle » = congruence modulo ℓ entre deux niveaux de Farey replié) reste une
SPÉCULATION de Claude, non réfutable par ce tour. Les seules mesures du tour sont : le mordant de P1, le descriptif (δ, R)
et l'idée 3.

## 1. Données et outils

- Triplets : `papier_A/bundle_v1.0/data/hits_169_frey.csv`, sha256 `7db5b3c821a750d908e8087bc28ddb243da4d45c3b8235aa73dffc4879afec12`.
- Courbe de Frey du triplet : y² = x (x − A)(x + B) avec (A, B) = (A_canon, B_canon) du CSV, modèle minimal global de PARI.
  Conducteur N, discriminant minimal Δ_min : ceux de PARI (étape A : égaux au CSV, 169/169).
- PARI 2.19.1 par cypari2 : `ellap`, `ellisomat`, `msinit(M, 2, 1)`, `mscuspidal`, `mshecke`, `ellmoddegree`.
- Code : `t13_lib.py`, `t13_run.py` (sha256 dans SHA256SUMS_prereg.txt).

## 2. Étape A, faite avant ce plan (aucun résultat de prédiction calculé)

- Classes d'isogénie (`ellisomat`) : les degrés ne contiennent que les premiers 2 (156 courbes) ou 2 et 3 (13 courbes).
  Donc aucune ℓ-isogénie rationnelle pour ℓ ≥ 5 : ρ̄_{E,ℓ} est irréductible pour les 169 courbes et tout ℓ ≥ 5.
- 672 couples (triplet, q) avec q || N (dont 111 avec q = 2).
- Cas positif = (triplet, q, ℓ) avec q || N, ℓ ∈ {5, 7, 11, 13} et ℓ | v_q(Δ_min). Il y en a 74, sur 62 triplets :
  ℓ = 5 : 18 avec q = 2, 20 avec q = 3, 12 avec q = 5 ; ℓ = 7 : 9 avec q = 2, 15 avec q = 3 ; aucun pour ℓ = 11, 13.
- Avec N/q ≤ 2000 : 542 couples, 197 niveaux distincts, 53 cas positifs.

## 3. Ce que j'ai déjà vu (à déclarer)

- Avant ce plan, deux essais de faisabilité de `ellmoddegree` sur des tordues de deux courbes du corpus
  (1 + 48 = 49 et 1 + 80 = 81, modèle non normalisé) : 128 et 128. Ces deux triplets n'ont aucun cas positif.
- Six courbes hors corpus pour mesurer le temps de `ellmoddegree` : 480, 120, 368640, 505152, 214272, 4748800.
- Essai à blanc de P2 sur trois triplets HORS des 169 (243 + 269 = 512 ; 243 + 781 = 1024 ; 3 + 29 = 32) :
  40 tests, 40 accords (jumeaux modulo 5 aux niveaux 807, 538 et 1562, rien ailleurs), espace entier et cuspidal.
- Rien d'autre : aucun a_r, aucun symbole modulaire, aucun degré modulaire d'une courbe du corpus dans sa forme du papier A.

## 4. P2 (contrôle principal)

- Domaine : tous les couples (triplet, q), q || N, avec M = N/q ≤ 2000 (542 couples), et ℓ ∈ {5, 7, 11, 13} (2168 tests).
- Mesure : K = dimension sur F_ℓ du noyau commun des T_r − a_r(E), pour tous les premiers r ≤ 200 ne divisant pas Nℓ,
  sur les symboles modulaires de niveau M, poids 2, signe +. Le sous-espace CUSPIDAL décide (objection 4a) ; l'espace
  entier est calculé aussi et rapporté. Les matrices doivent être sans dénominateur divisible par ℓ (objection 4b).
- Prédiction : K ≥ 1 si et seulement si ℓ | v_q(Δ_min). Seul K ≥ 1 décide ; la valeur de K est rapportée (objection 4d).
- Portée déclarée (objection 3) : r ≤ 200 est sous la borne de Sturm ; K ≥ 1 est un accord jusqu'à 200, pas une preuve.
  Robustesse : tout cas avec K ≥ 1 est recalculé avec r ≤ 500.
- Comptes séparés (objection 2) : q = 2 ; q = ℓ ; q ≡ 1 mod ℓ ; ℓ | N.
- Issues : « CHAÎNE TENUE » si aucun désaccord sur les 2168 tests ; « CHAÎNE CASSÉE » s'il y en a au moins un
  (alors diagnostic : code, hypothèse, ou accident de r ≤ 200).

## 5. Losange (contrôle)

- Les 5 triplets où deux premiers sont abaissables pour le même ℓ : 139 + 2048 = 2187 (ℓ = 7 ; 2, 3) ;
  2048 + 2187 = 4235 (ℓ = 7 ; 2, 3) ; 459 + 3125 = 3584 (ℓ = 5 ; 2, 5) ; 2401 + 9375 = 11776 (ℓ = 5 ; 2, 5) ;
  3159 + 13225 = 16384 (ℓ = 5 ; 2, 3).
- Pour ces triplets, toutes les paires {q1, q2} de premiers avec q1 || N et q2 || N, ℓ ∈ {5, 7}, niveau N/(q1 q2)
  (tous ≤ 2000) : même mesure K. Prédiction : K ≥ 1 si et seulement si q1 ET q2 sont abaissables pour ℓ.

## 6. P1 (contrôle secondaire, les 169 ; mordant = mesure)

- m = `ellmoddegree(E)` pour la courbe du papier A (PARI : degré divisé par le carré de la constante de Manin ; les
  isogénies sont de degré 2 ou 3, donc ord_ℓ(m) ne dépend pas de la courbe de la classe pour ℓ ≥ 5).
- Prédiction : pour chaque cas positif (les 74, sans borne de niveau), ℓ | m.
  Chaîne : Ribet, puis accord de a_q (a_q(g) ≡ ±(1 + q)), puis ℓ | nombre de congruence, puis ord_ℓ égaux pour le degré
  modulaire et l'exposant de congruence quand ℓ² ne divise pas N (cité comme [ARS07, Th. 3.6] dans arXiv 0810.5176 ;
  article d'origine non lu).
- Mordant, pour ℓ = 5 et ℓ = 7 : S_ℓ = triplets ayant un cas positif pour ℓ ; deux strates écrites d'avance :
  N ≤ 2730 (87 courbes) et N > 2730 (82 courbes). Dans la strate s : n_s courbes, d_s avec ℓ | m, k_s dans S_ℓ.
  p_ℓ = produit sur s de C(d_s, k_s)/C(n_s, k_s). Je rapporte aussi la fréquence de ℓ | m chez les courbes hors S_ℓ.
  « Avec mordant » si p_ℓ ≤ 0,01 ; sinon « sans mordant ».

## 7. Descriptif (aucun seuil, aucun verdict)

- δ = ln m / ln N ; R = ln m − 2 h_F − ln N, avec h_F = colonne hF_silverman du CSV.
  Repère (formule de Shimura citée par Watkins, arXiv math/0408126) : deg φ = N c² L(Sym² E, 1) / (2π Ω) pour N sans
  facteur carré, donc R = ln(L(Sym² E, 1)/2π) si c = 1.
- Tables : minimum, médiane, maximum de δ et de R ; les cinq plus grands δ ; corrélations de Spearman (R, q), (R, ln N),
  (δ, q), (δ, σ).
- Pari de Claude, écrit d'avance, sans valeur de critère : |ρ de Spearman (R, q)| < 0,2.

## 8. Idée 3 (exploratoire ; objection 7 : un zéro est probable et apprend peu)

- Paires (i < j) parmi les 169 ; ℓ ∈ {3, 5, 7, 11, 13} ; « congrues » si a_r(E_i) ≡ a_r(E_j) mod ℓ pour tout premier
  r ≤ 1000 ne divisant pas N_i N_j ℓ. Paires isogènes (a_r égaux pour tous ces r) écartées. Pour ℓ = 3, les paires
  touchant une des 13 courbes à 3-isogénie sont comptées à part.
- « Morte » si zéro paire non isogène pour ℓ ≥ 5 (pari de Claude : zéro). Une paire trouvée n'est qu'une candidate
  (pas de borne de Sturm) : elle est revérifiée avec r ≤ 10000.

## 9. Bonus déclaré (après le reste, aucun critère)

- Pour quelques cas positifs de petit niveau, chercher si le jumeau est une courbe elliptique de conducteur N/q
  (équation prise sur LMFDB, conducteur revérifié par PARI) et comparer les a_r jusqu'à 1000 par comptage de points.

## 10. Réplication

- Grok, à l'aveugle, son code (PARI/GP 2.17.2), mêmes définitions : sections 4, 5, 6. Les courbes : (A_canon, B_canon)
  du CSV public ; à défaut la règle « B pair, A ≡ −1 mod 4, {|A|, |B|, |A + B|} = {a, b, c} », qui fixe la courbe
  pour 155 triplets, et la liste des 14 modèles où le terme pair n'est divisible qu'une fois par 2.
