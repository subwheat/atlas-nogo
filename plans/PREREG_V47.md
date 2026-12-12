# PREREG V47 : la forme des réseaux des courbes de Frey (11 déc. 2026, avant calcul)

Origine : message de Julien du 11 déc. 13:04 UTC (14:04 Paris), « Lattice is all you need » (réseaux entiers, idéaux, CM,
variétés abéliennes ; Poisson et Fourier ; + et × comme applications de réseaux), et son « Oui » de 14:29 (relayé) pour en tirer
une idée testable. Son affirmation sur RH est laissée de côté (invérifiable). Écrit par Claude.

## Trois idées folles (SPÉCULATIONS)
1. Forme à l'infini : τ = ω₂/ω₁ du réseau des périodes, réduit dans le domaine fondamental. Folle : les hits posent τ près des
   points CM. Pourquoi elle meurt sans test (algèbre de Claude, à vérifier en contrôle 1) : Δ > 0 pour une courbe de Frey, donc
   réseau rectangulaire, τ = i·t ; le changement d'échelle réel x → c·x envoie y² = x(x − a)(x + b) sur y² = x(x − λ)(x + 1 − λ),
   λ = a/c, et le tordu par −1 et le modèle minimal ne changent pas t réduit. La forme ne voit que a/c : rien de plus que le « + ».
2. Forme p-adique (testée ici) : en chaque premier impair p | N, réseau de Tate q^Z dans Q_p*, q = p^v·u, v = v_p(Δ_min) (le « × »),
   u unité qui dépend de la somme (le « + » : 1/j = (abc)²/(2⁸(a² + ab + b²)³) au signe près). Folle : les unités de Tate des hits
   sont « de Wieferich » (u^(p−1) ≡ 1 mod p²) plus souvent que celles des témoins de même N.
3. Réseau de Mordell–Weil (global) : les hits de rang 1 ont un régulateur anormalement petit à N égal. Plus cher (générateurs) :
   pas lancée.
La moins chère : 1 (une minute, morte par construction si le contrôle 1 passe). La moins chère qui peut vivre : 2.

## Données et témoins
Hits et témoins de V45 (code/v45/v45_resultats.json) : 184 hits (V43 : semi-stables, rang 0, N ≤ 100 000) et 278 témoins
(courbes de Frey de triplets non-hits, q′ < 0,85, même N, classe sans hit), 115 niveaux. Courbe : y² = x(x − a)(x + b) ou son
tordu par −1 (plus petit conducteur), modèle minimal (comme V43). Places : (courbe, p) pour p impair divisant N. Les hits et les
témoins d'un même N ont les mêmes premiers : appariement par construction.

## Mesures (PARI 2.19.1)
- q : période de Tate (E.tate sur Q_p, précision p^(v+40)) ; vérifier v_p(q) = v_p(Δ_min). u = q/p^v ; w = v_p(u^(p−1) − 1) ;
  W = 1 si w ≥ 2. Quotient de Fermat fq = ((u^(p−1) − 1)/p) mod p (descriptif).
- Contrôle 2 : W recalculé par l'unité de 1/j modulo p² doit être identique (q·j ≡ 1 mod q).
- Contrôle 1 : Re τ = 0 et t réduit de la courbe = t réduit de y² = x(x − λ)(x + 1 − λ), λ = a/c (écart relatif ≤ 1e-12).

## Statistique et critère tueur (idée 2)
- T = nombre de places de hits avec W = 1. Nul exact : dans chaque strate (N, p), étiquettes hit/témoin échangeables (loi de T =
  convolution d'hypergéométriques). P_sup = P(T ≥ T_obs).
- SURVIT si P_sup < 0,01 et T_obs/E(T) ≥ 1,5 ; TUÉE si P_sup > 0,05 ; INDÉCISE sinon.
- Secondaire (descriptif) : strates (N, p, k ≥ 2) avec k = v_p(abc) ; taux par premier contre 1/p ; p ≥ 17 regroupés.
- Si un contrôle échoue : c'est une erreur de Claude (algèbre ou code) à rapporter, pas un verdict.

## Paris de Claude (avant calcul)
- P1 : idée 2 TUÉE (P_sup > 0,05) ; taux proches de 1/p chez les hits comme chez les témoins. Raison : u est, modulo p², le carré
  d'un quotient de petits nombres lisses (algèbre de Claude : pour p | c, c = p^k·m, u ≡ (m/(16a))²(1 + c/a)), donc un quotient
  de Fermat sans raison d'être spécial.
- P2 : contrôle 1 réussi sur les 462 courbes. P3 : contrôle 2 réussi sur toutes les places.

## Fichiers
code/v47/v47_tate.py (script), ce PREREG, SHA256_AVANT_LANCEMENT_V47.txt ; sortie code/v47/v47_resultats.json et v47_sortie.txt.
