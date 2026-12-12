# PREREG V39 — recompte des trois kill-tests collés par Julien à 17:57:08 (10 déc. 2026)

Rédigé par Claude de 18:05 à 18:08 (Paris), scellé par empreinte sha256 et copié sur le Mac AVANT tout calcul. Aucun chiffre du texte n'a été recalculé avant ce scellé ; seuls sont connus d'avance les recomptes antérieurs (V34, V35, V38) cités ci-dessous.

Source : `journal/julien_1757_trois_kill_tests_2026-12-10.txt` (sha256 `b12cf7ac198b35a5332db7478d403a9ffe3c29bd063c0a159257a529e14f00d9`). Texte d'un autre assistant collé par Julien. Consigne du coordinateur : « Gèle le texte, recompte les trois (surtout le modèle nul et le Binder), puis reporte les verdicts dans la v0.1. »

## 0. Données et définitions (celles de V34, V35, V38)

- Coquilles $[c_0, c_1]$, bornes incluses : [300, 400], [600, 800], [1200, 1600], [2400, 3200], [4500, 6000], [7500, 10000]. Triplets réels : $1 \le a \le \lfloor (c-1)/2 \rfloor$, $\mathrm{pgcd}(a, c) = 1$, $b = c - a$.
- Extension hors échantillon, fixée ici avant calcul (KT2 et KT3 seulement) : [15000, 20000].
- $X_1 = -\ln(abc)$, $X_2 = \ln(abc/\mathrm{rad}(abc))$, poids $\exp(h_g X_1 + h_b X_2)$ ; $u = \ln \mathrm{rad}(abc)/\ln c$, $v_g = \ln(abc)/\ln c$, $e_b = X_2/\ln c$. Hit : $\mathrm{rad}(abc) < c$ (calcul entier). Équilibre (Éq.) : les autres ($u \ge 1$). Complet (Comp.) : tous.
- Points nommés $(h_g, h_b)$ : gaz (0 ; 0), HDL (1,8 ; 0,2), LDL (0,2 ; 1,8), cristal HDL (2,2 ; 1,4).
- NTE : part des nœuds de la grille $53 \times 53$ de $[0 ; 2{,}6]^2$ (`np.linspace(0, 2.6, 53)`) où $\mathrm{Cov}(v_g, e_b) > 0$ (définition V35). Les poids se factorisent, $\exp(h_g X_1)\exp(h_b X_2)$ : sommes par produit matriciel, moments centrés sur les moyennes globales de l'échantillon.
- $N_{\mathrm{eff}} = (\sum w)^2 / \sum w^2$.

## 1. KT1 — modèle nul sans $a + b = c$

Coquille [1200, 1600]. Chaque échantillon nul a la taille du réel ($N = 170\,383$ attendu, connu par V35).

Trois lectures, 20 graines chacune (`numpy.random.default_rng(graine)`) :
- **N0 (lecture du texte)** : $c$ uniforme sur les entiers de $[c_0, c_1]$ ; $a$ uniforme sur $[1, \lfloor (c-1)/2 \rfloor]$ ; $b$ uniforme sur $[\lfloor c/2 \rfloor + 1, c - 1]$ ; aucune condition de pgcd. $\mathrm{rad}(abc)$ exact avec facteurs communs. Graines 0 à 19.
- **N1 (copremier)** : comme N0, puis $(a, b)$ retirés jusqu'à ce que $a, b, c$ soient deux à deux premiers entre eux ($c$ gardé). Graines 100 à 119.
- **N2 (mêmes $c$, copremier)** : pour chaque triplet réel on garde son $c$ et on retire $(a, b)$ comme dans N1. Seule différence avec le réel : $b$ n'est plus $c - a$. Graines 200 à 219.

Observables (réel et chaque échantillon) : NTE Comp. et Éq. ; moyennes $(\langle v_g \rangle, \langle e_b \rangle, \langle u \rangle)$ aux quatre points nommés, Comp. (lecture du texte : $N = 170\,383$) et Éq. ; nombre de hits et $\min u$ ; profil du mur : nombres de triplets avec $u < 1{,}0$ ; $1{,}1$ ; $1{,}2$ ; $1{,}3$ ; $1{,}5$ ; part de la grille où $\langle u \rangle < 1$ (Comp.).

Extension (témoin de robustesse, fixée ici) : N2 sur les six coquilles, graines 300 à 304, NTE Comp. et Éq.

