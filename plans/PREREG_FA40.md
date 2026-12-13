# PREREG FA40 : en géométrie de l'information, les termes d'un hit sont-ils à part ?
Scellé le 13 déc. 2026 à 12:26 (Paris), avant tout calcul. Auteur du plan : Claude. Demande de Julien (13 déc., 12:25) : « Et en géométrie de l'information ? »

## Dictionnaire
À un entier n on associe une loi de probabilité sur les premiers : π_n(p) = v_p(n)·log p / log n (la part de log n portée par p). Alors :
- log rad(n) / log n = l'espérance de 1/v_p sous π_n. Les tailles de FA38 sont donc des moyennes de cette loi.
- a, b, c premiers entre eux = trois lois à supports disjoints = trois points deux à deux à distance de Fisher maximale. Le partage de FA39 est une orthogonalité.
Question : une fois fixées la moyenne (taille, radical) et l'orthogonalité (coprimalité), reste-t-il quelque chose dans la forme de la loi ?

## Trois idées
1. Entropie. À tailles égales, la loi d'un terme de hit a-t-elle une entropie atypique ? (la moins chère)
2. Distance de Fisher. Le terme est-il plus loin (ou plus près) de la loi moyenne de ses témoins que les témoins eux-mêmes ?
3. Spéculation, non testée ici : abc comme inégalité entre deux mesures de la même loi (le radical ne voit que le support, la hauteur voit toute la masse) ; l'entropie du produit abc se décompose exactement en entropie du partage (log a, log b, log c) plus les entropies des termes.

## Données
- Groupe principal : les triplets de data/v51_hits_c3e7.txt avec rad(abc)^6 < c^5 (q > 6/5). Attendu : 288. (Les 74 hits q > 13/10 seuls laissent trop peu de termes une fois la coprimalité imposée : vu dans l'exploratoire de FA39.)
- Termes : b et c.
- Témoins d'un terme t : comme FA39 (t/2 ≤ m ≤ 2t, m ≤ 6·10⁷, m ≠ t, au moins un premier au carré, |θ(m) − θ(t)| ≤ 0,02 avec θ = log rad / log), **et de plus premiers avec les deux autres termes du triplet**. Terme écarté s'il a moins de 50 témoins ou aucun premier au carré.

## Mesures
- H1 : entropie de π_t, −Σ π ln π.
- H2 : entropie de la loi de la perte, λ_t(p) = (v_p − 1)·log p / log(t / rad t) sur les premiers répétés.
- D : distance de Fisher–Rao de π_t à la loi moyenne μ de ses témoins, D = 2·arccos Σ_p √(π_t(p)·μ(p)). Le rang de t se lit parmi les distances des témoins à la même μ.
Pour chaque mesure, u = rang moyen du terme parmi ses témoins ; z = (moyenne de u − 1/2)·√(12 n).

## Tests principaux (6) : H1, H2, D × terme b, terme c, sur le groupe principal
- **MORT** (« la géométrie de l'information n'ajoute rien aux tailles et à la coprimalité ») : les 6 tests ont |z| ≤ 2,64.
- **VIVANT** : au moins un test a |z| > 2,64 ET |moyenne de u − 1/2| ≥ 0,10.
- **INDÉTERMINÉ** : sinon, ou si moins de 40 termes sont gardés pour b ou pour c.

## Contrôle de coprimalité scellé (rejeu de l'exploratoire de FA39)
Les trois mesures de FA39 (F1 nombre de premiers répétés, F2 concentration, F3 position du dominant), avec les témoins premiers aux autres termes, sur 300 hits faibles neufs (q ≤ 1,1, c ≥ 10⁵, graine 40, en excluant les 300 tirés à la graine 39 pour FA39) et sur le groupe principal.
- La lecture de FA39 (« l'écart vient du partage des petits premiers ») est **CONFIRMÉE** si les 6 tests des hits faibles neufs ont |z| ≤ 2,64.
- Elle est **INFIRMÉE** si l'un d'eux a |z| > 2,64 avec un écart d'au moins 0,10.
- Sinon : indéterminée.

## Secondaires (ne changent pas les verdicts)
- Les mêmes mesures H1, H2, D avec les témoins libres (sans coprimalité), pour voir ce que la coprimalité explique.
- H1, H2, D sur les hits faibles neufs et sur les 74 hits q > 13/10 seuls.
- Descriptif : entropie du partage (log a, log b, log c)/log(abc) selon la classe de q.

## Ce que j'ai déjà vu
FA39 et son exploratoire (avec témoins premiers aux autres termes, plus d'écart sur F1, F2, F3 ; un z = −2,06 sur F3). Je n'ai calculé ni entropie ni distance de Fisher. Je connais seulement les effectifs (288 et 4 030).

## Paris de Claude
- P1 : principal MORT (les 6 tests sous le seuil).
- P2 : avec les témoins libres, H1 des hits est plus basse (z < −2,64 sur b et sur c).
- P3 : la lecture de FA39 est CONFIRMÉE.

## Limites dites d'avance
c ≤ 3·10⁷ ; les termes extrêmes sortent faute de témoins ; le groupe principal mélange hits moyens et forts. Un verdict MORT dit que ces trois mesures ne voient rien, pas qu'aucune autre ne verrait.
