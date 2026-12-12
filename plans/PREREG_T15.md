# PREREG — Papier C, tour 15 : la couture à zoom entier entre les deux hémisphères

Rédigé par Claude le 10 déc. 2026 à 03:16 (Paris), AVANT tout calcul et avant d'écrire le code. Connexion au Mac coupée depuis 03:09 : ce plan est scellé dans les fichiers du projet seulement, Grok n'a pas pu donner d'objections (à demander au retour de la connexion). Écart déclaré à la règle « suggestion, objections, GO ».

## 0. D'où vient ce tour
- Question finale du texte collé par Julien à 02:16 (texte attribué à Gemini) : coupler les hémisphères Sud et Nord « par un zoom entier exact τ_{0,N} = N τ_{0,S} (qui reproduit littéralement le sous-groupe de Kulkarni Γ_0(N) à la couture équatoriale) ».
- Julien, 02:08 : « si tu ne trouves rien après avoir trituré les modèles dans tous les sens repars sur les autres suggetsions de gemini ».
- Mots de Julien visés (01:25, 02:01) : « on autorise bien O à zoommer, pourquoi il ne pourait pas décadrer et faire des rotations ? » ; « chaque passage par le tore crée une montée vers le premier supérieur... le compteur est naturel c'est le trou » ; « ce qui y vit c'est la spirale des premiers » ; « à une fréquence qui est l'inverse de fibonnacci ».
- Question centrale de C : quand deux organisations différentes sont la même règle.

## 1. Statut honnête
TOUT ce tour est un contrôle de théorie classique (formes quadratiques, ordres de ℚ(√5), correspondances de Hecke, théorèmes de Carmichael et de Lagarias cités DE MÉMOIRE, fractions continues). Les prédictions S1, S3(i), S4 sont des dérivations de Claude : un échec tuerait la dérivation ou le code, pas une idée sur la nature. S2 et S5 vérifient deux théorèmes cités de mémoire. Seul S6 est un pari dont je ne connais pas l'issue par un théorème. Rien n'est nouveau ; ne jamais le dire nouveau. Ce que le tour peut apporter : un dictionnaire exact entre « couture à zoom N » et arithmétique des premiers.

## 2. Définitions
- Couture (convention du texte de 02:16, partie C) : même angle physique u des deux côtés ; si le Sud a pour centre τ0 et le Nord N·τ0, le Nord lit la direction N·x là où le Sud lit x. « Zoom N puis décadrage j » : le Nord lit (x + j)/N. Pour N premier, les N + 1 images de x sont N·x et (x + j)/N, j = 0..N−1.
- Direction dorée : fraction continue qui finit par des 1 (équivalente à φ = (1+√5)/2). Départ : x = φ.
- α(N) : rang d'apparition de N dans la suite de Fibonacci (F_1 = F_2 = 1), le plus petit k ≥ 1 avec N | F_k.
- Période d'une direction quadratique : période minimale des chiffres de sa fraction continue. Cycle : cette période à rotation près. Longueur hyperbolique Λ de la période : logarithme du produit des quotients complets sur une période (pour l'or : Λ = ln φ, soit 2 ln φ = 0,9624 de distance par cran dans les unités du labo). Test exact : la matrice produit des [[a,1],[1,0]] de la période a pour trace le nombre de Lucas L_k et pour déterminant (−1)^k ⟺ l'unité de la période est φ^k.
- (5/N) : symbole de Legendre (0 pour N = 5 ; pour N = 2 on pose −1).
- Éventail, pivot, chiffre a : comme au tour 14. Taille exacte d'un éventail de pivot p/q sur la direction x : A = 1/(q²·|x − p/q|) (= ξ + β du tour 14).

## 3. Tests et prédictions
**S1 (dérivation de Claude). La direction d'or à travers la couture, N premier ≤ 200 (46 premiers).**
- (a) Le nombre d'images dorées parmi les N + 1 vaut 1 + (5/N) : 2 si N ≡ ±1 mod 5, 0 si N ≡ ±2 mod 5, 1 si N = 5. Le zoom pur N·φ n'est jamais doré.
- (b) Toute image non dorée a une période d'unité exactement φ^{α(N)} : la couture se referme après α(N) périodes d'or.
- (c) Les images non dorées forment exactement (N − (5/N))/α(N) cycles distincts, chacun atteint par exactement α(N) images.
- (d) Le cycle du zoom pur N·φ contient exactement un chiffre égal à b(N) = le plus grand entier < N√5 de même parité que N ; tous ses autres chiffres sont ≤ N√5/2.
- Conséquence (bilan) : (1 + (5/N)) + [(N − (5/N))/α(N)]·α(N) = N + 1 périodes d'or au total.
- Issue : « CHAÎNE TENUE » si (a), (b), (c), (d) sont vrais pour les 46 premiers ; sinon « FAUSSE » avec la liste.
- Descriptif : N composé ≤ 60, zoom pur : unité φ^{α(N)} et propriété (d) ; tableau période, α(N), somme des chiffres S(N), avance moyenne par cran 2·α(N)·ln φ/S(N).

