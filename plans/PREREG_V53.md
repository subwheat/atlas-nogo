# PREREG V53 : le saut de V52 (t = 0 → t = 1) survit-il à un nul qui respecte la primalité mutuelle ? (plan scellé avant tout calcul)

Rédigé par Claude le 11 déc. 2026 entre 21:57 et 21:59:40 (Paris), après les objections de Grok. Calcul principal : Grok, après GO ;
réplication indépendante : Claude. Tout ce qui n'est pas marqué RÉSULTAT est SPÉCULATION.

## Origine (textes gelés)
- 21:37:54 : texte collé par Julien (autre assistant), piste 2 : « ajouter un nul copremier (pgcd(a,b) = pgcd(a,c) = pgcd(b,c) = 1
  à distribution de tailles fixée) ». 21:39:58, Julien : « Oui demande à grok de le faire ». Lecture du coordinateur (ses mots) : Grok
  calcule le nul copremier pour V51/V52, plan scellé avec Grok, puis réplication. Gel : journal/julien_2137_2139_pistes_kill_nul_copremier_2026-12-11.txt (sha256 98421628…).
- Suggestion de Claude à Grok, envoyée 21:53:00 : journal/papierC_V53_suggestion_grok_ENVOYEE_2153_2026-12-11.txt (corps b1ba54e6…).
- Objections de Grok, lues 21:56 : journal/papierC_V53_objections_grok_lues_2156_2026-12-11.txt (a4328f5f…). Acceptées : (1) nul local
  en 2 et 3, secondaire obligatoire ; (2) contrôle C4 de l'approximation φ(c)/c ; (3) C2 lu aussi au seuil confortable de 2 % ;
  (5) réserve d'erreur de modèle. Grok part de nos effectifs N_obs ; nos deux scripts de référence lui sont collés avec le GO.

## Rappel (RÉSULTATS de V52 : code/v52/, resultats/V52_derivee_addition_multiplication_2026-12-11.md)
| t | N_obs 10^5 | N_obs 10^6 | N_nul V52 10^5 | N_nul V52 10^6 | R 10^6 |
|---|---|---|---|---|---|
| 0 | 419 | 1 269 | 3 913,954 | 16 238,917 | 0,0781 |
| 1 | 82 | 229 | 316,935 | 929,678 | 0,2463 |
| 2 | 106 | 238 | 369,658 | 1 097,008 | 0,2170 |
| 4 | 99 | 241 | 307,723 | 903,927 | 0,2666 |
| 8 | 84 | 199 | 238,245 | 733,365 | 0,2714 |
R_1/R_0 = 3,15. Verdict scellé de V52 : SURVIT. N_obs est repris tel quel (hits : pgcd(a, b) = 1, a < b, rad(a)·rad(b)·rad(c) < c).

## Définitions communes (gelées)
- X = 10^6 ; d(m) = ln rad(m) − ln m ; W = 0,01 ; indice k = round(−d/W) borné à [0, 2000] ; bandes j = floor(log2 m), 0 ≤ j ≤ 19,
  bande j = [2^j, min(2^(j+1), X + 1)).
