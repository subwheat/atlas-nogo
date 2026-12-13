# PREREG FA39 : à tailles égales, la configuration des premiers répétés d'un hit est-elle typique ?
Scellé le 13 déc. 2026 à 01:59 (Paris), avant tout calcul. Auteur du plan : Claude. Demande de Julien (13 déc., 01:56) : « Le radical, la taille de la famille… jamais les positions relatives des premiers ? »

## Question
FA38 ne regarde que des tailles (grand terme, radical, taille de la famille). Les hits forts ont-ils en plus une configuration particulière de leurs premiers répétés, que les tailles ne donnent pas ?

Difficulté : la qualité q est une fonction des tailles (c et rad abc). Comparer hits et non-hits « à tailles égales » n'a donc pas de sens au niveau du triplet. Le témoin honnête est au niveau de chaque terme : un entier quelconque de même taille et de même radical que le terme du hit.

## Données
- Hits : les triplets de data/v51_hits_c3e7.txt avec rad(abc)^13 < c^10 (q > 13/10). Attendu : 74.
- Termes étudiés : b et c de chaque hit (les deux grands termes ; a est trop petit pour avoir des témoins).
- Témoins d'un terme t : tous les entiers m ≠ t avec t/2 ≤ m ≤ 2t, m ≤ 6·10⁷, ayant au moins un premier au carré, et |θ(m) − θ(t)| ≤ 0,02, où θ(n) = log rad(n) / log n. Un terme sans premier au carré, ou avec moins de 50 témoins, est écarté (compté et dit).

## Mesures (par terme)
Premier dominant de n : le premier p qui maximise (v_p(n) − 1)·log p (le plus petit en cas d'égalité).
- F1 : nombre de premiers p avec p² | n.
- F2 : concentration = (v_p − 1)·log p du premier dominant, divisé par log(n / rad n).
- F3 : position = log(premier dominant) / log n.

Pour chaque terme et chaque mesure : u = rang moyen (ex æquo partagés) du terme parmi ses témoins, entre 0 et 1. Sous l'hypothèse nulle « la configuration est typique à tailles égales », u a pour moyenne 1/2 et une variance au plus 1/12.

## Tests principaux (6)
F1, F2, F3 × terme b, terme c. Statistique : z = (moyenne de u − 1/2)·√(12 n), n = nombre de termes gardés.

## Critères (écrits d'avance)
- **MORT** (« la configuration n'ajoute rien aux tailles ») : les 6 tests ont |z| ≤ 2,64 (seuil bilatéral 0,05 corrigé pour 6 tests).
- **VIVANT** (« deuxième couche ») : au moins un test a |z| > 2,64 ET |moyenne de u − 1/2| ≥ 0,10.
- **INDÉTERMINÉ** : sinon (écart significatif mais petit), ou si moins de 40 termes sont gardés pour b ou pour c.

## Secondaires (ne changent pas le verdict)
- S1, positions relatives entre termes : G = |log(premier dominant de b) − log(premier dominant de c)|. Témoin : 2 000 couples (m_b, m_c) tirés indépendamment parmi les témoins de b et de c (graine 39), premiers entre eux. Même statistique z sur le rang de G. Seuil |z| > 2,64.
- S2, hits faibles : les mêmes 6 tests sur 300 hits du catalogue avec q ≤ 1,1 et c ≥ 10⁵, tirés au hasard (graine 39). Sert à dire si un écart est propre aux hits forts ou commun à tous les triplets à petit radical.
- S3, descriptif : sur quels termes (a, b, c) tombent les premiers répétés des 74 hits ; classes des premiers dominants modulo 4 et modulo 3. Aucune hypothèse, aucun test.

## Ce que j'ai déjà vu (biais possibles)
FA37 (nombre minimal de premiers d'un certificat : 2 à 6), FA27 (premier dominant médian 5 → 3 quand q monte ; l'écart aux témoins de même c ne bouge pas avec q), FA20 et FA21 (aucun carré p > 10³ au-dessus de q = 1,3). Je n'ai pas calculé F1, F2, F3 contre des témoins de même radical.

## Paris de Claude (avant calcul)
- P1 : F3 sur c est VIVANT, les hits répètent des premiers plus petits que leurs témoins (moyenne de u < 0,40).
- P2 : F1 (nombre de premiers répétés) : les deux tests restent sous le seuil.
- P3 : S1 (étalement entre b et c) : sous le seuil.

## Limites dites d'avance
74 hits, c ≤ 3·10⁷ : rien d'asymptotique. Le témoin fixe la taille et le radical de chaque terme séparément, pas la contrainte a + b = c elle-même. Un écart dirait que l'addition choisit ses configurations ; il ne dirait pas pourquoi.
