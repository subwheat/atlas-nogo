# Verrous formels de l'atlas (Lean 4 + Mathlib)

Ce dossier contient les preuves vérifiées par machine. Un verrou formel ne remplace pas une fiche : il certifie un énoncé précis cité par une fiche.

## FA26 : le théorème 1/p (Lucas–Wieferich)

Fichier : `AtlasLean/LucasWieferich.lean`. Aucun `sorry`. Axiomes utilisés : `propext`, `Classical.choice`, `Quot.sound` (les trois axiomes standard de Lean).

Énoncé vérifié (`lucas_wieferich_count`). Soit p un premier impair, U_n(P, Q) la suite de Lucas (U_0 = 0, U_1 = 1, U_{n+2} = P·U_{n+1} − Q·U_n) et (P₀, Q₀) une classe modulo p avec Q₀ ≠ 0 et P₀² − 4Q₀ ≠ 0. Soit τ le rang d'apparition de p (le plus petit n > 0 avec U_n(P₀, Q₀) = 0 modulo p). Alors exactement p des p² couples (P, Q) modulo p² au-dessus de (P₀, Q₀) vérifient U_τ(P, Q) = 0 modulo p². La proportion vaut 1/p.

```lean
theorem lucas_wieferich_count (hp2 : p ≠ 2) (P₀ Q₀ : ZMod p) (hQ : Q₀ ≠ 0)
    (hD : P₀ ^ 2 - 4 * Q₀ ≠ 0) (τ : ℕ) (hτ : IsRank P₀ Q₀ τ) :
    Nat.card {x : ZMod (p ^ 2) × ZMod (p ^ 2) //
      red p x.1 = P₀ ∧ red p x.2 = Q₀ ∧ U x.1 x.2 τ = 0} = p
```

Généralisation modulo p^k, vérifiée aussi (`lucas_wieferich_count_pow`, avec k = j + 1). Sous les mêmes hypothèses, exactement p^j des p^(2j) couples (P, Q) modulo p^(j+1) au-dessus de (P₀, Q₀) vérifient U_τ(P, Q) = 0 modulo p^(j+1). La proportion vaut p^−j, c'est-à-dire p^−(k−1).

```lean
theorem lucas_wieferich_count_pow (hp2 : p ≠ 2) (P₀ Q₀ : ZMod p) (hQ : Q₀ ≠ 0)
    (hD : P₀ ^ 2 - 4 * Q₀ ≠ 0) (τ : ℕ) (hτ : IsRank P₀ Q₀ τ) :
    Nat.card {x : ZMod (p ^ (j + 1)) × ZMod (p ^ (j + 1)) //
      redk p j x.1 = P₀ ∧ redk p j x.2 = Q₀ ∧ U x.1 x.2 τ = 0} = p ^ j
```

Énoncés d'accompagnement, vérifiés aussi :

- `rank_exists` : le rang d'apparition existe dès que Q₀ ≠ 0.
- `not_dvd_rank` : p ne divise pas τ.
- `dU_ne_zero` : la dérivée de U_τ en P ne s'annule pas modulo p.
- `hensel_step` : pour chaque relèvement de Q₀, un unique relèvement de P₀ annule U_τ modulo p².
- `card_all_lifts` : il y a p² relèvements de (P₀, Q₀).
- `hensel_unique_root` : dans un anneau fini où les éléments de réduction non nulle sont réguliers, un unique relèvement de P₀ annule U_τ pour chaque relèvement de Q₀. L'unicité vient de Taylor, l'existence d'un comptage (une injection d'un ensemble fini dans lui-même est surjective).
- `card_all_lifts_pow` : il y a p^(2j) relèvements de (P₀, Q₀) modulo p^(j+1).
- `dvd_U_iff` : pont avec les entiers, N | U_n(P, Q) dans ℤ si et seulement si U_n = 0 dans ℤ/N.

Ce qui n'est pas formalisé : le corollaire E[r_p − 1] = 1/(p − 1) (somme de la série géométrique, énoncé p-adique), la formule de Sanna v_p(U_{nτ}) = r_p + v_p(n), les cas hors théorème (p | D, p = 2) et le reste de la fiche FA26 (moyenne de W, obstacle en √X).

Différence avec la preuve écrite (`notes/FA26_preuve_proportion_LW.md`) : la preuve Lean n'utilise que la dérivée en P, par l'identité D·∂U_n/∂P = 2n·U_{n+1} − (n+1)·P·U_n et l'identité de Cassini, au lieu du gradient évalué dans F_{p²}. Pour p ∤ τ, elle passe par l'anneau F_p[x]/(x² − P₀x + Q₀) et le Frobenius : D·U_{pm} = D^{(p+1)/2}·U_m^p.

Le résultat est connu : Riasat, arXiv 2611.20650, Th. 1.3 et Cor. 5.1.

## Vérifier

```
cd lean
lake exe cache get   # récupère Mathlib compilé
lake build
```

Versions : Lean `v4.37.0-rc2`, Mathlib au commit `f1d23bf8` (12 déc. 2026), fixés dans `lean-toolchain` et `lake-manifest.json`.
