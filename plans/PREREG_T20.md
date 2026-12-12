# PREREG_T20 — le 12-gone du pupate relu comme polygone de Farey (frises de Conway–Coxeter)

Rédigé par Claude, 2026-12-10, avant tout calcul. Heure de scellement : voir la dernière ligne.
ÉCART DÉCLARÉ : Mac injoignable depuis 03:09, donc ni objections ni réplication de Grok. Plan scellé dans les fichiers du projet seulement.

## Origine
- Fil d'origine f3 (gemini_fil_3, lignes 3680 et 9674–9941) : le 12-gone de TEDEO v0.6 = les 12 fractions de Farey d'ordre 8 entre 0 et 1/2, « ce qui génère 16 796 triangulations » ; labo du pupate : (d_M, d_O) de (11,3) à (3,11), m = d_O − d_M, tranche m = 0 : « 11,92 bits (3 872 états) », tranches m = ∓6 et ∓2 : « 5,86 » et « 10,84 bits », « 70 trajectoires » les plus courtes entre les deux éventails. Chiffres jamais recomptés par Claude.
- Question fondatrice de Julien (f3) : monde radial M (pavage) + observateur O dont la montée en résolution déplace le centre de M.
- Question centrale de C : quand deux organisations différentes sont la même règle ; oracle Farey (dénombrement : arêtes, sommets, surfaces, voisinages).

## Sources relues en ligne cette nuit (lues par résumé de l'outil)
- Morier-Genoud, Ovsienko, Tabachnikov, « SL2(Z)-tilings of the torus, Coxeter-Conway friezes and Farey triangulations », arXiv:1402.5536 : frises d'entiers positifs de largeur n − 3 ↔ triangulations du n-gone (Conway et Coxeter) ; première ligne = nombre de triangles en chaque sommet ; polygone de Farey à n sommets (déf. 2.1.5), toujours triangulé (cor. 2.1.6) ; frises ↔ polygones de Farey normalisés à équivalence cyclique près (prop. 2.2.1) ; entrées = déterminants absolus ; d(v_(i−1), v_(i+1)) = nombre de triangles en v_i (lemme 2.2.2).
- Cheah et de Saint Germain, « On upper bounds of frieze patterns », arXiv:2407.16717 : les maxima des frises de type A_n forment la suite de Fibonacci (rang exact non lu).
- NON RELU : l'identité « produit des matrices [[c_i, −1],[1, 0]] = −Id » (de mémoire, mise en contrôle F1e).
STATUT : théorie classique (Conway–Coxeter 1973). Rien de nouveau n'est attendu sur le fond ; ce qui est à moi : la traduction dans les mots de Julien et les comptes sur son 12-gone.

## Définitions (de Claude)
- 12-gone : sommets 0..11 ; M = 0, O = 6 (opposés : seule position compatible avec « 70 = C(8,4) »). d_i = degré (côtés + diagonales) ; c_i = d_i − 1 = nombre de triangles en i.
- Vue depuis i : on pose v_i = 1/0, v_(i+1) = 0/1 et chaque triangle impose la médiante. m(i, j) = dénominateur de j vu depuis i = |dét(v_i, v_j)|.
- Q_i(T) = max_j m(i, j) : ordre de Farey qu'il faut à i pour voir tout le polygone. R(T) = min_i Q_i(T) : rayon de résolution de T (depuis son meilleur centre). Centre = sommet qui réalise le minimum.
- Barrière entre deux états : plus petit r tel qu'un chemin de retournements les relie en restant dans {R ≤ r}.

## Attendus
F1 (contrôle de théorème, 16 796 sur 16 796) : (a) plongement cohérent, déterminants consécutifs 1, fermeture ; (b) m(j, k) = 1 ⟺ j et k reliés ; (c) m(j − 1, j + 1) = c_j ; (d) règle du losange m(j,k)·m(j+1,k+1) − m(j+1,k)·m(j,k+1) = 1 ; (e) produit des matrices = −Id ; (f) 16 796 polygones de Farey normalisés distincts ; (g) nombre de frises distinctes = nombre de classes sous rotation (à compter, pas d'attendu).
F2 (recompte du fil d'origine) : distance de retournement entre éventail(M) et éventail(O) = 8, 70 plus courts chemins ; tranche m = 0 : 3 872 ; m = ∓6 : 58 (2^5,86) ; m = ∓2 : 1 833 environ (2^10,84) ; m = ∓8 : 1. Si un chiffre ne sort pas, je le dis sans ajuster.
F3 (polygone d'origine F_8 ∩ [0, 1/2], dérivé à la main) : 12 fractions, polygone de Farey ; degrés (7, 2, 3, 3, 3, 4, 2, 6, 2, 4, 2, 4) dans l'ordre 0/1, 1/8, 1/7, 1/6, 1/5, 1/4, 2/7, 1/3, 3/8, 2/5, 3/7, 1/2 ; Q(0/1) = 3, Q(1/3) = 5 ; R = 3, meilleur centre 0/1.
F4 (dérivé à la main) : (a) R = 1 ⟺ éventail (12 états) ; (b) aucun état n'a deux sommets avec Q ≤ 2 ; (c) #{Q_i ≤ 2} = 89 pour chaque i (compositions de 10 en 1 et 2), donc #{R ≤ 2} = 1 068 et #{R = 2} = 1 056 ; (d) dans {R ≤ 2} on ne change jamais de centre : 12 composantes, éventail(M) et éventail(O) non reliés ; (e) barrière entre éventail(M) et éventail(O) = 3 exactement ; le long du chemin à deux éventails (t, s) = (5,5), (4,5), (4,4), (3,4), (3,3), (2,3), (2,2), (1,2), (1,1), R = 1, 2, 2, 3, 3, 3, 2, 2, 1.
F5 (pari 70 %, non dérivé) : la plus grande entrée de frise sur les 16 796 états vaut 89 = F_11 et n'est atteinte que par les 12 zigzags.
F6 (descriptif, sans attendu) : loi de R ; R moyen par tranche m ; part des états de la tranche m = 0 dont M ou O est un meilleur centre (je m'attends à une petite part, < 20 %, ce qui limiterait la lecture « bi-centre » de toute la tranche) ; classes sous rotation et sous rotation + miroir.

## Ce qui tuerait l'idée
- F1 faux : ma lecture du théorème est fausse.
- F4(d) ou (e) faux (un chemin à barrière 2) : le centre glisse sans col, la lecture « col = barrière de résolution » meurt.
- F2 faux : les chiffres du fil d'origine ou ma position de M et O sont à revoir.

## Objections contre moi-même
- R est MA définition ; le labo d'origine ne parle que de degrés et de focus. Une autre mesure (somme des dénominateurs) pourrait donner une autre barrière.
- F4 est dérivé avant calcul : c'est un contrôle de ma dérivation, pas un pari. Seul F5 est un pari, et il est faible (source lue par résumé).
- Aucun lien attendu avec abc, le kit (K = 1, I₂) ni M3.
scellé à 05:42:49 (Paris)