**S2 (théorème de Carmichael, cité de mémoire). Premiers nés à chaque cran.** Pour k = 1..150 : l'ensemble des premiers p avec α(p) = k est non vide sauf pour k ∈ {1, 2, 6, 12}. Calcul : factorisation complète de F_k. Issue « TENUE » ou « FAUSSE ». Descriptif : le plus petit premier né à chaque cran.

**S3 (statistique des grands éventails à travers la couture).** Sud : centre i, 2 000 directions u_j = 2π(j + 1/2)/2000, 700 crans au plus ; grands éventails du Sud choisis comme au tour 14 (complets, 40 ≤ a ≤ 400, commencés après le 6e cran, pivot p/q et premier bout finis, dénominateurs croissants). Nord : la direction N·x, N ∈ {2, 3, 5, 7}. g = pgcd(q, N).
- (i) (identité + critère de Legendre) le Nord a un éventail de pivot N·p/q (réduit), de taille exacte A' = A·g²/N (écart relatif < 1e-9), pour 100 % des grands éventails du Sud.
- (ii) (attendu par équirépartition, cité de mémoire : Moeckel, Jager–Liardet) la part des grands éventails avec N | q vaut 1/(N + 1) : écart ≤ 4·√(p(1−p)/n), pour chacun des quatre N. Donc un grand éventail est multiplié par N avec probabilité 1/(N+1) et divisé par N avec probabilité N/(N+1).
- Issue : « TENUE » si (i) et (ii) pour les quatre N ; sinon « FAUSSE » avec le détail.

**S4 (abc à travers la couture ; contrôle).** Centre de Frey d'un triplet : τ_E = ω1/ω2 du modèle minimal de y² = x(x − a)(x + b) (PARI), ramené au domaine fondamental. Pour les 21 paires de triplets isogènes du tour 13 : il existe une matrice entière primitive de déterminant d, avec d = le degré d'isogénie trouvé au tour 13 (2, 3, 4, 6 ou 9), qui envoie le centre de l'un sur celui de l'autre à 1e-25 près. Pour 300 paires tirées hors de ces classes (graine 15004) : aucune matrice de déterminant ≤ 9. Issue : « CHAÎNE TENUE » ou « FAUSSE ».

**S5 (théorème de Lagarias, cité de mémoire : densité 2/3).** Parmi les premiers p ≤ 10^6 (hors 2 et 5), la part de ceux dont α(p) est pair est dans [0,660 ; 0,673]. Issue « TENUE » ou « FAUSSE ».

**S6 (PARI : la couture efface l'or).** Pour les premiers N avec 100 < N < 400, cycle du zoom pur N·φ (une période chacun), chiffres mis en commun : fréquence du chiffre 1 dans [0,385 ; 0,445] (Gauss–Kuzmin 0,415) ET longueur hyperbolique moyenne par chiffre, Σ α(N)·ln φ / (nombre total de chiffres), dans [1,10 ; 1,28] (constante de Lévy π²/(12 ln 2) = 1,1866, citée de mémoire). Issue « TENUE » si les deux ; « FAUSSE » sinon.

## 4. Paris de Claude, écrits avant
S1 (a)(b)(c) : 90 % ; S1 (d) : 80 % ; S2 : 95 % ; S3 (i) : 90 %, (ii) : 85 % ; S4 : 90 % ; S5 : 85 % ; S6 : 70 %.

## 5. Lectures proposées si les tests tiennent (SPÉCULATIONS de vocabulaire, à valider par Julien)
- « Deux organisations, la même règle » à travers la couture d'or : le zoom premier N laisse l'or doré pour 1 + (5/N) décadrages : jamais pour N ≡ ±2 mod 5, deux fois pour N ≡ ±1 mod 5.
- « Le compteur c'est le trou » : le nombre de tours d'or avant que la couture de zoom N se referme est α(N).
- « Chaque passage crée une montée vers le premier supérieur » : à chaque cran k naît au moins un premier nouveau (pas le suivant dans l'ordre).
- L'or porte un signe −1 par tour (son unité φ est de norme −1) : la couture de zoom p le referme « en phase » si α(p) est pair. Rapprochement avec la phase π des tours 11 et 12 : VERBAL.
- Conservation : le bilan de S1 (N + 1 périodes d'or redistribuées) rappelle la capacité conservée du papier B : ANALOGIE, rien de plus.

## 6. Ce que ces tests ne peuvent pas dire
Ils ne disent rien d'abc (sauf S4, qui relit le tour 13), rien du modèle standard, rien du kit du papier C. Ils fixent seulement l'arithmétique de la couture.
