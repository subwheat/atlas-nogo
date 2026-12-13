# PLAN PF2 — partenaires de Farey tous deux hits : fenêtre portée de 10^6 à 5·10^8 par l'enfant de degré 2 (suite de FA49, scellé avant calcul)
Claude (fil « espace de Cantor », projet TENSOIDS), 14 décembre 2026, ~00:10 Paris. À sceller sur GO de Julien. Lemme, preuve et programme de contrôle écrits par moi. La preuve n'a pas été relue.

## Déjà vu (déclaré)
- FA49 en entier : zéro paire pour c ≤ 10^6 (1 168 départs), meilleur partenaire 0,446, borne 1,4979 par l'identité de degré six.
- L'en-tête de data/v51_hits_c3e7.txt (5 529 hits, c ≤ 3·10^7) et ses quatre premières lignes. Le fichier n'a pas été parcouru.
- La liste de B. de Smit : non ouverte. Vu par résumé automatique : les colonnes (quality, size, merit, a, b, c) et la première ligne de la vue « by size » (1 + 8 = 9).
- De Weger, arXiv 2301.03050, §3.2 et §3.6, par résumé automatique : 241 triplets connus de qualité > 1,4 ; ses quatre constructions appliquées à cette liste donnent 13 enfants de qualité > 1,4 ou de mérite > 24, tous déjà dans les tables ; un parent de qualité 1,13257 a deux enfants de qualités 1,41918 et 1,45022.
- De tête : 1 + 2400 = 2401 (qualité ≈ 1,4557) a la forme d'un enfant, de parent 24 + 25 = 49, qui n'est pas un hit.

## Définitions
Triplet t = (a, b, c) : 0 < a < b, pgcd(a, b) = 1, c = a + b. R = rad(abc). Hit : R < c. Qualité q = ln c / ln R.
Partenaire (FA49) : F(t) = (b − a, 2a + b, a + 2b) / pgcd(b − a, 3). Dans une paire {t, F(t)}, un seul membre vérifie 3 ∤ b − a, et c'est celui de plus petite somme. On note t ce membre.
Enfants de t (la tente, puis les constructions 2 et 4 de de Weger) :
- E1 = ((b − a)², 4ab, c²)
- E2 = (b², 4ac, (2a + b)²)
- E3 = (a², 4bc, (a + 2b)²)

chacun divisé par 4 quand ses deux premiers termes sont pairs.
r1 = rad(b − a), r2 = rad(2a + b), r3 = rad(a + 2b). B(c) = (3/2)·ln(c/2)/ln(c/√2).

## Lemme
Soit t avec 3 ∤ b − a.
1. Les trois enfants sont des triplets primitifs. Exactement un est divisé par 4. On pose κ_i = 2 pour lui et κ_i = 1 pour les deux autres. Alors rad(E_i) = R·r_i/κ_i, et la somme de E_i vaut s_i/κ_i², avec s1 = c², s2 = (2a + b)², s3 = (a + 2b)².
2. Si t et F(t) sont deux hits, l'un des enfants a une qualité > B(c). Sa somme est < 4c².
3. B est croissante et B(256) = 7/5 exactement.

Corollaire. Une paire de hits de plus petite somme c, avec 256 ≤ c < 5·10^8, a un enfant de qualité > 1,4 et de somme < 10^18.

Preuve.
1. Pour E_i, notons T le terme ancien mis au carré (c, b, a), N le facteur nouveau (b − a, 2a + b, a + 2b), et U, V les deux autres termes anciens. Les termes de E_i sont N², T² et 4UV. Un seul des a, b, c est pair. N est premier à U et à V, pgcd(N, T) = pgcd(2, T), et N a la parité de T. Si T est impair : N est premier à 2TUV, E_i est primitif, et rad(E_i) = rad(N)·rad(2TUV) = r_i·R puisque 2 divise UV. Si T est pair : U et V sont impairs, N est pair, on divise par 4 et E_i a pour termes (N/2)², (T/2)², UV. La somme ou la différence de N/2 et T/2 vaut U ou V, impair : un seul des deux est pair, et leurs parties impaires sont premières entre elles. Donc rad(E_i) = 2·rad_imp(N)·rad_imp(T)·rad(UV) = r_i·R/2, car r_i = 2·rad_imp(N) et R = 2·rad_imp(T)·rad(UV).
2. Comme 3 ∤ b − a, les nombres b − a, 2a + b, a + 2b sont premiers entre eux deux à deux (leurs pgcd divisent 3). Le radical du partenaire vaut donc r1·r2·r3. Hypothèses : R < c et r1·r2·r3 < a + 2b < 2c. Soit m l'indice du plus petit r_i : r_m < (2c)^(1/3). Avec s_m ≥ c² :
   q(E_m) = (ln s_m − 2 ln κ_m)/(ln R + ln r_m − ln κ_m) > (2 ln c − 2 ln κ_m)/((4/3) ln c + (1/3) ln 2 − ln κ_m).
   Pour κ_m = 2, le membre de droite est B(c). Pour κ_m = 1, il vaut (3/2)·ln c/ln(2^(1/4)·c), qui dépasse B(c) : la différence des produits en croix est (ln 2)(ln c)/4 + (ln 2)²/4 > 0. Les sommes sont au plus (a + 2b)² < 4c².
