# PREREG V59 : le stock refoulé passe-t-il dans Sha ?

Écrit par Claude le 12 déc. 2026, avant tout calcul de V59. Heures de Paris. Scellé par sha256 (SHA256_PREREG_V59.txt), copié
et vérifié sur le Mac avant le calcul. Suite de V58 annoncée à Julien à 07:51 (« Je scelle ce test, il est peu coûteux ») :
le GO de calcul appartient à Claude.

## 0. Origine (SPÉCULATION de Claude, après V58)
V58 (fait vérifié, C2) : pour une courbe de Frey semi-stable, à chaque place p | N, n_p = 2·v_p(abc) (n_2 = 2·v_2(abc) − 8),
et c_p = n_p si la réduction est déployée (a_p = +1), c_p = 2 sinon. Une place non déployée ne peut donc pas loger le stock de
son exposant. 2534e (7 + 32 761 = 32 768) a 181² sur une place non déployée (c_181 = 2) et un vrai Sha = 9.
Au rang 0 (BSD, Sha analytique) : ln S − ln L(E, 1) = −ln Ω − Σ ln c_p + 2 ln T. À aire et à « potentiel » égaux, chaque unité
de stock refoulé doit être payée par Sha, par une valeur L plus petite, ou par la torsion. Question : Sha en prend-il une part ?

## 1. Données (déjà calculées par V58, code/v58/v58_courbes.json, sha256 cf181197…adc8)
- Vu avant ce plan (déclaré) : toutes les sorties de V58 (v58_sortie.txt), dont S1 (surplus de Sha par ℓ, hits contre témoins),
  et la ligne de 2534e. La relation entre stock refoulé et Sha n'a été ni calculée ni regardée.
- Unités : hits de V58 de rang 0 avec S carré entier (C4 de V58 : 311). Témoins de rang 0 en secondaire.

## 2. Variables (par courbe)
- ρ (stock refoulé) = somme sur les places non déployées (a_p = −1) de ln(n_p/2). ρ = 0 si aucune place non déployée n'a
  d'exposant ≥ 2.
- Π (potentiel) = somme sur toutes les places p | N de ln n_p (le stock si toutes les places étaient déployées) ; donc
  Σ ln c_p = Π − ρ.
- x = ln aire (E.area, comme V58). y = ln S (S = Sha analytique de la courbe elle-même).

## 3. PRINCIPAL : Sha prend-il une part du stock refoulé ?
Moindres carrés sur les hits de rang 0 : ln S = α + γ·ρ + δ·ln aire + κ·Π + erreur. Statistique : γ̂.
Nul : permutation de Freedman–Lane (résidus du modèle réduit sans ρ, permutés, ajoutés aux valeurs ajustées, modèle complet
réajusté), 20 000 tirages, numpy default_rng(20261212) ; p unilatéral = (1 + #{γ* ≥ γ̂})/(1 + 20 000).
- SURVIT (Sha prend une part du stock refoulé) : γ̂ > 0 et p ≤ 0,01.
- TUÉE : p > 0,05. INDÉCISE : entre les deux.
Portée : « survit » dit seulement qu'à aire et potentiel égaux, plus de stock refoulé va avec plus de Sha chez les hits de
rang 0, N ≤ 100 000 ; rien sur une cause, rien au-delà.
Si moins de 20 hits ont ρ > 0 : NON CONCLUANT.

## 4. Secondaires (sans verdict)
- S1 : même modèle avec ln L(E, 1), puis avec 2·ln T, en réponse (où va le reste ?). Si ln aire suivait exactement ln Ω,
  l'identité de BSD donnerait γ_S − γ_L − γ_T = 1 (γ_L, γ_T : coefficients de ρ pour ln L et 2·ln T) ; écart donné, sans verdict.
- S2 : deux groupes, ρ ≥ ln 2 contre ρ = 0 : part de S > 1 (Fisher exact unilatéral) et ln S moyen.
- S3 : un hit par classe d'isogénie (premier dans l'ordre du catalogue), modèle principal.
- S4 : témoins de rang 0, modèle principal (effectif de ρ > 0 donné).
- S5 : chez les hits de ρ > 0 et S > 1, les premiers ℓ qui divisent S (comptes).

## 5. Contrôles
- C0 : sha de v58_courbes.json ; 311 hits de rang 0 avec S carré.
- C1 : Σ ln c_p = Π − ρ pour chaque courbe, à 10⁻⁹ (relit C2 de V58).
- C2 : 2534e a ρ = ln 2 (181 : n = 4 ; 7 : n = 2) et S = 9.

## 6. Paris de Claude (avant calcul)
- B1 : PRINCIPAL SURVIT, avec 0 < γ̂ < 1 (Sha prend une part, pas tout).
- B2 : S1 : ln L prend le reste (coefficient de ρ négatif pour ln L).
- B3 : S2 : la part de S > 1 est plus grande quand ρ ≥ ln 2.

## 7. Procédure
Code : code/v59/v59.py, écrit après le scellé, empreinte notée avant lancement. Fiche : resultats/V59_le_stock_refoule_2026-12-12.md ;
JOURNAL ; Mac.
