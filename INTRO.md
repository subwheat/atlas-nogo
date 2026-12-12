## Atlas des no-go
Julien Tournier & AI. Version 0.1, 12 décembre 2026.

## Le contexte
Le 7 décembre 2026, Levent Alpöge a mis en ligne une archive de 41 énoncés écrits en Lean, un langage de preuve formelle : abc, Szpiro, Mordell effectif, Vojta, l'hypothèse de Riemann étendue, et d'autres. Chaque fichier énonce un théorème puis s'arrête sur le mot `sorry`, la façon dont Lean marque une preuve absente. Les preuves sont annoncées pour plus tard.

Nous étions alors au milieu d'un papier exploratoire, le papier C, qui cherchait des ponts entre l'arithmétique (fractions de Farey, triplets abc) et la géométrie. L'archive a changé nos priorités. Plutôt que d'attendre les preuves, nous avons regardé ce qu'une expérience numérique voit, ou ne voit pas, autour de ces énoncés.

## Pourquoi des no-go
Un no-go, ici, c'est une idée testée qui n'a rien donné, ou qui n'a redonné que du connu. La plupart des idées meurent. Nous les gardons quand même : un test mort indique un endroit où il est inutile de chercher, à condition de dire exactement ce qu'il pouvait voir.

Chaque fiche suit la même discipline. Le plan est écrit et scellé par son empreinte SHA-256 avant le calcul. Le test a un témoin, c'est-à-dire un modèle nul capable de tuer l'idée. Le verdict est celui que le plan prévoyait, et une réplication indépendante est demandée quand c'est possible.

D'où le nom, sorry-abc : l'atlas borde les `sorry`, il ne les remplit pas. Aucun test ici ne prouve ni ne réfute un énoncé de l'archive. Leurs constantes sont des tours d'exponentielles, hors de portée de tout calcul.

## Une concordance
Le 8 décembre, pour le papier A (DOI 10.5281/zenodo.25005963), Julien a normalisé la hauteur de Faltings par h_F = −½ ln(aire de E(C)), la convention de la LMFDB et de Faltings. Le 12 décembre, en relisant l'archive officielle (statements_only.tar.gz, SHA-256 8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796), on constate que l'énoncé 8, SzpiroConjectureSharp, définit faltingsHeightInt de la même façon. Les rapports 2h_F/ln N du papier A se comparent donc directement à cet énoncé. C'est une concordance de conventions, pas un résultat. La même lecture ne trouve aucune preuve dans les 41 fichiers, et des définitions faites à la main globalement fidèles aux définitions standard.

## Lire une fiche
Trois cases. (a) Mesures sur des graines ou des catalogues : des statistiques, pas des preuves. (b) Recensements exhaustifs : des preuves de cas finis, presque toujours déjà connues. (c) Lectures.

Les verdicts sont mort, indéterminé ou vivant ; pour la case (b), vrai (connu) ou vrai (peut-être neuf). Ils ont été relus le 11 décembre et resserrés là où le plan ne pouvait pas en dire autant. Un test « en cours » a son plan scellé et publié ici avant tout résultat : cela date l'idée.

Les numéros d'énoncés sont ceux des notes de M. Rubinstein. Les plus touchés : 4 (abc sur Q), 7 (Szpiro), 8 (Szpiro fin : hauteur de Faltings, Tamagawa), 9 (conjecture de hauteur de Frey) et 17 (Mordell fin, dont abc est le cas du genre 0 à trois points).

## Contribuer
Par pull request, avec un plan scellé avant le calcul et une réplication. Voir CONTRIBUTING.md dans le dépôt.
