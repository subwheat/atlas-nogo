# PREREG V58 : la face cachée de l'aire (où un hit stocke-t-il son surplus ?)

Écrit par Claude le 12 déc. 2026, avant tout calcul de V58. Heures de Paris. Le scellé (sha256 de ce fichier) est noté dans
SHA256_PREREG_V58.txt, puis le fichier est copié et vérifié sur le Mac avant le premier calcul.

## 0. Origine (textes gelés : journal/papierC_V58_demande_julien_0730_0733_et_note_coordinateur_2026-12-12.txt, sha256 d3f7fac4…40a5)

- Julien, 07:30:44 : « si il y avait une aire cachée sur une dark side (géométrie de dimension 0) sur le modèle de l'énergie
  libre potentielle (stock) ».
- Julien, 07:33:14 : « à quel premier est stocké le surplus d'un hit ? Est-ce toujours au même endroit (en 2, en 3, aux
  premiers de c), ou est-ce dispersé ? »
- Prédiction de Julien, mot pour mot (SPÉCULATION) : « mon intuitition c'est que l'état critique du réservoir est atteint
  façon compte à rebours à partir du premier 3... puis une singularité harmonique génère le symmétrique pair 2 et enfin
  l'explosion unitaire 1 qui "explose" en pavage de farey »
- Note du coordinateur (07:33:21) : décomposer ln ∏c_p (et la part p-adique de Sha et de T) place par place, hits contre
  témoins à N égal et à aire égale (leçon de V49).

## 1. Cadre (rappel, pas un résultat de V58)

BSD au rang 0 : L(E, 1) = Ω·Sha·∏c_p / T². V43 (exploratoire, 10 déc.) : à conducteur égal, la période des hits est bien plus
petite (ln Ω −1,77) et les nombres de Tamagawa en rattrapent la plus grande part (ln ∏c_p +1,28). c_p = nombre de composantes
du groupe des composantes de la fibre spéciale en p : un groupe fini, une « géométrie de dimension 0 ». V58 demande où, place
par place, ce stock est rangé.

Pourquoi P1 est à N égal sans correction d'aire : le surplus de ln ∏c_p est précisément ce qui paie la petite aire ; le
corriger de l'aire l'efface en grande partie par construction. P1 localise donc ce paiement. P2 (leçon de V49) demande s'il
reste un stock en plus de ce que l'aire impose.

## 2. Données

- Hits : catalogue V40 (code/v40/v40_catalogue_hits_c1e6.txt, 1 269 triplets, sha256 000461715d48182f…92df). Courbe de Frey
  = règle de V43 (v43_sha.py, fonction courbe : y² = x(x − a)(x + b) ou son tordu par −1, le plus petit conducteur, modèle
  minimal). Gardés : semi-stables (N sans facteur carré) et N ≤ 100 000 (V43 : 511). Tous les hits gardés entrent (pas un
  par classe ; un par classe en secondaire S4).
- Témoins : pour chaque N de hit gardé, N_t = N si N est pair, 2N sinon. Tous les triplets a′ < b′, a′ + b′ = c′, pgcd 1,
  rad(a′b′c′) = N_t et c′ < N_t (donc q′ < 1 : des non-hits), énumérés exactement par les nombres N_t-friables. Gardés :
  courbe de Frey (même règle) semi-stable de conducteur exactement N. Exclus : ceux dont la courbe est dans la classe
  d'isogénie d'un hit gardé (modèles minimaux des classes ellisomat des hits).
- Strate = un N avec au moins un hit gardé et au moins un témoin. Les hits sans témoin sont comptés et sortent des tests.
- Si moins de 30 hits sont dans des strates : P1 et P2 NON CONCLUANTS.

## 3. Mesures (PARI 2.19.1 par cypari2, /tmp/venv_pari)

Par courbe E (modèle minimal) et par place p | N : n_p (type I_n, n = code de Kodaira − 4), c_p (ellglobalred), a_p
(+1 déployée, −1 non déployée). aire = E.area (aire du réseau des périodes de la courbe elle-même). T = |E(Q)_tors|
(elltors). w = ellrootno ; si w = +1, L = lfun(E, 1) ; rang 0 si L > 10⁻⁶, et alors S = L/ellbsd(E) (règle de V43 ;
S doit être un carré entier à 10⁻³ près, sinon courbe écartée de S1 et comptée).

Catégories des places, fixées par le triplet du hit : K2 = {2}, K3 = {3}, Kc = {p ≥ 5 : p | c}, Kab = {p ≥ 5 : p | ab}.

## 4. Surplus place par place

Pour un hit h de strate N et ses témoins W(N) : Δ_p(h) = ln c_p(h) − moyenne sur W(N) de ln c_p (même place p).
Δ_K(h) = somme des Δ_p(h) sur les places de K (catégories du hit). M_K = moyenne des Δ_K(h) sur les hits des strates.
M = M_2 + M_3 + M_c + M_ab = surplus moyen de ln ∏c_p.

## 5. P1 (PRINCIPAL 1) : le pari de Julien, traduit par Claude (traduction à valider par Julien)

