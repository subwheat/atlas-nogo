# PREREG V54 : V50 (idée 3) et V51 (idées 1 et 3) relues sous le nul copremier N_cop de V53 (12 déc. 2026, avant calcul)

Origine : V53 a tué le saut de V52 avec N_cop et noté que V50 D3 et V51, lus contre un nul sans primalité mutuelle, sont à
refaire. Julien, 05:56 Paris (relayé) : « Oui ». Écrit par Claude, sans Grok ni Gemini. Lectures = SPÉCULATIONS.

## Ce qui est déjà connu avant ce plan (déclaré)
- V53 (résultat) : R_cop(t = 0) = 1,463 à X = 10^5 et 1,469 à X = 10^6 (P0 ≤ 13). Ce plat est vu avant les paris.
- Calibration (données anciennes, avant ce scellé) : v54_ncop_t0.py (copie de la partie t = 0 de v53_calcul.py, sha256 663a6deb…,
  lignes marquées V54 seules changées) redonne N_cop(10^5) = 286,338 et N_cop(10^6) = 863,880, identiques à V53
  (v54_calibration_X1e6_P13.json). Aucune valeur de N_cop au-delà de 10^6, ni à P0 ≤ 7 sur la grille, n'a été regardée.

## Nul
N_cop de V53 à t = 0, sans changement (paires premières entre elles, signatures en {2, …, 13} disjointes, φ(c)/c dans les cases
d'octave, premiers > 13 non conditionnés). Comptes cumulés N_cop(X) sur la grille 2^10 … 2^24, 30 000, 50 000, 10^5, 10^6, 3·10^7.
Deux passages : X_max = 10^6 (pour V50) et X_max = 3·10^7 (pour V51), chacun à P0 ≤ 13 (principal) et P0 ≤ 7 (erreur de modèle).
Hits : catalogue V40 (c ≤ 10^6) et v51_hits_c3e7.txt (c ≤ 3·10^7), recomptés.

## T1 · V50 D3 relue (exposant 0,52 contre 0,67)
Pentes MCO de ln N sur ln X, X ∈ {2^12, …, 2^19, 10^6} (passage 10^6) ; écart Δ = α_obs − α_cop ; σ bootstrap des hits (2 000,
graine 54) ; erreur de modèle δ = |α_cop(P0 ≤ 13) − α_cop(P0 ≤ 7)|.
SURVIT si Δ < −3σ et |Δ| > 2δ ; TUÉE si |Δ| < 2σ ; INDÉCISE sinon.

## T2 · V51 idée 3 relue (le manque grandit avec c)
Même règle, sur les comptes CUMULÉS (sans soustraction : défaut de V51 corrigé), X ∈ {2^20, …, 2^24, 3·10^7} (passage 3·10^7).
Descriptif : R_cop(X) sur toute la grille.

## T3 · V51 idée 1 relue (manque plus fort à grands c)
K1 = R_cop(30 000 < c ≤ 50 000) / R_cop(c ≤ 30 000), avec les incréments de N_cop (passage 10^6) ; hits 42 et 234 ;
σ(ln K1) = √(1/42 + 1/234) = 0,168. SURVIT (le manque grandit) si K1·e^(1,96σ) < 1 ; TUÉE sinon.
Remarque (raisonnement, pas un test) : le nul « places indépendantes » de D1 tire des économies e_p par premier, sans dire quel
terme est divisible ; il ne viole pas la primalité mutuelle comme le nul de V52. Le nul « trois termes indépendants », lui, la viole.

## Paris de Claude (avant calcul)
- T1 TUÉE (le plat de V53 entre 10^5 et 10^6 le laisse prévoir).
- T2 TUÉE ou INDÉCISE, pas SURVIT.
- T3 TUÉE.
