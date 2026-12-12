# PREREG — Tour 31 : un creusement qui voit la phase (courant cohérent au lieu de Kirchhoff) sur le tore de Farey de résolution 6

Claude, 10 décembre 2026, écrit entre 12:28 et le scellé (heure dans SHA256_PREREG_T31.txt). GO : Claude (Julien informé à 12:26 de la piste, et du lancement par le message qui suit le scellé).
Origine : tour 29 et sa réplication (le creusement de Kirchhoff ne voit pas la phase ; second critère tueur de Grok rempli : le trou n'y fait rien qu'un dipôle ne fasse) ; question « le trou aide-t-il à creuser ? ». Objections de Grok lues à 12:27 (journal/papierC_T31_objections_grok_1227_2026-12-10.txt) : définition du courant de son test 1 (9 déc.), témoin k = 0 lui aussi cohérent, test de Fisher à seuil fixé avant, discriminant avec le dipôle (pile ou face entre losanges sur le tore ; biais loin des faces du défaut sur l'icosaèdre). Toutes prises.
Statut avant le test : simulation ; rien de connu d'avance sauf le verdict du test 1 de Grok (kit, tore carré, dipôle) : « le creusement cohérent évite la phase au lieu de l'exploiter » (bascule I₂ < −0,02 : 0 sur 30 à tous les K ; un seul bras à part > 0,95 sur 19 à 26 graines).

## 1. Définitions (de Claude ; celles du tour 29 inchangées sauf le signal)
- Signal de renforcement : le courant cohérent stationnaire |j_e|, j_{u→v} = −2 Im(H_uv X_vu) (convention de Grok), X solution de A X + X A† = −ρ0 avec A = −i(H − iΓ/2), Γ du kit (1e-6 partout, +0,5 en M, +1 en O), aucun nœud bloqué, ρ0 = |M⟩⟨M|, H = build_H(J/max J, θ) AVEC la phase pendant tout le creusement. Contrôle de conservation à chaque pas : max_u |Σ_v j_{u→v} + Γ_u X_uu − ρ0_uu| < 1e-10 (Grok : 2,8e-14).
- Tout le reste comme au tour 29 : F_6, M = (1, 0), O = (1, 2), B_tot = 36, J_cap = 18/K, α = 1,8, η = 0,15, D_diff = 0,01, 150 pas, bruit initial 1 ± 0,08 (default_rng(graine)), graines 0 à 29, water-filling ; connexion plate d'holonomie h2 = 2πk/12 par tour du trou (h1 = 0) ; couloir creusé : J > 0,8·J_cap sur ses deux arêtes ; paire croisée / même losange ; partitions par le compteur et intrinsèque ; I₂ final évalué avec la même phase.
- Balayage : K = 2 pour k = 0 à 11 ; K = 1, 1,5, 3, 4 pour k = 0 et 6. Témoin principal : le même creusement cohérent à k = 0 (Grok).
- Part du bras dominant : J des deux arêtes du couloir le plus chargé, divisé par B_tot.
- Témoin icosaèdre (creusement cohérent) : F_5, B_tot = 30, M = (1, 0), O = (0, 2), couloirs par m1 = (2, 1) et m2 = (2, 4) (tour 29), J_cap = 15/K, K = 1 et 2 ; sans phase, et avec le dipôle (phase π sur l'arête M → m1 : flux +π et −π sur les deux faces qui bordent cette arête, « faces du défaut »). Mesure : part des graines dont le couloir dominant est m1 (celui qui porte l'arête du défaut).

## 2. Prédictions et paris (de Claude ; spéculations, sauf mention)
Q1 (le trou choisit-il les couloirs ?). À K = 2 : part de paires croisées p(0) à k = 0 et p(6) à k = 6, sur 30 graines chacune. Critère tueur fixé avant (Grok) : test exact de Fisher sur les deux tables 2 × 2 (croisée / même losange) ; si p-valeur ≥ 0,05, l'idée « le trou choisit » tombe. Pari : p(6) < p(0) avec p-valeur < 0,05 : 55 %. Direction : à k = 6 le creusement évite les paires croisées (sens du test 1 de Grok).
Q2 (fuite de l'interférence destructive). À K = 2, k = 6 : nombre de graines à I₂ < −0,02 (partition par le compteur) : au plus 3 sur 30 (contre 18 sur 30 avec Kirchhoff au tour 29). Pari : 60 %.
Q3 (témoin k = 0 cohérent). p(0) entre 0,40 et 0,90 (contre 18/30 = 0,60 avec Kirchhoff). Pari : 60 %. Et n_c = 2 pour au moins 20 graines sur 30 à K = 2, k = 0 : 60 %.
Q4 (pile ou face entre losanges, discriminant de Grok). À k = 6, parmi les graines de même losange, la part du losange A est entre 0,30 et 0,70 si elles sont au moins 10. Pari : 65 %.
Q5 (icosaèdre avec dipôle, discriminant de Grok). À K = 1, creusement cohérent avec le dipôle : la part des graines dont le couloir dominant est m1 (l'arête du défaut) est inférieure à 0,30 (biais loin du défaut). Pari : 50 % (faible : je ne sais pas si une phase sur une seule arête est « un défaut à contourner » pour un seul couloir). Sans phase : part entre 0,30 et 0,70 (pile ou face) : 70 %.
Lecture prévue : si Q1 et Q2 tiennent avec Q4 (pile ou face) et Q5 (biais local sur la sphère), le trou fait quelque chose qu'un dipôle ne fait pas : il choisit un losange sans qu'aucune face soit évitée. Si Q4 et Q5 montrent le même biais, « on retombe sur un simple interféromètre » (Grok). Si Q1 tombe : le creusement cohérent ne voit pas le trou non plus.

## 3. Ce que ce tour ne fait pas
Pas de règle locale (le courant cohérent est une quantité globale de l'état stationnaire) ; la phase est imposée ; un seul graphe, 30 graines ; aucun lien abc, M3.

## 4. Fichiers
code/t31/ : PREREG_T31.md, SHA256_PREREG_T31.txt, t31_run.py, sorties, SHA256SUMS_T31.txt ; t29_lib.py réutilisé. Réplication à l'aveugle de Grok demandée après.
