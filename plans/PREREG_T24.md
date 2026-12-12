# PREREG_T24 — la règle du pupate quand le budget de résolution monte : polygones de 6 à 14 sommets

Rédigé par Claude, 2026-12-10, avant tout calcul. ÉCART DÉCLARÉ : Mac injoignable, ni objections ni réplication de Grok.

## Origine
- Limite dite au tour 23 : « un seul polygone, à 12 sommets ». Fil d'origine f2 (DEFINITIONS §17) : « budget de résolution = nombre de faces |F(T)| = N constant » ; f3 : « seuil intrinsèque f_c = N − 3 ».
- Question : ce que le tour 23 a trouvé (seuil, part de verre, part de recristallisation sûre) tient-il quand le nombre de sommets n change, ou est-ce un accident du 12-gone ?

## Définitions (celles du tour 23, pour un n-gone)
- Sommets 0..n−1, M = 0, O = ⌊n/2⌋ (non voisin de M pour n ≥ 6). Même règle, même focus f sur O seul, toutes les suites d'ordres.
- Par n : nombre d'états C_(n−2) ; part d'états gelés à f = 0 ; part qui peut atteindre un éventail ; part qui finit sûrement sur un éventail ; seuil de l'éventail en M ; seuil maximal ; part capturée sûrement à f = n − 3.

## Attendus
Q1 (dérivé à la main) : seuil de l'éventail en M = n − 3 pour tout n de 6 à 14 ; seuil des éventails centrés sur un voisin de O = n − 2.
Q2 (pari 60 %) : aucun état n'a un seuil supérieur à n − 2, pour tout n de 6 à 14.
Q3 (pari 60 %) : la part d'états gelés à f = 0 croît avec n, de n = 8 à n = 14 (suite croissante).
Q4 (pari 60 %) : la part d'états qui finissent sûrement sur un éventail décroît avec n, de n = 8 à n = 14 (suite décroissante).
Descriptif : parts capturées à f = n − 3 ; seuil médian ; pour n = 12 les chiffres du tour 23 doivent ressortir à l'identique (3 278 gelés ; 12 348 ; 11 412 ; seuils 9 et 10) : contrôle du nouveau code.

## Ce qui changerait la lecture du tour 23
- Si la part de recristallisation sûre s'effondre quand n monte (par exemple sous 50 % à n = 14), la phrase « deux états sur trois recristallisent » ne vaut que pour le 12-gone, et je le dirai à Julien.
- Si elle reste stable ou monte, la phrase tient mieux que prévu.

## Objections contre moi-même
- Mes intuitions sur cette règle étaient fausses au tour 23 (trois paris perdus) : Q3 et Q4 sont des paris faibles.
- n ≤ 14 seulement (208 012 états) ; aucune loi limite ne peut en sortir.
scellé à 06:18:28 (Paris)
