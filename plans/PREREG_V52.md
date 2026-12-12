# PREREG V52 : la « dérivée » du manque de hits, de l'addition à la multiplication (11 déc. 2026, avant calcul)

Origine : V51 (les hits sont plus rares que si a, b, c avaient des radicaux indépendants ; le rapport observé / nul R baisse
avec X). Julien, 21:00 Paris (relayé) : « Fou ». Écrit par Claude, sans Grok ni Gemini. Tout est SPÉCULATION.

## Définition gelée
Famille à un paramètre entier t ≥ 0 : c = a + b + t·a·b, 1 ≤ a < b. Pour t ≥ 1 : t·c + 1 = (t·a + 1)(t·b + 1), une relation
multiplicative décalée. t = ∞ : c = a·b (limite multiplicative). pgcd(a, b) = 1 entraîne a, b, c deux à deux premiers entre eux
pour t fini.
- Hit : pgcd(a, b) = 1 et rad(abc) < c (pour t = ∞ : rad(a)·rad(b)·rad(c) < c, soit rad(c)² < c).
- Nul « radical seul » (celui de V50 et V51) : pour chaque paire (a, b) avec c ≤ X, sans condition de pgcd,
  P = P(d_a′ + d_b′ < ln c − ln rad c − ln a − ln b), d = ln rad m − ln m tiré dans la loi de la bande dyadique de a (de b),
  pas 0,01. Paire par paire (exact) pour t ≥ 1 et t = ∞ ; pour t = 0, les valeurs de V50 (v51_d3_rejeu_v50 : X = 10^6).
- R_t(X) = N_obs / N_nul. « Dérivée » : s_t = d ln R_t / d ln X, pente entre X = 10^5 et 10^6.
- t ∈ {0, 1, 2, 4, 8, ∞}. Pour t = 0 à X = 10^5 : même machine que V50 (v51_d3.py, comptes cumulés).

## Test tueur
Idée folle : le manque vient de l'addition ; la structure multiplicative le lève.
- SURVIT si R_1(10^6) > 1,5·R_0(10^6) (hors bruit de Poisson à 99 %) ET R_∞(10^6) > R_1(10^6).
- TUÉE si R_1(10^6) ≤ 1,5·R_0(10^6), ou si l'intervalle de Poisson à 99 % de R_1 contient 1,5·R_0.
- Descriptif : s_t pour chaque t.

## Contrôle sage (lu avant ce plan, sans calcul)
Robert–Stewart–Tenenbaum (Conjecture A) bornent c en fonction de rad(abc) point par point ; leur heuristique suppose rad(a + b)
« statistiquement indépendant » de rad(a) et rad(b) : c'est notre nul. Ils ne donnent pas de loi de comptage N(X) (vérifié
aussi chez Martin–Miao, arXiv 1409.2974). En revanche Bernert, Browning, Lichtman, Teräväinen (arXiv 2410.12234) démontrent
sans condition que le nombre de hits est un O(X^0,65) au plus pour λ < 1 (et une borne en X^((23λ+3)/40 + ε) pour λ ≤ 2,
exposant relu dans une extraction abîmée), sous la borne triviale ≈ X^(2/3) (de Bruijn, résumée par le blueprint
b-mehta.github.io/ABC-Exceptions). Donc un manque en puissance de X par rapport au comptage trivial est un THÉORÈME (borne
supérieure). Ce qui reste à voir : sa taille mesurée et son lien avec l'addition.

## Paris de Claude (avant calcul)
- R1 : SURVIT (R_1 nettement au-dessus de R_0, R_∞ encore au-dessus).
- R2 : s_0 < 0 (le manque grandit avec X) et s_∞ ≥ 0.
