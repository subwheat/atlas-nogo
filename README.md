# Atlas des no-go (papier C)

Site : https://subwheat.github.io/atlas-nogo/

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