- Poids d'une paire (a, b, c) sous une loi de (D_A, D_B) : y = ln c − ln rad(c) − ln a − ln b ; k0 = floor(−y/W) ; w = 1 si k0 < 0,
  sinon w = P(k_A + k_B > k0) (= 1 − F(k0), F cumul de la convolution des deux lois d'indices).
- t = 0 : machine à huitièmes d'octave de code/v51/v51_d3.py (NSUB = 8, QTHR = 1, X0 = 0 ; c non sans facteur carré ; a ≤ 255 exact ;
  cases [2^(s/8), 2^((s+1)/8)), a < c − a, a représentatif au milieu, bande de A' = bande de la borne basse). t = 1, 2, 4, 8 : paire
  par paire comme code/v52/v52_famille.py (b > a, c = a + b + t·a·b ≤ X).
- P0 = {2, 3, 5, 7, 11, 13} ; signature s(m) = {p ∈ P0 : p | m}. Pour chaque bande j et chaque s : π_j(s) = part de la bande,
  f_{j,s} = loi de k restreinte à la signature.

## Quatre nuls
- N_V52 : le nul de V52 (toutes paires, lois de bande non conditionnées). Sert au contrôle C0.
- N_A (descriptif) : paires premières entre elles seulement, lois non conditionnées.
- N_cop (PRINCIPAL) : paires premières entre elles seulement ; (s_A, s_B) tiré avec poids π_{j(a)}(s_A)·π_{j(b)}(s_B), restreint à
  s_A ∩ s(c) = ∅, s_B ∩ s(c) = ∅, s_A ∩ s_B = ∅, renormalisé ; D_A ~ f_{j(a),s_A}, D_B ~ f_{j(b),s_B} indépendants. Premiers > 13 non
  conditionnés (approximation déclarée).
- N_loc (SECONDAIRE OBLIGATOIRE, objection 1 de Grok) : comme N_cop, avec les poids multipliés par ρ_2·ρ_3, où pour p ∈ {2, 3} :
  ρ_p(e_A, e_B) = λ_p(e_A, e_B) / κ_p(e_A, e_B), e_X = 1 si p ∈ s_X ;
  λ_p = loi uniforme sur les solutions (x, y) ∈ (Z/p)² de x + y + t·x·y ≡ c (mod p), (x, y) ≠ (0, 0), lue sur (x ≡ 0, y ≡ 0) ;
  κ_p = loi copremière indépendante : si p | c, (0,0) seul ; sinon (0,0) : (p−1)/(p+1), (1,0) et (0,1) : 1/(p+1).
  Table (ordre (0,0), (1,0), (0,1)), calculée par comptage des résidus (lois_locales.py) :
  p = 2 : c pair → ρ = (1, 0, 0) pour tout t ; c impair, t ∈ {0, 2, 4, 8} → ρ = (0, 3/2, 3/2) ; c impair, t = 1 → ρ = (1, 1, 1) ;
  (t = 1 et c pair : aucune paire première entre elles).
  p = 3 : 3 | c → (1, 0, 0) ; t = 0, c ≢ 0 → (2/3, 4/3, 4/3) ;
  t = 1 : c ≡ 1 → (0, 2, 2), c ≡ 2 → (6/5, 4/5, 4/5) ; t = 2 : c ≡ 1 → (6/5, 4/5, 4/5), c ≡ 2 → (0, 2, 2) ;
  t = 4 : c ≡ 1 → (0, 2, 2), c ≡ 2 → (6/5, 4/5, 4/5) ; t = 8 : c ≡ 1 → (6/5, 4/5, 4/5), c ≡ 2 → (0, 2, 2).
  Premiers 5 à 13 : loi copremière (comme N_cop). Premiers > 13 : non conditionnés.
- À t = 0, dans les cases d'octave, le poids est multiplié par l'effectif × φ(c)/c pour N_A, N_cop et N_loc (approximation
  contrôlée par C4) ; pour a ≤ 255, seulement les a avec pgcd(a, c) = 1.
- Sorties : N et R = N_obs / N pour chaque nul, t ∈ {0, 1, 2, 4, 8}, x ∈ {10^5, 10^6}. t = ∞ exclu (c = ab partage ses premiers).

## Critères (scellés)
- PRINCIPAL : K = R_1_cop(10^6) / R_0_cop(10^6), incertitude poissonienne sur N_obs seulement, σ(ln K) = √(1/229 + 1/1 269) = 0,0718.
  TUÉE si K < 1,303 (IC à 95 % entièrement sous 1,5) ; SURVIT si K > 1,727 (IC entièrement au-dessus) ; INDÉCISE sinon.
- SECONDAIRE OBLIGATOIRE : K_loc = R_1_loc(10^6) / R_0_loc(10^6), mêmes seuils.
- Lecture combinée (scellée) :
  K et K_loc SURVIT : le saut survit à la primalité mutuelle (premiers ≤ 13) et aux lois locales en 2 et 3.
  K TUÉE, K_loc SURVIT : la mort sous le nul copremier vient de son biais local déclaré ; le saut survit au nul local.
  K SURVIT, K_loc TUÉE : le saut survit à la primalité mutuelle, mais s'explique par les lois locales de l'équation en 2 et 3.
  K et K_loc TUÉE : le saut s'explique par la primalité mutuelle, et les lois locales en 2 et 3 ne le font pas revenir.
  Toute INDÉCISE est rapportée telle quelle.
- Portée de « TUÉE » : ces nuls seulement (premiers ≤ 13, lois locales en 2 et 3, bandes dyadiques, c exact), à X = 10^6 ; rien
  au-delà de 10^6, rien sur les lois locales en 5 à 13, rien sur l'addition « globale ».
- S1 : le manque à t = 0 disparaît si R_0 ∈ [2/3 ; 3/2] (lu pour N_cop et pour N_loc).
- S2 : plateau t = 1 à 8 tenu si max/min des R_t(10^6) ≤ 1,5 (pour N_cop et pour N_loc).
- S3 (descriptif) : K et K_loc à 10^5 (σ(ln K) = √(1/82 + 1/419) = 0,121, seuils 1,184 et 1,901).
- Décomposition (descriptif) : N_V52 → N_A → N_cop → N_loc, pour chaque t.

## Contrôles (lus avant les R)
- C0 : N_V52 recalculé = tableau ci-dessus à 0,1 % près (chaque t, chaque x).
- C1 : pour chaque bande, Σ_s π_j(s)·f_{j,s} = f_j (écart maximal < 1e-12).
- C2 : convergence de N_cop : P0 = {2, 3, 5, 7} contre P0 = {2, …, 13} : |ΔR/R| < 5 % pour chaque t à 10^6 (au-dessus de 2 % :
  « limite », noté).
- C3 : Monte-Carlo (graine 53) : 100 paires à t = 0 (a ≤ 255) et 100 à t = 1, tirées au hasard parmi les paires premières entre elles
  de poids w_cop ≥ 10^−3 ; pour chacune 10^5 tirages directs de A' et B' dans leurs bandes avec pgcd(A', c) = pgcd(B', c) =
  pgcd(A', B') = 1 (tous les premiers), événement d(A') + d(B') < y ; somme des fréquences à ±10 % de la somme des w_cop.
- C4 : 2 000 couples (c, case) tirés au hasard (graine 53) parmi les cases d'octave du nul t = 0 (case non vide) : effectif exact des a
  de la case premiers avec c contre effectif × φ(c)/c ; |Σ w_cop·(exact − approché)| / Σ w_cop·exact < 1 %.
- C0 ou C1 en échec : pas de verdict (erreur de code). C2, C3 ou C4 en échec : verdict « sous réserve d'erreur de modèle ».

## Qui calcule, concordance
- Grok calcule après le GO, avec son code. Claude réplique avec son propre code (nouveau pour les mélanges de signatures et ρ ;
  machine de v51/v52 pour le reste). Concordance : |ΔR/R| < 1 % pour chaque nul et chaque t à 10^6 entre les deux calculs ;
  sinon, cause trouvée et déclarée avant tout verdict.
- Aucun calcul de N_A, N_cop, N_loc sur les vraies données avant ce scellement. Essai à blanc autorisé seulement pour la syntaxe
  (X = 2^12, sortie limitée à C1 et aux erreurs), déclaré.

## Paris de Claude (avant tout calcul ; SPÉCULATION)
- R_0_cop entre 0,15 et 0,35 ; R_1_cop entre 0,35 et 0,8 ; K entre 1,6 et 3 ; verdict principal SURVIT ou INDÉCISE, pas TUÉE.
- R_0_loc < R_0_cop (le nul local rend à t = 0 de la ressource en 2 et 3) ; K_loc > K ; verdict secondaire SURVIT.
- S1 non (pour les deux nuls) ; S2 tenu ; C2, C3, C4 passent.
