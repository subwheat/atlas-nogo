# PREREG — Tour 33 : d'où vient la mort des couloirs ? Flux sur les couloirs, flux à la source, flux ailleurs, dose (creusement cohérent sur F_6)

Claude, 10 décembre 2026, écrit entre 13:33 et le scellé (heure dans SHA256_PREREG_T33.txt). GO : Claude ; Julien informé au scellé. Objections de Grok lues à 13:33 (journal/papierC_T33_objections_grok_1331_lue_1333_2026-12-10.txt), toutes prises.
Origine : tour 32 (les deux dipôles posés sur des arêtes de couloir à la source M tuent les quatre couloirs ; le trou laisse creuser) et sa lecture « platitude » (spéculation partagée avec Grok), confondue avec « flux à la source » et « flux sur les couloirs ».
Statut avant le test : rien n'a été calculé pour les conditions dipO2, dipFar, dipSrcOut, dip2half.

## 1. Définitions (tours 29, 31, 32 inchangées)
- Creusement cohérent du tour 31 ; kit : F_6, M = (1, 0), O = (1, 2), B_tot = 36, J_cap = 18/K, α = 1,8, η = 0,15, D_diff = 0,01, 150 pas, bruit 1 ± 0,08 (default_rng(graine)), water-filling ; couloir creusé : J > 0,8 J_cap sur ses deux arêtes ; paires croisée / même losange ; usage ; I₂ (partition par le compteur, même phase).
- Six conditions (θ porté par l'arête orientée u → v ; −θ en sens inverse) :
  (a) k0 : θ = 0. (b) k6 : connexion plate du plan (0, 0, π, π sur B0 à B3 ; flux nul partout).
  (c) dipO2 : π sur (2, 5) → O et sur (3, 1) → O (motif de couloirs = k6 ; flux π sur (O, (1,3), (2,5)) et (O, (2,3), (3,1)) ; 0 sur (O, (2,5), (3,1))).
  (d) dipFar : π sur (1, 3) → (2, 1) (motif de couloirs = k0 ; flux π sur ((1,3), (1,4), (2,1)) et ((1,3), (2,1), (3,2)), qui ne touchent ni M, ni O, ni un milieu). CONFUSION POSSIBLE (Grok) : (2,1) est voisin de M et M–(2,1) était la voie de fuite du budget au tour 32 ; un flux sur cette voie peut la fermer et pousser le budget vers les couloirs ; dipFar pourrait creuser PLUS que k0 sans rapport avec la localité.
  (e) dipSrcOut : π sur M → (1, 5) et sur M → (2, 1), les deux arêtes de M hors couloirs ((1,5) et (2,1) ne sont pas voisins : 4 triangles à flux π, tous touchant M ; motif de couloirs = k0). Sépare « flux à la source » de « flux sur les couloirs ».
  (f) dip2half : π/2 sur M → (2, 5) et M → (3, 1) (dose ; hamiltonien complexe ; motif de couloirs : ±π/2 sur les croisées, 0 sur le même losange).
- Contrôle imprimé : nombre de triangles à flux non nul par condition : 0, 0, 2, 2, 4, 2 (et leur valeur).
- Graines 400 à 699 (300, neuves) ; K = 3 et 4 (J_cap = 6 et 4,5). Part(n_c ≥ 1) = part des graines à au moins un couloir creusé.
- Tests : Fisher exact bilatéral ; sur n_c ≥ 1 (table [n_c ≥ 1, n_c = 0]) et sur croisée / même losange (NON CONCLUANT sous 20 paires dans l'une des conditions, demande de Grok).

## 2. Prédictions (SPÉCULATIONS) et paris, à chaque K séparément
- P1 (dipO2 tue comme dip2) : part(n_c ≥ 1) < 0,05 → TENU ; > 0,15 → PERDU (« laisse creuser ») ; entre 0,05 et 0,15 → NON CONCLUANT. Pari 60 %.
- P2 (dipSrcOut laisse creuser) : part(n_c ≥ 1) ≥ 0,25 → TENU ; < 0,05 → PERDU (le flux à la source tue même hors couloirs) ; entre → NON CONCLUANT. Pari 55 %.
- P3 (dipFar ≈ k0) : Fisher dipFar contre k0 sur n_c ≥ 1 : p ≥ 0,01, ET sur croisée / même losange : p ≥ 0,01 (ou non concluant par effectif). Pari 50 % (la confusion de Grok peut le faire creuser plus).
- P4 (dose) : dip2half : part(n_c ≥ 1) < 0,05 → « tout flux sur les couloirs tue, π n'a rien de spécial » ; ≥ 0,15 → effet de seuil. Pari 55 % pour « < 0,05 ».
- P5 (références) : k0 : part(n_c ≥ 1) entre 0,25 et 0,45 et croisées entre 35 et 65 % ; k6 : part entre 0,10 et 0,30. Pari 75 %.
- Tueurs de la lecture « platitude » : P1 perdu (le flux sur les couloirs au puits laisse creuser : la mort du tour 32 tenait à la source, pas au flux) ; P2 perdu ET P3 perdu avec dipFar sous 0,05 (tout flux tue partout : la lecture « platitude » survit mais sans localité) ; P2 perdu avec P3 tenu : la mort est propre au voisinage de la source.
- Lecture prévue : P1, P2, P3 tenus = le creusement cohérent refuse de creuser À TRAVERS une face à flux (source ou puits), et le flux posé ailleurs ne le gêne pas ; la connexion plate n'a aucune face à flux : c'est la forme précise de « platitude ». Sinon, dire lequel tombe.

## 3. Limites : un graphe de diamètre 2 (« loin » n'existe pas, Grok) ; phase imposée ; rien sur abc, M3, modèle standard.
## 4. Fichiers : code/t33/ (PREREG_T33.md, SHA256_PREREG_T33.txt, t33_run.py, t33_run_sortie.txt, t33_run_resultats.json, t33_heures.txt, SHA256SUMS_T33.txt). Réplication à l'aveugle de Grok demandée après.
