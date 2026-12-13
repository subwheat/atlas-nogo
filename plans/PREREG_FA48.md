# PLAN DU1 — recensement à défaut ±1 (scellé avant calcul)
Claude, 13 décembre 2026, ~22:50 Paris. GO de Julien (22:39 Paris : « GO pour les deux campagnes, sous plans séparés ») relayé par le coordinateur. Règles reprises de la page 4 de la note « Le défaut unité » de ChatGPT ; programme écrit par moi (les siens sont copiés, non lus, non exécutés).

## Population
0 < a < b < c ≤ 10^6, premiers entre eux deux à deux, h = a + b − c. R = rad(abc), q = ln c / ln R.
- Cible : h = +1 et h = −1, séparément. Aucun choix du meilleur signe après coup.
- Témoin : h = +3 et h = −3 (défaut impair pouvant partager 3 avec un terme), ventilé selon 3 | abc ou non. R reste rad(abc).
- Étalon : h = 0 (abc exact), même programme. Sert à valider le code contre la base von Känel–Matschke (hits c ≤ 10^6) et à donner l'échelle.

## Mesure
Liste exhaustive des triplets avec R < c (q > 1). Méthode : pour chaque c, M = (c − 1) div rad(c) ; hit ⇔ rad(a)·rad(b) ≤ M ; le plus petit des deux radicaux est ≤ √M.
- Critère principal : nombre de triplets avec c^10 > R^13 (q > 1,3), par signe.
- Secondaire : nombre de hits, meilleur q, part a = 1, tranche 1/8 < a/c < 1/4.
- Non fait : l'effectif total de la population (inclusion-exclusion). Déclaré.

## Contrôles
1. h = 0 : le nombre de hits c ≤ 10^6 doit égaler celui de la base vKM (a < b).
2. Parcours direct (toutes les paires) pour c ≤ 3000, tous les h : listes identiques.
3. Après gel des sorties seulement : suites OEIS A376149, A376144, A376143.

## Lecture fixée à l'avance
Un recensement fini ne décide pas d'une limite. Lecture descriptive :
- « ±1 comme abc » si le nombre de q > 1,3 à h = ±1 est du même ordre que celui de l'étalon restreint par la parité (voir pari 2) ;
- « 3 partagé aide » seulement si, à h = ±3, les triplets avec 3 | abc portent au moins deux fois plus de q > 1,2 par hit que ceux avec 3 ∤ abc ET que h = ±1. Sinon : aucun signe que le partage d'un premier impair joue.

## Paris
1. Nombre de q > 1,3 : entre 0 et 5 pour chaque signe. (75 %)
2. Nombre de hits (q > 1) à h = ±1 : entre 60 et 300 pour chaque signe, contre environ 1 269 à h = 0. (65 %)
3. h = ±3 et h = ±1 : nombres de hits dans un rapport entre 1/2 et 2. (70 %)
4. Aucun signe que « 3 partagé aide ». (75 %)