Tolérances de reproduction. Colonne réelle : moyennes à $\pm 0{,}001$, hits 6 et $\min u = 0{,}8061$ exacts, NTE Comp. égal à 91,3 % (V35) et texte 91,1 % compatible s'il est à 0,5 point près. Colonne nulle du texte : compatible avec une lecture si chaque valeur est dans [moyenne $\pm$ 3 écarts-types] des 20 graines (égalité exacte si l'écart-type est nul).

Verdicts (règles fixées d'avance) :
- **V1a « la NTE n'est pas propre à $a + b = c$ »** : CONFIRMÉE si NTE(N2) $\ge$ NTE(réel) $- 2$ points, en Comp. et en Éq., sur au moins 18 graines sur 20 ; RÉFUTÉE si NTE(N2) $\le$ NTE(réel) $- 10$ points sur au moins 18 graines ; sinon INDÉCISE. Même règle répétée par coquille sur l'extension (5 graines, au moins 4 sur 5).
- **V1b « le mur $u = 1$ est propre à abc à cette échelle »** : SURVIT si le nombre réel de hits est strictement inférieur au minimum des 20 graines de N2 ; INDISTINGUABLE s'il est dans [min, max] ; INVERSE s'il est au-dessus du max. Même règle, à titre descriptif, pour les seuils 1,1 ; 1,2 ; 1,3 ; 1,5. La phrase du texte « asymptotiquement $u \ge 1$ » est la conjecture abc (non démontrée) : elle n'est pas testée ici.
- **V1c « les quatre régimes ne viennent pas de $a + b = c$ »** : on compare la part de grille où $\langle u \rangle < 1$ (Comp.). Si N2 la dépasse de plus de 10 points, les sommets cristallins ne sont sur le mur qu'avec l'addition : lecture du texte PARTIELLEMENT TUÉE ; sinon, lecture du texte TENUE.

## 2. KT2 — Binder sur la crête $h_b = 1{,}8$

Ensemble principal : Éq. (lecture du texte) ; secondaire : Comp. Sept coquilles (six + extension).

Balayage $h_g = 1{,}00 ; 1{,}01 ; \dots ; 2{,}60$ (161 valeurs). $h_g^* = \arg\max \mathrm{Var}(v_g)$ sur ce pas, et aussi sur le sous-pas 0,1 (pour comparer au texte). En $h_g^*$ : $\mathrm{Var}(v_g)$, $U_4 = 1 - \langle \Delta v^4 \rangle / (3 \langle \Delta v^2 \rangle^2)$, parts pondérées $P(v_g < 2{,}2)$, $P(2{,}3 \le v_g \le 2{,}5)$ (vallée), $P(v_g > 2{,}6)$, $N_{\mathrm{eff}}$. Moments calculés autour de 2,5.

Témoins :
- **T (trapèze idéal)** : densité $\propto \exp(L[(1 - h_g)v + (h_b - 1)e])$ sur $\mathcal{T} = \{2 \le v \le 3, 0 \le e \le v - 1\}$, $L = \langle \ln c \rangle$ de l'ensemble Éq. de la coquille ; quadrature de Gauss–Legendre par morceaux en $v$ (coupures 2,2 ; 2,3 ; 2,5 ; 2,6 ; 40 nœuds par morceau), 120 nœuds en $e$ ; même balayage, mêmes observables. Attendu par le calcul à la main (à vérifier) : sur la diagonale $h_g = h_b$ la marginale en $v$ est uniforme sur [2, 3] à des termes $e^{-L(h_b - 1)}$ près, donc $h_g^* \approx 1{,}80$, $\mathrm{Var} \approx 1/12$, $U_4 \approx 0{,}40$, vallée $\approx 0{,}20$, sans bimodalité.
- **N (nul)** : N2 restreint à $u \ge 1$, graines 300 à 304, six coquilles ; même balayage ; moyennes et écarts-types sur les graines.
- **H (triplets lourds)** : en $h_g^*$, retrait des 1, 3 et 10 triplets les plus lourds, $U_4$ et vallée recalculés au même $h_g^*$.

Tolérances de reproduction (au pas 0,1, quatre coquilles du texte) : $h_g^*$ identique ; Var $\pm 0{,}0005$ ; $U_4 \pm 0{,}002$ ; parts $\pm 0{,}2$ point ; $N_{\mathrm{eff}} \pm 0{,}2$.

Verdict « transition du 1er ordre » (pas 0,01, Éq.) :
- SURVIT si (a) Spearman($L$, vallée*) $\le -0{,}8$ sur les sept coquilles ; (b) vallée* $\le 0{,}10$ sur les deux plus grandes ; (c) Spearman($L$, $U_4^*$) $\ge +0{,}8$ ; (d) $N_{\mathrm{eff}}^* \ge 20$ partout ; (e) sans les 3 plus lourds, vallée $\le 0{,}12$ sur les deux plus grandes.
- TUÉE si (a) ou (b) échoue. Sinon (a et b tiennent, c, d ou e échoue) : FRAGILE.
- « Propre à abc » seulement si elle SURVIT et que le témoin N ne remplit pas (a) et (b) sur les six coquilles (moyennes des graines ; Spearman sur six).
- Si sur toutes les coquilles $|U_4^* - U_4^{T}| \le 0{,}03$ et $|$vallée* $-$ vallée$^T| \le 0{,}03$ : « compatible avec l'arête de coexistence dégénérée du modèle (uniforme le long du mur) ».

## 3. KT3 — $R(1, 1)$ sans les triplets sans facteur carré

Formule de V34 : $R = 2sD/(\det g)^2$, $s = -1/4$ (calibrée par trois contrôles), cumulants de $(X_1, X_2)$ en $(h_g, h_b) = (1, 1)$, où le poids vaut $1/\mathrm{rad}(abc)$. Ensembles Éq. et Comp. ; avec et sans les triplets à $e_b = 0$ ($\mathrm{rad}(abc) = abc$, test entier). Sept coquilles.

Tolérance : $\pm 0{,}0001$ sur les trois valeurs du texte (Éq. = Table 3 de la v0.1) et sur ses trois valeurs « sans $e_b = 0$ ».

Verdict « $R(1,1)$ converge vers $10472/105625 \approx 0{,}0991$ » : TUÉ (aux échelles mesurées) si Spearman($L$, $|R - 0{,}0991|$) $\ge +0{,}6$ sur les sept coquilles et $|R - 0{,}0991| > 0{,}03$ sur la plus grande (Éq.). La v0.1 ne prétend pas cette convergence (Table 3 : 0,090 à 0,163) ; le verdict ne fait que l'écrire.

## 4. Paris de Claude (avant calcul)

- P1 : colonne réelle de KT1 reproduite aux tolérances ; NTE Comp. 91,3 %.
- P2 : N0 donne une NTE Comp. $\ge$ 99 % sur au moins 18 graines sur 20 (texte : 100 %).
- P3 : N2 donne une NTE Comp. $\ge$ 95 % sur au moins 18 graines (V1a CONFIRMÉE).
- P4 : hits : moyenne N0 $\ge 15$ (texte : 30) ; le réel (6) est dans [min, max] de N2 (V1b INDISTINGUABLE à cette échelle).
- P5 : KT2 TUÉE : la vallée* ne descend pas de façon monotone sur les sept coquilles (Spearman $> -0{,}8$) et $U_4^* < 0{,}60$ partout.
- P6 : témoin T : $h_g^* = 1{,}80 \pm 0{,}02$, $U_4^* = 0{,}40 \pm 0{,}02$, vallée $0{,}20 \pm 0{,}01$ sur toutes les coquilles.
- P7 : KT3 : six valeurs reproduites à $\pm 0{,}0001$ ; sur [15000, 20000], $R(1,1)$ Éq. reste dans [0,08 ; 0,20].

## 5. Ce qui ira dans la v0.1

Les verdicts, avec leurs étiquettes, iront aux § 4.1 (NTE), § 3.2 (bimodalité et coexistence), § 5.3 (courbure), au résumé et à la table de démarcation (§ 9), dans une version 0.1.1 ; la v0.1 et ses empreintes restent intactes. Tout écart de méthode découvert pendant le calcul sera écrit dans un AMENDEMENT_V39.md avant d'être appliqué.

Fichiers prévus : `code/v39/v39_kill_tests.py`, `v39_sortie.txt`, `v39_resultats.json`, `v39_heures.txt`, `SHA256SUMS_V39.txt` ; fiche `resultats/V39_trois_kill_tests_2026-12-10.md`.
