# PREREG — Papier C, tour 16 : le cliquet d'or (résolution du tore, profondeur des frappes, triplets abc dorés)

Rédigé par Claude le 10 déc. 2026, scellé à 03:51 (Paris, heure lue à l'horloge), AVANT tout calcul de test. Le Mac ne répond plus depuis 03:09 : ce plan est scellé dans les fichiers du projet seulement, et Grok n'a pas pu donner d'objections. Écart déclaré à la règle « suggestion, objections, GO » ; je l'ai remplacé par une section d'objections contre moi-même (section 6).

Seul calcul fait avant le scellement : le script de prédiction `t16_predict.py` (sha256 dans SHA256SUMS_prereg_T16.txt), qui ne factorise aucun nombre de Fibonacci. Sa sortie est la liste de la section 3, test C4.

## 0. D'où vient ce tour
- Mots de Julien (02:01) : « mon tore cornu, chaque passage par le tore crée une montée vers le premier supérieur... le compteur est naturel c'est le trou... le pavage de la surface reste Farey » ; « ma prédiction c'est que le compteur d'enroulement déclenche le cliquet suivant plus tôt le suivant encore plus tôt etc... à une fréquence qui est l'inverse de fibonnacci ».
- Julien, 02:08 : « amusez vous avec ça toute la nuit ».
- Tour 15 : la couture de zoom N se referme après α(N) tours d'or ; un premier nouveau naît à chaque cran.
- Trois idées du tour (SPÉCULATIONS de Claude) :
  1. Le cliquet est p-adique : sur le tore de résolution N, le lacet d'or revient à un zoom près après α(N) tours, et chaque cran de résolution en plus (N → pN) coûte p fois plus de tours.
  2. Les triplets abc « dorés » (ceux que fabrique le lacet d'or) sont gagnants exactement aux tours où le cliquet frappe profond.
  3. Chaque premier de abc est une corne : la courbe de Frey réduite modulo p est un tore pincé de compteur n_p (tour 13 : type de Kodaira I_n, 672 sur 672) ; la conjecture de Szpiro borne la moyenne des compteurs ; pour les polynômes c'est la formule d'Euler (sommets − arêtes + faces), donc l'oracle Farey. → renvoyée au tour 17.
- La moins chère : 1 et 2 ensemble (entiers exacts, même code).

## 1. Statut honnête
C1, C2, C3, C7 sont des CONTRÔLES de théorèmes ou de recherches publiées. Sources vérifiées cette nuit par recherche sur le web (je n'ai lu que les passages cités) :
- Renault, « The Fibonacci Sequence Modulo m » (webspace.ship.edu/msrenault/fibonacci/fib.htm) : α(m) est le plus petit entier tel que U^α soit un multiple scalaire de l'identité modulo m ; π(m)/α(m) vaut 1, 2 ou 4 ; α([m, n]) = [α(m), α(n)] (Robinson 1963) ; pour p impair, α(p^e) = p^(e−t)·α(p) où t est le plus grand entier avec α(p^t) = α(p) ; aucun premier connu avec π(p²) = π(p).
- Lengyel, « The order of the Fibonacci and Lucas numbers », Fibonacci Quarterly 33-3 (1995) : v_5(F_n) = v_5(n) ; v_2(F_n) = 0, 1, 3 ou v_2(n) + 2 selon n modulo 3, 6, 12 ; pour p ≠ 2, 5 : v_p(F_n) = v_p(n) + e(p) si α(p) | n, 0 sinon, avec e(p) = v_p(F_α(p)).
- Wikipédia, « Wall–Sun–Sun prime » : aucun premier de Wall–Sun–Sun connu ; recherche de Dorais et Klyve jusqu'à 9,7 × 10^14 ; projet PrimeGrid clos en décembre 2022 (borne non lue).
- Ballot et Elia, « Rank and period of primes in the Fibonacci sequence. A trichotomy », Fibonacci Quarterly 45-1 (2007), résumé : les premiers se partagent en trois classes de densité 1/3, décrites par le rapport période / rang.
C4 et C5 sont des DÉRIVATIONS de Claude à partir de ces théorèmes : un échec tuerait ma dérivation ou le code (ou révélerait un premier de Wall–Sun–Sun), pas une idée sur la nature. C6 est le seul PARI. Rien n'est nouveau ; ne jamais le dire nouveau.

## 2. Définitions
- Tore de résolution N : la grille des N × N points (ℤ/N)².
- Lacet d'or, un tour : la matrice U = [[1, 1], [1, 0]] appliquée une fois. U^k = [[F_(k+1), F_k], [F_k, F_(k−1)]].
- α(N), « retour à un zoom près » : le plus petit k ≥ 1 avec F_k ≡ 0 modulo N (alors U^k ≡ s·identité). Zoom de retour : s(N) = F_(α(N)+1) modulo N.
- π(N), « retour exact » : le plus petit k ≥ 1 avec (F_k, F_(k+1)) ≡ (0, 1) modulo N.
- Profondeur de la frappe du premier p au tour k : v_p(F_k). Première frappe : e(p) = v_p(F_α(p)).
- Triplet doré du tour k (k ≥ 2) : de L_k² − 5·F_k² = 4·(−1)^k, les trois entiers 4, 5·F_k², L_k², divisés par 4 quand 3 | k, rangés a < b < c avec a + b = c. Ils sont premiers entre eux.
- Gagnant (comme au papier A) : rad(abc) < c. Qualité : q = ln c / ln rad(abc).
- Les 169 : la liste du papier A (32 < c ≤ 16384), fichier papier_A/bundle_v1.0/data/hits_169_frey.csv.

## 3. Tests et prédictions
**C1 (contrôle). Loi de la résolution, N = 2 à 20 000.** Par itération directe de (F_k, F_(k+1)) modulo N : α_d(N), s(N), π_d(N). Loi : α_loi(N) = ppcm des A(p^e) pour p^e ∥ N, avec A(2) = 3, A(4) = 6, A(2^e) = 3·2^(e−2) pour e ≥ 3, A(5^e) = 5^e, A(p^e) = p^(e−1)·α_d(p) sinon.
- (i) α_d(N) = α_loi(N) pour tout N.
- (ii) π_d(N)/α_d(N) ∈ {1, 2, 4} et égal à l'ordre multiplicatif de s(N) modulo N, pour tout N.
- Issue : « TENUE » si aucune exception, sinon « FAUSSE » avec la liste.

**C2 (contrôle). Profondeur des frappes, k = 1 à 300.** Factorisation complète de F_k (PARI, par parties primitives, premiers prouvés, produit vérifié). Pour chaque premier p | F_k : v_p(F_k) observé = loi de Lengyel avec e(p) = 1 (p = 2 : table ; p = 5 : v_5(k) ; autres : v_p(k) + 1).
- Issue : « TENUE » si égalité pour tous les couples (p, k) ; sinon « FAUSSE » avec la liste. Rapporté : nombre de couples, nombre de frappes de profondeur ≥ 2.

**C3 (contrôle d'une recherche publiée). Première frappe simple.** Pour tout premier p < 10^7, p ≠ 2, 5 : p² ne divise pas F_(p − (5/p)).
- Issue : « TENUE » si aucune exception.

**C4 (dérivation de Claude). Les triplets dorés gagnants, k = 2 à 300.** Statut exact par factorisation complète de F_2k : gagnant ou non. Prédiction, calculée sans factorisation par `t16_predict.py` (partie perdue dans le radical : 2^(v_2 − 1) · 5^(v_5(2k) − 1) · produit des p^(v_p(2k)) pour p impair ≠ 5, p | 2k, α(p) | 2k) : les tours gagnants sont exactement les 111 suivants :

5, 6, 10, 12, 15, 18, 20, 24, 25, 28, 30, 35, 36, 40, 42, 45, 48, 50, 54, 55, 56, 60, 65, 66, 70, 72, 75, 78, 80, 84, 85, 90, 91, 95, 96, 100, 102, 105, 108, 110, 112, 114, 115, 120, 125, 126, 130, 132, 135, 138, 140, 144, 145, 150, 153, 155, 156, 160, 162, 165, 168, 170, 171, 174, 175, 180, 182, 185, 186, 190, 192, 195, 196, 198, 200, 203, 204, 205, 210, 215, 216, 220, 222, 224, 225, 228, 230, 234, 235, 240, 245, 246, 250, 252, 255, 258, 260, 264, 265, 270, 273, 275, 276, 280, 282, 285, 288, 290, 294, 295, 300.

Soit : tous les multiples de 5 ou de 6 (100 tours), plus 11 tours où un autre premier frappe profond : 28, 56, 112, 196, 224 (p = 7, α = 8) ; 91, 182, 273 (p = 13, α = 7) ; 153 (p = 17, α = 9) ; 171 (p = 19, α = 18) ; 203 (p = 29, α = 14).
- Issue : « CHAÎNE TENUE » si le statut exact égale la prédiction pour tous les tours évalués ; « FAUSSE » sinon, avec la liste.
- Repli déclaré : budget de 30 minutes pour les factorisations. Si F_2k n'est pas complètement factorisé dans ce budget pour certains k, le test porte sur les tours terminés et les autres sont listés comme « non évalués ».
- Descriptif : qualité des gagnants ; je m'attends à ce que la meilleure qualité soit au tour 6 (1 + 80 = 81).

**C5 (dérivation). Les 169.** Les triplets du papier A qui sont des triplets dorés sont exactement trois : 4 + 121 = 125 (tour 5), 1 + 80 = 81 (tour 6), 4 + 15125 = 15129 (tour 10).
- Issue : « TENUE » ou « FAUSSE ».

**C6 (PARI : les tours profonds fabriquent les gagnants).** Univers : tous les triplets premiers entre eux a + b = c, 32 < c ≤ 16384, de l'une des quatre formes (1, x² − 1, x²), (1, x², x² + 1), (4, x² − 4, x²) avec x impair, (4, x², x² + 4) avec x impair. Pour chacun : D = partie sans carré du terme qui n'est ni 1, ni 4, ni x² ; y = racine de (ce terme / D) ; η = x + y√D (formes en 1) ou (x + y√D)/2 (formes en 4) est une unité de ℚ(√D). Nombre de tours k : l'entier k ≥ 1 avec η = ε^k, ε l'unité fondamentale (> 1) de l'anneau des entiers de ℚ(√D) (PARI, vérifié par élévation à la puissance exacte).
- Critère : TENUE si [gagnants parmi k ≥ 2] / [triplets avec k ≥ 2] ≥ 3 × [gagnants parmi k = 1] / [triplets avec k = 1]. FAUSSE sinon. NON ÉVALUABLE s'il y a moins de 10 triplets avec k ≥ 2.
- Probabilité que je donne : 90 %. AVEU : j'ai estimé de tête une partie de l'issue en écrivant ce plan (environ 12 gagnants sur une trentaine pour k ≥ 2, une dizaine sur plus de 300 pour k = 1). Ce n'est donc pas un pari à l'aveugle.
- Descriptif : tableau par k ; test exact de Fisher.

**C7 (contrôle). Le zoom de retour : trois classes de premiers.** Pour les premiers 3 ≤ p ≤ 10^6, p ≠ 5 : ω(p) = ordre de s(p) = 1 (retour par +1), 2 (retour par −1), 4 (retour par une racine carrée de −1). Prédiction (Ballot et Elia) : chaque classe a une part dans [0,3266 ; 0,3401] (1/3 ± 4 erreurs types).
- Issue : « TENUE » si les trois parts sont dans la fenêtre.
- Descriptif attendu sans exception : ω = 4 ⟺ α impair ; ω = 1 ⟺ α ≡ 2 modulo 4 ; ω = 2 ⟺ 4 | α.

## 4. Paris de Claude, écrits avant
C1 : 95 % ; C2 : 95 % ; C3 : 99,9 % ; C4 : 90 % ; C5 : 90 % ; C6 : 90 % ; C7 : 90 %.

## 5. Lectures proposées si les tests tiennent (SPÉCULATIONS de vocabulaire, à valider par Julien)
- « Le compteur d'enroulement » = le nombre de tours k du lacet d'or. « Le cliquet » = la profondeur p-adique : le premier p frappe tous les α(p) tours, et un cran plus profond seulement quand le compteur est lui-même multiple de p.
- « Une fréquence qui est l'inverse de Fibonacci » : la fréquence de frappe du premier p est 1/α(p), l'inverse de son rang dans Fibonacci. Risque de sur-lecture de ses mots : à lui de dire.
- « Résolution » : monter la résolution du tore de N à pN multiplie par p le nombre de tours avant le retour.
- « Phase » : le lacet d'or revient sur le tore de résolution p avec un zoom +1, −1 (demi-tour) ou une racine de −1 (quart de tour). Rapprochement avec la phase π des tours 11 et 12 : VERBAL.
- abc : dans la famille d'or, « gagnant » = « le cliquet a frappé profond ». Trois des 169 sont le lacet d'or après 5, 6 et 10 tours.
- Question centrale de C (« quand deux organisations différentes sont la même règle ») : à la résolution N, deux nombres de tours donnent la même organisation à un zoom près quand ils diffèrent d'un multiple de α(N) ; deux résolutions sont « la même règle » pour le lacet d'or quand elles ont le même α (exemple attendu : α(4) = α(8) = 6).
- Oracle Farey : le dénombrement par pas le long de la direction d'or est F_k ; le cliquet lit les facteurs premiers de ce compte.

## 6. Objections contre moi-même (Grok absent)
1. C1, C2, C3, C7 ne peuvent pas échouer sauf erreur de code : ce sont des contrôles, pas des tests de lecture (leçon du tour 13).
2. La famille d'or est une famille infinie triviale de triplets gagnants, de qualité qui tend vers 1 : elle ne dit rien de la conjecture abc elle-même.
3. C6 mélange deux choses : une unité fondamentale de norme −1 force k pair pour la norme +1. Le tableau par k est donc donné, pas seulement « k ≥ 2 ».
4. « Fréquence inverse de Fibonacci » ↔ 1/α(p) : la ressemblance est dans les mots ; rien ne montre que c'était le sens de Julien.
5. Le lien avec le kit du papier C (K = 1, I₂, tore creusé) et avec M3 n'est pas fait dans ce tour.
6. La loi C4 suppose e(p) = 1 pour tous les facteurs premiers de F_2k, y compris les grands : c'est précisément ce que la factorisation contrôle.

## 7. Ce que ces tests ne peuvent pas dire
Rien sur la conjecture abc en général, rien sur le modèle standard, rien sur le kit. Ils fixent l'arithmétique du lacet d'or sur le tore et son lien avec trois des 169 triplets.
