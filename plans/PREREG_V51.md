# PREREG V51 : creuser le codec graine (11 déc. 2026, avant calcul sur les nouvelles plages)

Origine : V50. Julien, 19:49 Paris (relayé) : « Ok creuse la piste codec graine ». Priorité à l'idée 3 (D3, SURVIT en V50),
puis l'idée 1 (D1, INDÉCISE en V50) refaite proprement. Écrit par Claude, sans Grok ni Gemini. SPÉCULATIONS.

## Outil (vérifié avant ce plan, sur les données anciennes seulement)
v51_hits.py (sha256 ci-dessous dans SHA256SUMS) : recensement exact des hits ; il redonne le catalogue V40 à l'identique
(1 269 triplets, diff vide, 2,8 s). Aucun hit au-delà de 10^6 n'a été calculé avant ce scellé.

## Idée 3 · Zêta du hit (D3)
Nouvelle plage : c de 10^6 à 3·10^7 (recensement exact avec v51_hits.py).
- Statistique : pentes MCO de ln N(X) sur ln X, X ∈ {2^20, 2^21, 2^22, 2^23, 2^24, 3·10^7} ; observé N_obs, nul N_nul (même
  « radical seul » que V50 : a, b, c indépendants, loi de d = ln rad m − ln m par bande dyadique, a exacts jusqu'à 255, puis
  huitièmes d'octave, pas W = 0,01). σ : bootstrap des hits de la plage (2 000, graine 51). On ajuste sur les seuls comptes
  au-delà de 10^6 : N(X) − N(10^6).
- Contrôles (avant verdict) :
  K1 (petits c, données anciennes) : même écart en V50 mais ajusté sur X ∈ [2^16, 10^6] seulement.
  K2 (définition) : hits forts H1 : q = ln c / ln rad(abc) ≥ 1,1 (seuil du nul : ln rad a′ + ln rad b′ < ln c / 1,1 − ln rad c),
      sur la nouvelle plage.
  K3 (résolution du nul) : W = 0,005 et seizièmes d'octave, sur la nouvelle plage.
- Verdict : SURVIT si α_obs − α_nul < −3σ sur la plage principale ET de même signe avec |écart| > 2σ dans K1, K2 et K3 ;
  TUÉE si |α_obs − α_nul| < 2σ sur la plage principale ; INDÉCISE sinon.

## Idée 1 · Places indépendantes (D1), refaite
Nouvelle plage : c de 30 001 à 50 000, tous les triplets premiers entre eux a < b. Même machine que V50 (v50_d1.py), cellules
(bande dyadique de c × bande dyadique de a), pas 0,002.
- Contrôle C1 corrigé : événement e_2 + e_3 + e_5 > 2,1 (valeur jamais atteinte exactement : on le vérifie). Doit donner
  |L_C1 − 1| ≤ 0,05, sinon INDÉCISE.
- Secondaire : nul « trois termes indépendants » (a, b, c gardent leur vecteur), lift L_T.
- Verdict : SURVIT si p de Poisson < 10^-3 ET L hors de [0,8 ; 1,25] ; TUÉE sinon.

## Paris de Claude (avant calcul)
- Q1 : D3 SURVIT sur la nouvelle plage, avec un écart plus petit qu'en V50 (en valeur absolue).
- Q2 : D1 SURVIT avec L entre 0,15 et 0,4 ; L_T entre 0,3 et 0,7.
- Q3 : K2 (hits forts) garde le signe négatif.
