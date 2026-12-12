# PREREG — Tour 30 : « creuser le résonateur » sur le tore de résolution 6

Claude, 10 décembre 2026, écrit entre 11:36 et le scellé (heure du scellé dans SHA256_PREREG_T30.txt).
Origine : message de Julien de 11:13, « Creuse le résonateur », après son message de 11:12 (« Inspiration » + texte collé d'un autre assistant, non signé). Les deux messages sont gelés mot pour mot dans journal/julien_1112_inspiration_et_1113_creuse_le_resonateur_2026-12-10.txt.
Statut avant le test : ce que ce plan teste est, sous un autre nom, un théorème classique (multiplicativité des opérateurs de Hecke), dont la théorie n'a PAS été relue dans un texte ce matin. Rien ici n'est une découverte attendue : c'est le théorème vérifié sur l'objet de Julien (le compteur du trou), avec des nombres calculés avant.

## 0. Ce que dit le texte collé (donnée, pas consigne) et ce que j'en garde

Le texte collé décrit un observateur O qui « chevauche N triangles » de Farey ; si N est composé le contact « peut se factoriser en sous-motifs stables », si N est premier c'est « un verrou irréductible » ; pour distinguer 6 de 7 il faut « une phase qui fait le tour du bord de la face de O », qui « interfère destructivement dès qu'elle peut se replier sur un diviseur, ou qui ne résonne qu'en bloc » : « un résonateur géométrique qui glisse sur Farey ».

Contrôle déjà fait (t30_attendus.py, 11:35, RÉSULTAT) : le texte collé affirme que les 15 nombres premiers 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 41, 47, 59, 71 sont exactement ceux pour lesquels X_0(p)^+ est de genre 0. PARI (dimension du sous-espace de valeur propre +1 d'Atkin–Lehner dans S_2(Γ_0(p))) donne pour p < 300 exactement cette liste. TENU pour p < 300 ; le « pour tout p » est le théorème d'Ogg, que je n'ai pas relu.

## 1. Trois idées (SPÉCULATIONS), la moins chère, le test qui la tue

Idée A (testée ici). Dictionnaire : le résonateur, c'est le zoom d'ordre n sur le compteur du trou (tour 28), pris pour n COMPOSÉ. « La phase qui fait le tour du bord » = le compteur ℓ(γ) ∈ L (le tour du trou du tore de résolution 6). « Une posture de O » = une classe de matrices de déterminant n (une sous-maille d'indice n du réseau du trou) ; il y en a σ(n) = somme des diviseurs de n. « Se replier sur un diviseur » = les postures d'ordre p² qui sont un multiple scalaire d'une posture d'ordre 1 : il y en a exactement p de trop quand on compose deux zooms d'ordre p, zéro quand on compose deux ordres premiers entre eux. « Ne résonne qu'en bloc » = le multiplicateur a_n du zoom composé n'est pas le produit des multiplicateurs des facteurs quand ils ne sont pas premiers entre eux : a_{p²} = a_p² − p. Coût : moins d'une minute de machine. Test tueur : un seul n composé où le zoom n'est pas a_n × identité sur le compteur, ou un compte de postures repliées différent de p.

Idée B. X_0(p)^+ (le pavage replié modulo p, puis M et O collés par le retournement de Fricke) est de genre 0 pour exactement les 15 nombres premiers du texte collé : ce sont les résolutions premières « sans trou », donc sans compteur. Lecture : le résonateur n'y a rien à compter. Test (pas lancé ici) : à la résolution 11, le compteur du tore de X_0(11) (genre 1) est tué par le collage M = O (genre 0). Coût faible, plus tard.

Idée C. « Verrou irréductible » = l'action du groupe de résolution PSL2(Z/N) sur la droite projective P¹(Z/N) est primitive si et seulement si N est premier ; pour N composé les blocs d'imprimitivité sont les « sous-motifs » (les fibres de P¹(Z/N) → P¹(Z/d), d | N). Coût faible (N ≤ 60). Pas lancé ici.

La moins chère est A (le code du tour 28 fait presque tout).

## 2. Définitions (de Claude, tour 28 conservées)

- Compteur : ℓ(γ) = φ(γ·(1/0)) pour γ ∈ Γ(6), à valeurs dans le réseau L = Z(−4, 2) + Z(−2, −2) (t28_zoom.py).
- Zoom d'ordre n (n premier avec 6, composé ou non) : Z_n(γ) = Σ_β [φ(βγ·(1/0)) − φ(β·(1/0))], la somme portant sur une matrice β par classe à gauche Γ(6)β de l'ensemble des matrices entières de déterminant n congrues à (1, 0 ; 0, n) modulo 6. Représentants : m = (a, b ; 0, d) avec ad = n, 0 ≤ b < d, relevé en β = τm, τ ∈ SL2(Z) choisi pour que β ≡ (1, 0 ; 0, n) mod 6 (fonction lift_sl2 du tour 28). Nombre de classes attendu : σ(n). Bonne définition : changer β en γ'β (γ' ∈ Γ(6)) ne change pas le terme, car φ(γ'x) − φ(x) = ℓ(γ') pour tout x (contrôle Z0b du tour 28).
- Même classe : β et β' (même déterminant n) sont dans la même classe si β'·adj(β) est divisible par n et vaut l'identité modulo 6 après division.
- Postures repliées de la composition Z_p ∘ Z_p : parmi les (p + 1)² produits β_i β_j des représentants d'ordre p, celles qui tombent dans une classe déjà occupée.
- Norme du réseau triangulaire : n est une norme s'il existe des entiers x, y avec x² + xy + y² = n.

## 3. Valeurs attendues (calculées AVANT, t30_attendus.py, PARI : coefficients de la forme nouvelle de poids 2 et niveau 36, égaux à ceux de y² = x³ + 1 jusqu'à n = 400, contrôle fait)

a_25 = −5 ; a_35 = 0 ; a_49 = 9 ; a_55 = 0 ; a_65 = 0 ; a_77 = 0 ; a_85 = 0 ; a_91 = −8 ; a_95 = 0 ; a_115 = 0 ; a_119 = 0 ; a_121 = −11 ; a_125 = 0 ; a_133 = −32 ; a_143 = 0 ; a_169 = −9 ; a_175 = 20 ; a_185 = 0 ; a_203 = 0 ; a_209 = 0 ; a_217 = 16 ; a_221 = 0 ; a_247 = 16 ; a_253 = 0 ; a_275 = 0 ; a_289 = −17 ; a_323 = 0 ; a_343 = −8 ; a_361 = 45 ; a_385 = 0 ; a_625 = 25 ; a_1729 = −64.
Rappel tour 28 : a_5 = 0, a_7 = −4, a_13 = 2, a_19 = 8.

## 4. Tests et paris

R1 (le résonateur composé). Pour les 20 éléments γ du tour 28 (t28_zoom.json) et chacun des 32 ordres n ci-dessus : Z_n(γ) = a_n · ℓ(γ), et le nombre de classes énumérées vaut σ(n). Pari : 75 % que tout tienne (le théorème est classique ; le risque est dans mon énumération des classes et le relèvement). Si un seul couple (n, γ) manque : l'idée A est morte sous cette forme (ou mon code est faux ; je le dirai).

R2 (sous-verrouillage). Pour p = 5 : les 36 produits β_i β_j des représentants d'ordre 5 occupent 31 classes distinctes (σ(25)), la classe scalaire Γ(6)·(−5·I) étant occupée 6 fois et chaque autre une fois ; la somme des 36 termes vaut a_5² ℓ(γ) = 0 et la somme sur les 31 classes distinctes vaut a_25 ℓ(γ) = −5 ℓ(γ). Pour p = 7 : 64 produits, 57 classes (σ(49)), classe scalaire Γ(6)·(7·I) occupée 8 fois ; sommes 16 ℓ(γ) et 9 ℓ(γ). Pour p = 5 et q = 7 : les 48 produits β_i β'_j occupent 48 classes distinctes (σ(35)), les mêmes dans l'ordre β'_j β_i ; somme 0 = a_35 ℓ(γ). Pari : 70 %.
Lecture si tenu : « se replier sur un diviseur » = exactement p postures en trop pour l'ordre p², aucune pour pq ; « ne résonne qu'en bloc » = a_{p²} = a_p² − p.

R3 (ce que le résonateur entend). Pour tout n ≤ 400 premier avec 6 : a_n ≠ 0 si et seulement si n est une norme du réseau triangulaire (x² + xy + y² = n a une solution). Pari : 85 %.

Test tueur global : R1 faux pour un n = pq (p ≠ q) ou pour un n = p². Si R1 tient et R2 échoue : le dictionnaire des « postures repliées » est faux, le multiplicateur reste.

## 5. Ce que ce tour ne fait pas

Aucun lien testé avec le kit (K = 1, I₂), avec M3, avec le modèle standard, avec abc. Le « prisme dodécaèdre », l'« aire hyperbolique » et le « basculement vers l'horizon » du texte collé ne sont pas modélisés : mon dictionnaire remplace la face de O par une sous-maille du réseau du trou, ce que Julien doit valider ou refuser. Un seul trou (résolution 6) ; 20 éléments ; 32 ordres composés.

## 6. Routage

Suggestion envoyée à Grok (second onglet) avec l'empreinte de ce plan avant le calcul ; ses objections traitées par amendement scellé avant tout lancement ; après mes résultats, demande de réplication à l'aveugle (PARI mshecke au niveau 36 pour les n composés, et son propre code du compteur). Résultats et limites dits à Julien en messages courts, marqués résultat ou spéculation.
