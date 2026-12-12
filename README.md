# Atlas des no-go (papier C)

Site : https://subwheat.github.io/atlas-nogo/ (bientôt https://sorry-abc.org)

Une fiche par test numérique du papier C : question, empreinte SHA-256 du plan scellé avant le calcul, témoin, verdict, et énoncé de l'archive Lean d'Alpöge que le test **borde**. L'atlas borde les preuves (les `sorry`), il ne les remplit pas.

Voir [INTRO.md](INTRO.md) pour le contexte et les conventions.

## Contenu
- `fiches/` : une fiche Markdown par test (en-tête fixe, voir `fiches/_MODELE.md.txt`).
- `plans/` : les plans scellés, tels quels. L'empreinte dans chaque fiche doit correspondre.
- `tools/build_site.py` : construit `docs/` (le site) et vérifie les empreintes. Python 3, bibliothèque standard seule.
- `docs/` : le site statique servi par GitHub Pages.

## Reconstruire
    python3 tools/build_site.py

## Licence
Texte et fiches : CC BY 4.0. Code : MIT. Voir LICENSE.

## Visualisations
- `docs/index.html` : la carte (41 énoncés d'Alpöge au centre, fiches autour, couleur = verdict). Données : `data/enonces_alpoge.tsv` + en-têtes des fiches.
- `docs/hits.html` : le plan de qualité des 5 529 hits abc (c ≤ 3·10⁷), catalogue `data/v51_hits_c3e7.txt` (empreinte vérifiée au build).
- Langues : français (racine), anglais (`docs/en/`), japonais (`docs/ja/`). Traductions des titres et des énoncés dans `data/i18n/`, introductions dans `INTRO.en.md` et `INTRO.ja.md`. Le corps des fiches reste en français pour l'instant.
- Style : `assets/carnet.css` (clair et sombre). Aucun serveur : JS côté client seulement.
