# PREREG V50 : trois idées du codec graine sur les hits abc (11 déc. 2026, avant calcul)

Origine : audit de painkiller (codec graine, « une zêta par phénomène », fichier
papier_C/audit_painkiller/AUDIT-PAINKILLER-CODEC-GRAINE-2026-12-11.md). Julien, 19:14 Paris (relayé) : « Lance les trois ».
Écrit par Claude. Pas de Grok ni de Gemini. Les trois idées sont des SPÉCULATIONS.
Données : catalogue exact V40 (1 269 hits rad(abc) < c, c ≤ 10^6, pgcd 1, a < b ; sha256 00046171…), recompté par le code.
Seul test de fumée vu avant ce plan : temps PARI sur 3 courbes de Frey (0,01 à 0,12 s), aucun observable regardé.

## Idée 1 · Dénombrement : les places partagent-elles le radical ? (D1)
Identité exacte : ln c − ln rad(abc) = Σ_p e_p − ln(ab), avec e_p = (v_p(abc) − 1)·ln p si p | abc, 0 sinon.
Hit ⇔ Σ_p e_p > ln(ab).
- Population : tous les triplets premiers entre eux a + b = c, a < b, c ≤ 30 000 (234 hits).
- Composantes : e_2, e_3, e_5, e_7, e_11, e_13 et le reste e_R = Σ_{p ≥ 17} e_p.
- Cellules : bande dyadique de c × bande dyadique de a.
- Nul « places indépendantes » : dans chaque cellule, les 7 composantes tirées indépendamment selon leurs lois marginales
  empiriques de la cellule ; seuil ln(ab) gardé triplet par triplet. Compte attendu μ = Σ P_nul(Σ e > ln ab) (histogrammes,
  pas 0,002).
- Lift L = observé / μ. Contrôle C1 (doit passer, sinon INDÉCISE) : même machine sur l'événement e_2 + e_3 + e_5 > ln 8
  (indépendance des petites places attendue par les restes chinois) : |L_C1 − 1| ≤ 0,05.
- Verdict : SURVIT (les places partagent une ressource globale) si l'observé sort de l'intervalle de Poisson bilatéral à 0,001
  autour de μ ET |L − 1| ≥ 0,2 ; TUÉE sinon.
- Descriptif : L par bande de c.

## Idée 2 · Infinitésimal : la dérivée en β (D2)
Poids exp(β·q), q = ln c / ln rad(abc). Identité : d/dβ E_β[O] en β = 0 = Cov(O, q).
- Population : 6 000 triplets tirés uniformément (graine 50, sans remise) parmi tous les triplets premiers entre eux
  a < b, c ≤ 2 000.
- Courbe de Frey y² = x(x − a)(x + b), modèle minimal (PARI 2.19.1). Observables : O1 = ln Ω (= ln(ellbsd·T²/∏c_p)),
  O2 = ln ∏c_p, O3 = ln L* (L* = terme dominant L^(r)(E,1)/r! de ellanalyticrank), O4 = rang analytique r.
  Contrôles de hauteur : ln N, ln|Δ_min|.
- Dérivée brute : Cov(O, q). Dérivée « sans hauteur » : corrélation partielle de O et q après régression (MCO) de chacun sur
  (1, ln N, ln|Δ_min|) ; z de Fisher.
- Verdict (sur O3, la seule quantité globale) : SURVIT si |z| ≥ 3 ; TUÉE si |z| < 2 ; INDÉCISE sinon.
- Descriptif : signes de O1, O2 comparés à V48 (hits : ω plus petit, ∏c plus grand, L′ identique).

## Idée 3 · Zêta du hit contre zêta du radical seul (D3)
- Observé : N_hit(X) = #{hits, c ≤ X}, X = 2^k (k = 12…19) et 10^6. Exposant α_obs = pente MCO de ln N_hit sur ln X sur
  X ∈ [2^12, 10^6] (abscisse de convergence de Σ_{hits} c^(−s)). Erreur : écart type de la pente par rééchantillonnage
  bootstrap des hits (2 000 tirages, graine 50).
- Nul « radical seul » : a, b, c traités comme des entiers indépendants qui ne gardent que leur taille et la loi de leur radical.
  Pour chaque c ≤ 10^6 et a < c/2 regroupés par huitièmes d'octave de a : P_nul = P(ln rad a′ + ln rad b′ < ln c − ln rad c),
  a′ tiré dans la loi de d = ln rad m − ln m des entiers m de la même bande dyadique que a (translatée à ln a), b′ de même autour de
  ln(c − a). Primalité entre eux ignorée (facteur constant, sans effet sur l'exposant). N_nul(X) cumulé, α_nul même pente.
- Verdict : SURVIT (la zêta du hit n'est pas celle du radical) si |α_obs − α_nul| > 3·σ ; TUÉE si < 2·σ ; INDÉCISE sinon.
- Descriptif : N_obs / N_nul par bande (la « fluctuation »).

## Paris de Claude (avant calcul, SPÉCULATIONS)
- P1 : D1 TUÉE, L entre 0,7 et 1,3 (les restes chinois rendent les places presque indépendantes à taille fixée).
- P2 : D2 TUÉE pour O3 ; O1 fortement lié à q même après contrôle (Ω est la place à l'infini, donc local).
- P3 : D3 SURVIT, le nul indépendant donne un exposant différent (il ignore a + b = c).