« Le surplus est stocké d'abord en 3, puis en 2 » : M_3 > M_2 > max(M_c, M_ab).
Incertitude : bootstrap des strates (tirage avec remise des N, chaque N tiré apporte tous ses hits ; 20 000 tirages, graine
20261212) ; p_boot = part des tirages où M_3 − M_2 ≤ 0.
- SURVIT : M_3 > M_2 > max(M_c, M_ab) et p_boot ≤ 0,01.
- TUÉE : 3 n'est pas en tête (M_3 ≤ max(M_2, M_c, M_ab)).
- INDÉCISE : 3 en tête, mais 2 n'est pas deuxième, ou p_boot > 0,01.
La dernière étape de la phrase (« l'explosion unitaire 1 [...] en pavage de farey ») n'a pas d'observable fixé ici : non testée.

## 6. P2 (PRINCIPAL 2, test tueur de « il y a plus de stock que l'aire n'en demande »)

y = ln ∏c_p. Résidu d'un hit : r(h) = [y(h) − moyenne W(N) de y] − β·[ln aire(h) − moyenne W(N) de ln aire], β = pente des
moindres carrés de y sur ln aire, effets fixes de strate, ajustée sur les seuls témoins (strates à ≥ 2 témoins). R = moyenne
des r(h). Nul : permutation des étiquettes hit/témoin dans chaque strate (nombre de hits gardé), β réajustée à chaque tirage,
20 000 tirages, graine 20261212, p unilatéral = (1 + #{R* ≥ R})/(1 + 20 000).
- SURVIT (stock en plus à aire égale) : p ≤ 0,01. TUÉE : p > 0,05. INDÉCISE : entre les deux.
- Descriptif (sans verdict) : la même chose par catégorie K, avec pour chaque hit les valeurs des témoins aux places de K(h)
  et une pente β_K commune ; « stocké à aire égale en K » seulement si p ≤ 0,0025 (Bonferroni sur 4).
- Recouvrement déclaré : nombre de témoins dont ln aire est sous la médiane des hits.

## 7. Q2 : toujours au même endroit, ou dispersé ? (descriptif à règle fixée)

Pour chaque hit avec Δ⁺(h) = somme des max(Δ_p(h), 0) > 0 : place de tête p*(h) = argmax de Δ_p (à égalité, le plus petit
p), sa catégorie, et sa part π*(h) = max(Δ_p*, 0)/Δ⁺(h).
« Toujours au même endroit » si une catégorie est en tête pour ≥ 80 % de ces hits ; « dispersé » si aucune n'atteint 50 % ;
sinon « préférence pour K ». Médiane de π* donnée.

## 8. Secondaires (sans verdict ; règles fixées ici)

- S1 (lecture « premier ℓ » : Sha et torsion) : courbes de rang 0. R(E) = S·∏c_p/T². Pour ℓ = 2, 3 et « ℓ ≥ 5 » :
  u_ℓ = v_ℓ(R)·ln ℓ, avec ses trois morceaux (Sha, Tamagawa, −2·torsion). Surplus par ℓ : hit moins moyenne des témoins de
  rang 0 de sa strate. Moyennes et intervalles bootstrap 95 % (strates). Pari J-ℓ : surplus en ℓ = 3 > surplus en ℓ = 2.
- S2 (« compte à rebours ») : P1 refait sur les hits des strates de q ≤ médiane et de q > médiane. Pari J-bis : 3 en tête
  dans la moitié basse, 2 en tête dans la moitié haute.
- S3 (déployée ou non) : part des places de tête déployées (a_p = +1). Attendu par construction si C2 tient : une place non
  déployée a c_p = 2, le minimum de la strate, et ne peut pas porter de surplus positif.
- S4 : P1 avec un hit par classe d'isogénie (le premier dans l'ordre du catalogue).
- S5 : P1 et P2 avec les seuls témoins de q′ < 0,85 (seuil de V43).
- S6 : 2534e (7 + 32 761 = 32 768, Sha = 9 en V43) : tableau place par place, descriptif.

## 9. Contrôles (bloquants sauf mention)

- C0 : sha du catalogue ; 1 269 hits ; 511 gardés (comme V43).
- C1 : calibration : courbe(1, 2400) a N = 210 et S = 4 (V43) ; 11a1 : c_11 = 5, I_5.
- C2 : à chaque place impaire p | N : n_p = 2·v_p(abc), et c_p = n_p si a_p = +1, c_p = 2 si a_p = −1. Doit tenir à 100 %
  (sinon arrêt : lecture fautive de PARI). En p = 2 : n_2 = 2·v_2(abc) − 8 et même règle ; écarts comptés et montrés, non
  bloquant (formule non vérifiée avant ce plan).
- C3 : M = moyenne de ln ∏c_p des hits moins moyenne des moyennes de strate, à 10⁻⁹.
- C4 : S carré entier pour les courbes de rang 0 (sinon écartée de S1, comptée).

## 10. Paris de Claude (avant calcul)

B1 : P1 TUÉE (3 n'est pas en tête). B2 : P2 TUÉE (pas de stock en plus à aire égale : c'est l'ombre de l'aire).
B3 : Q2 « préférence » (ni toujours au même endroit, ni dispersé). B4 : S1, J-ℓ perdu (le surplus en ℓ = 2 dépasse ℓ = 3).
B5 : S2, J-bis perdu.

## 11. Procédure

Code écrit après le scellé (code/v58/v58.py), empreinte notée avant lancement. Essai de fumée sur les hits de c ≤ 20 000,
regardé seulement en oui/non (déclaré). Fiche : resultats/V58_la_face_cachee_de_l_aire_2026-12-12.md ; JOURNAL ; Mac.
