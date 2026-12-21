# Atlas des no-go (papier C)

Site : https://sorry-abc.org (anglais par défaut ; /fr/ et /ja/). Reconstruit et publié automatiquement à chaque commit sur main (`.github/workflows/site.yml`), qui échoue si une empreinte est fausse.

Une fiche par test numérique du papier C : question, empreinte SHA-256 du plan scellé avant le calcul, témoin, verdict, et énoncé de l'archive Lean d'Alpöge que le test **borde**. L'atlas borde les preuves (les `sorry`), il ne les remplit pas.

Voir [INTRO.md](INTRO.md) pour le contexte et les conventions.

## Contenu
- `fiches/` : une fiche Markdown par test (en-tête fixe, voir `fiches/_MODELE.md.txt`).
- `plans/` : les plans scellés, tels quels. L'empreinte dans chaque fiche doit correspondre.
- `tools/build_site.py` : construit `docs/` (le site) et vérifie les empreintes. Python 3, bibliothèque standard seule.
- `docs/` : le site statique servi par GitHub Pages.
- `audits/front3/` : audit par modèles du préprint spectral d'OpenAI [S] (certificat du 18 décembre 2026, limites écrites en clair) et note « Lucas et hauteurs spectrales », conditionnelle à [S]. Ce n'est pas une validation de [S].

## Reconstruire
    python3 tools/build_site.py

## Licence
Texte et fiches : CC BY 4.0. Code : MIT. Voir LICENSE.

## Visualisations
- `docs/index.html` : la carte (41 énoncés d'Alpöge au centre, fiches autour, couleur = verdict). Données : `data/enonces_alpoge.tsv` + en-têtes des fiches.
- `docs/hits.html` : le plan de qualité des hits abc. Le site prend le catalogue `data/*hits*.txt` de plus grande borne (en-tête « … <= c <= N … ») ; il doit figurer dans `data/SHA256SUMS`. Étendre le plan = committer un nouveau catalogue et son empreinte.
- Langues : anglais (racine, par défaut), français (`docs/fr/`), japonais (`docs/ja/`). Titres et énoncés traduits dans `data/i18n/`, introductions dans `INTRO.en.md` et `INTRO.ja.md`, corps des fiches dans `fiches/en/<ID>.md` et `fiches/ja/<ID>.md`. Chaque traduction porte l'empreinte du corps français qu'elle traduit : si le français change, le build affiche un avertissement (sans bloquer la publication). Après avoir mis la traduction à jour : `python3 tools/build_site.py --stamp <ID>`.
- Style : `assets/carnet.css` (clair et sombre). Aucun serveur : JS côté client seulement.