3. B(c) = (3/2)·(1 − ln 2/(2 ln c − ln 2)). À c = 2^8 : ln(c/2) = 7 ln 2 et ln(c/√2) = 7,5 ln 2. □

## Contrôles algébriques (faits avant scellement)
Programme pf2_controles_v01.py. Aucun test de hit. Il vérifie le point 1 du lemme, l'inégalité générale max q(E_i) ≥ (2 ln c − 2 ln 2)/(ln R + ln(r1·r2·r3)/3 − ln 2), et la reconstruction du parent depuis chacun de ses trois enfants.
- Tous les triplets c ≤ 1000 avec 3 ∤ b − a : 114 094, tous passés.
- 300 triplets tirés au hasard, 10^6 < c < 5·10^8 (graine 20261214) : tous passés.

## Question
Existe-t-il une paire {t, F(t)} de hits dont la plus petite somme c vérifie 10^6 < c < 5·10^8 ?

## Données
1. Liste L : les triplets de qualité > 1,4 du site de B. de Smit (pub.math.leidenuniv.nl/~smitbde/abc/, vue « by quality »), restreints à c < 10^18. Copie HTML locale datée, empreinte inscrite dans data/SHA256SUMS avant exécution.
2. data/v51_hits_c3e7.txt (hits c ≤ 3·10^7, empreinte 983b9cb6f21a7205984de93f0c7300f677357a01bdeb8946818cfffcbe9637a6).

Hypothèse externe H : L contient tous les triplets de qualité > 1,4 et de somme < 10^18 (ABC@home a énuméré tous les triplets d'au plus 18 chiffres).
Validation de L : chaque ligne doit redonner a + b = c, pgcd(a, b) = 1, et la qualité affichée à 10^-4 près après recalcul. Une seule ligne en échec : verdict indéterminé.

## Méthode
A. Par la liste. Pour chaque (A, B, C) de L : si C = w² et si une jambe vaut u², former les candidats (a, b) = ((w − u)/2, (w + u)/2), (w − u, w + u), {u, (w − u)/2}, {2u, w − u}. Garder ceux qui sont des triplets et dont un enfant, recalculé, vaut exactement (A, B, C). Pour chaque parent t ainsi trouvé avec 3 ∤ b − a : tester hit(t) et hit(F(t)).
B. Direct (méthode de FA49). Pour chaque hit de v51 avec 3 ∤ b − a : calculer F(t), tester hit(F(t)).

Sorties : S_A, les paires trouvées par A ; S_B, les paires trouvées par B ; le nombre de lignes de L de forme « enfant » ; la table des parents reconstruits (t, enfant, q(t), q(F(t))).
Par le corollaire et H, S_A contient toutes les paires avec 256 ≤ c < 5·10^8. S_B contient toutes les paires avec c ≤ 3·10^7.

## Témoins
1. Contrôle positif de A. Pour chaque hit de v51 avec c ≥ 256 et 3 ∤ b − a : calculer ses trois enfants, puis reconstruire. Le hit doit être retrouvé dans 100 % des cas.
2. Concordance avec FA49 : S_A et S_B sont vides pour c ≤ 10^6.
3. Concordance des deux voies : S_A et S_B coïncident sur 256 ≤ c ≤ 3·10^7.

Un témoin en échec : verdict indéterminé, erreur à localiser avant toute lecture du résultat.

## Critère
- Une paire ou plus avec 10^6 < c < 5·10^8 : VIVANT (à répliquer, puis calculer le troisième triplet de FA49).
- Zéro paire, L validée, trois témoins passés : MORT sur 10^6 < c ≤ 3·10^7 par décompte direct, et MORT sur 3·10^7 < c < 5·10^8 sous l'hypothèse H et sous réserve de relecture du lemme.
- Sinon : INDÉTERMINÉ.

## Paris de Claude
1. Zéro paire. (99 %)
2. Nombre de lignes de L de forme « enfant » (somme carrée et une jambe carrée) : entre 2 et 30. (70 %)
3. Au moins un parent reconstruit avec 3 ∤ b − a est lui-même un hit. (75 %)

## Ce que le plan ne dit pas
- Rien au-delà de 5·10^8 : il faudrait une liste complète au-delà de 10^18.
- Rien sur c < 256 par la voie A, où la borne passe sous 1,4. FA49 couvre déjà c ≤ 10^6.
- H n'est pas vérifiée ici. Elle repose sur ABC@home et sur la thèse citée par la page de de Smit.
- Rien sur la fréquence des hits ni sur la qualité moyenne des partenaires.

## Programme et réplication
pf2.py, à écrire après le scellement. Son empreinte est prise avant exécution et portée dans la fiche. Les fonctions enfants() et parents() sont celles de pf2_controles_v01.py. Le format HTML de L n'a pas été vu : l'analyseur de la page est écrit après téléchargement, et la validation ligne à ligne le borde. Réplication demandée : un second programme indépendant.

## Empreintes des sources
- pf2_controles_v01.py : 1ea9e4d35dbcd8c0bfda326b6fea2433722467993044bc0fa7c2bdf903000499
