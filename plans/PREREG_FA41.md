# PREREG FA41 : réplication indépendante du calcul « deux premiers mobiles »
Scellé le 13 13 déc. 2026, 13:38 (Paris), avant le grand calcul et avant d'ouvrir l'archive finale Atlas_abc_20261213_final.zip. Auteur : Claude. Demande : Julien (feu vert du 13 déc.), d'après la proposition ABC_replique_a_sceller.md de ChatGPT (IA).

## Question
Énumérer tous les a + b = c primitifs, 0 < a ≤ b, c ≤ N, et tous les couples (premier r sur b, premier s sur c), r ≠ s, avec b = u·r^k, c = v·s^ℓ, k, ℓ ≥ 2, pgcd(uv, rs) = 1, (rs)^13 ≤ c, et (a·u·v·r·s)^13 < K^13·c^10. K = 1 (résultat principal), K = 4 (contrôle secondaire). Les deux orientations sont couvertes puisque (r, s) est ordonné.

## Déjà vu (déclaré)
- Bilan final SUIVI.md de la nuit (0 certificat strict jusqu'à 2^299, 2 cas D < 4 : 23 + 3^26 = 2^15·77571589 et 8139 + 2^44·2461 = 7^14·63835), table par tranche.
- Premier zip (instantané de 01:03), dont le code de ChatGPT, lu ce matin : je sais qu'il parcourt des réduites de fractions continues. Je n'ai pas rouvert ce code pour écrire le mien.
- Note « Ce qu'on peut cartographier exactement » : son moteur passe par t = −B·A⁻¹ mod C et les réduites de t/C.
- Non ouvert : Atlas_abc_20261213_final.zip.

## Mon moteur (fa41.c, C + GMP) et sa preuve de couverture
Différences voulues : je développe r^k/s^ℓ directement (pas d'inverse modulaire), un seul développement par couple de puissances pour toutes les hauteurs (pas de découpage par tranche), premier passage sur les restes d'Euclide seuls.
1. pgcd(u, v) divise a et b, donc vaut 1. v/u − r^k/s^ℓ = a/(u·s^ℓ) > 0.
2. La condition donne a·u < K·c^(10/13)/(rs·v) = s^ℓ·K/(rs·c^(3/13)). Comme rs ≥ 6 et c^(3/13) ≥ 2^(3/13)·… on a rs·c^(3/13) ≥ 2K dans tous les cas traités (budget : c^(3/13) ≥ (rs)^3 ≥ 216 ; contrôles sans budget : K = 1, ou K = 4 avec c ≥ 4). Donc a/(u·s^ℓ) < 1/(2u²) : par Legendre, v/u est une réduite de r^k/s^ℓ, d'indice impair (au-dessus).
3. Pour la réduite d'indice i, |ρ − h_i/k_i| > 1/(k_i²(a_(i+1) + 2)), donc a_(i+1) > rs·c^(3/13)/K − 2.
4. Passe 1 : Euclide sur (s^ℓ, r^k mod s^ℓ), restes seuls. À l'étape j (pair), la réduite i = j − 1 a c > r^k·s^ℓ/(2x_j) ; le couple est marqué si le quotient a_j atteint ⌊rs·2^⌊3·cb/13⌋/K⌋ − 2, où 2^cb minore c. Arrêt quand b dépasse N à coup sûr.
5. Passe 2 (couples marqués) : toutes les réduites, plus la réduite de l'écriture longue, tests exacts en entiers GMP (positivité, a ≤ b, c ≤ N, budget, valuations exactes, primitivité, inégalité à la puissance 13).
6. Rejet préalable d'un couple : nécessaire (2K·r^k·s^ℓ)^13 > (rs)^13·cmin^16, cmin = max((rs)^13, s^ℓ, r^k + 1) ; appliqué prudemment par longueurs en bits.
Limites en bits : aucune (GMP) ; rs ≤ 2^23 tient dans un entier machine.

## Contrôles déjà faits (avant scellé, petits domaines seulement)
- Énumération directe (brute.py, sans rapport avec le moteur) jusqu'à c = 4 600 : sans budget et avec (rs)^2 ≤ c, K = 1 et K = 4 : listes identiques (4, 30, 3, 18 certificats). 3 + 125 = 128 retrouvé hors budget.
- Idem jusqu'à c = 20 000, K = 4, sans budget (38) et avec (rs)^2 ≤ c (25) : identiques.
- Moteur avec et sans la passe 1 (option noflag) pour N = 2^104 et 2^156, budget 13, K = 4 : listes identiques (2 cas, 0 strict).
Ces contrôles m'ont déjà montré les 2 cas connus jusqu'à 2^156. Ce qui reste inconnu de moi : mes listes au-delà de 2^208.

## Grand calcul
- Paramètres : fa41 Nbits 13 4 0 4 r (4 processus, r = 0..3), Nbits = 260 (j = 20) puis 299 (j = 23). Les listes pour Nbits = 260 doivent être incluses dans celles de 299.
- Règle d'arrêt : cible j = 23. Si le calcul à 299 ne finit pas, seule la couverture c ≤ 2^260 est annoncée.
- Sorties : liste triée des tuples (a, b, c, r, k, u, s, ℓ, v, strict) rangée par tranche 2^(13(j−1)) < c ≤ 2^(13j), nombre de certificats et de triplets distincts par tranche et par seuil. Empreintes des sorties prises avant d'ouvrir l'archive.
- Toute correction de code : nouvelle version, nouveau scellé, recalcul.

## Comparaison (après)
Ouvrir l'archive finale, comparer domaine par domaine les listes exactes (K = 1 et K = 4) pour j = 3..23. Les compteurs d'itérations ne sont pas comparables. Verdict « concorde » ssi les listes sont identiques sur chaque tranche ; sinon localiser la première tranche divergente.

## Paris de Claude
1. Listes identiques à celles de la nuit sur j = 3..23 : oui.
2. Aucun cas D < 4 au-delà de 2^78 : oui (modèle aléatoire de FA37 : 0,03 attendu).
3. Aucun certificat strict : oui.

## Empreintes des sources
- fa41.c : 4dd256ea813345007d0c210d1f2e4dc842ab5276db35db256ad42fd0b9b9506a
- brute.py : b24fdf87484c595b0ae95fc43fee7a304b108c210d47875baa0a9e630381fe56
- cmp.py : 2558479b3c90a3575dc3387b479193aa7df1045171aad9ece45a18f92ffe0bf8
