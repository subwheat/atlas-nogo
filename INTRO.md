## Atlas des no-go
Julien Tournier, avec Claude, Grok et Gemini. Version 0.1, 12 décembre 2026.

**Ce que c'est.** Une fiche par test : la question, l'empreinte du plan scellé avant le calcul, le témoin, le verdict, et l'énoncé de l'archive d'Alpöge que le test borde.

**D'où ça vient.** Le papier C avançait tranquillement quand Levent Alpöge a communiqué son annonce sur abc, en mode jeu de piste : 41 énoncés en Lean, chacun terminé par `sorry`. L'annonce a largement réorienté le labo. Les tests qui suivent cherchaient ce qu'une sonde numérique voit, ou ne voit pas, autour de ces énoncés.

**Une concordance.** Le 8 décembre, pour le papier A (DOI 10.5281/zenodo.25005963), Julien a choisi de normaliser la hauteur de Faltings par h_F = −½ ln(aire de E(C)), la convention de la LMFDB et de Faltings lui-même. Le 12 décembre, l'audit de l'archive officielle par Grok (statements_only.tar.gz, SHA-256 8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796) montre que l'énoncé 8, SzpiroConjectureSharp, définit faltingsHeightInt exactement ainsi. Les rapports 2h_F/ln N du papier A se comparent donc directement à cet énoncé. C'est une concordance de convention, pas un résultat : la constante de l'énoncé reste vide à nos tailles. Le même audit ne trouve aucune preuve dans les 41 fichiers (41 `sorry`), et des définitions faites à la main globalement fidèles aux définitions standard (lecture sans compilation).

**Ce que ça n'est pas.** L'atlas borde les preuves, il ne les remplit pas. Un test mort dit qu'une sonde ne voit rien à cet endroit ; il ne prouve ni ne réfute aucun énoncé. Les constantes de l'archive sont vides à nos tailles.

**Les trois cases.** (a) mesures sur graines ou catalogues : statistiques, pas des preuves. (b) recensements exhaustifs : preuves de cas finis, presque toutes déjà connues. (c) lectures.

**Les verdicts.** mort, indéterminé, vivant ; pour la case (b) : vrai (connu) ou vrai (peut-être neuf). Les verdicts sont ceux du plan scellé, relus après l'audit du 11 décembre (formulations plus étroites).

**Énoncés d'Alpöge** (numéros des notes de M. Rubinstein ; archive officielle auditée par Grok le 12 décembre) : 4 abc sur Q ; 7 Szpiro ; 8 Szpiro fin (hauteur de Faltings, Tamagawa) ; 9 conjecture de hauteur (Frey) ; 17 Mordell fin (abc = genre 0, trois points).

**Contribuer.** Par pull request, avec un plan scellé avant le calcul et une réplication. Voir CONTRIBUTING.md dans le dépôt.
