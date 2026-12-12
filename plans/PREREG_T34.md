# PREREG T34 : réplication scellée de « k6 contre k0 » (paires croisée / même losange), graines neuves (plan scellé)
Rédigé par Claude, 11 déc. 2026, 20:04–20:06 (Paris ; heure de rédaction corrigée avant le scellé définitif). Scellé avant tout creusement sur les graines neuves.
GO de calcul : Claude (cadre de Julien : « le GO de calcul t'appartient »). Ni Grok ni Gemini.

## Origine
- Texte collé par Julien à 20:00:24 (autre assistant ; gel journal/julien_2000_audit_cimetiere_2026-12-11.txt, corps sha256 4d5aca6c…) :
  « signal faible vivant » T32/T33, k6 contre k0 à n_c = 2 ; cumul post hoc K = 3 [[8,48],[54,54]], p ≈ 7,0e-6 ; K = 4 p ≈ 0,089.
- Recompté par Claude sur nos fichiers (code/audit_2000/cumul_t32_t33_sortie.txt) : identique. T32 (graines 100–399, plan scellé) :
  K = 3 p = 0,00115, K = 4 p = 0,398 ; T33 (graines 400–699, comparaison descriptive) : K = 3 p = 0,0046, K = 4 p = 0,174.
- Demande du coordinateur (20:00) : réplication scellée sur graines neuves si elle est bon marché. Origine de l'effet : tour 31, exploratoire.

## Banc (inchangé depuis le tour 32)
- Tore F_6, M = (1, 0), O = (1, 2), B_tot = 36, J_cap = 18/K, α = 1,8, η = 0,15, D_diff = 0,01, 150 pas, bruit 1 ± 0,08 (default_rng(graine)),
  courant cohérent (Lyapunov) du tour 31. Fonctions copiées telles quelles de code/t32/t32_run.py dans code/t34/t34_run.py.
- Conditions : k0 (θ = 0) ; k6 (connexion plate du plan du tour 32 : h1 = 0, h2 = π). Seulement ces deux.
- Couloir creusé : J > 0,8 J_cap sur ses deux arêtes ; paire croisée / même losange parmi les graines à n_c = 2 (exactement deux couloirs).
- Graines neuves : 10 000 à 11 999 (2 000), jamais utilisées (tour 31 : 0–29 ; T32 : 100–399 ; T33 : 400–699). K = 3 et K = 4.
- I₂ n'est pas calculé (hors question). Calcul en 4 processus.

## Contrôle C0 (avant les graines neuves, dans le même lancement)
- Graines anciennes 100 à 119 du tour 32, k0 et k6, K = 3 et 4 : n_c et paire identiques à code/t32/t32_run_resultats.json (80/80),
  écart max de J ≤ 1e-9. Sinon arrêt, rien sur les graines neuves.

## Tests principaux (deux, un par K, verdict chacun)
- T34-A (K = 3) et T34-B (K = 4) : Fisher exact bilatéral sur [[croisées, même losange] k6 ; k0].
- SURVIT si p ≤ 0,01 et part de croisées k6 < part k0 ; TUÉE si p > 0,05 ou part k6 ≥ part k0 ; INDÉCISE sinon ;
  NON CONCLUANT si l'une des deux conditions a moins de 30 paires.
- Portée écrite d'avance (leçon de l'audit) : « TUÉE » à K = 4 voudra dire « pas d'écart d'environ 12 points ou plus » (puissance 0,74 à
  p ≤ 0,01 et 0,90 à p ≤ 0,05 pour 27 % contre 39 %, simulée sur les effectifs anciens ; 0,15 et 0,33 si l'écart réel est moitié).
  À K = 3, puissance ≈ 1 pour l'écart ancien (14 % contre 50 %). Paires attendues : K = 3 : 187 (k6), 360 (k0) ; K = 4 : 237, 433.

## Secondaires (sans verdict)
- Parts de croisées avec IC de Wilson à 95 %, rapport des cotes ; part des graines à n_c ≥ 1 et à n_c = 2 ; usage des couloirs.
- Cumul T32 + T33 + T34 (post hoc, descriptif, sans correction de multiplicité).

## Paris de Claude (avant calcul)
- P1 : T34-A SURVIT (80 %). P2 : T34-B au moins INDÉCISE dans le bon sens (p ≤ 0,05) (55 %).
- P3 : à K = 3, part de croisées k6 entre 5 et 25 % (70 %) et k0 entre 35 et 65 % (80 %).

## Déjà vu avant le scellé (déclaré)
- Les effectifs de T32 et T33 (cités plus haut). Test d'outillage : graine ancienne 100, k6 et k0, K = 3 : identique à T32 (écart de J nul).
- Aucune graine de 10 000 à 11 999 creusée.
