/-
Atlas des no-go — papier « Lucas », lemme des produits (Lemma 5.7) : verrous formels partiels.

Le lemme 5.7 borne le nombre de lignes (P,Q) de hauteur ≤ X sur lesquelles p^K divise U_τ.
Sa preuve a cinq étapes : résidus, séparation, choix des places, comptage des représentations,
conclusion. Ce fichier vérifie, sous forme abstraite, les étapes « résidus », « séparation »,
l'inégalité de tailles et le comptage final. Il ne vérifie PAS le choix des places ni le
comptage des représentations (théorie de Galois du compositum), ni l'assemblage du lemme.
Aucun `sorry`, aucun axiome ajouté.
-/
import Mathlib.NumberTheory.NumberField.Norm
import Mathlib.NumberTheory.NumberField.InfinitePlace.Embeddings
import Mathlib.RingTheory.Ideal.Norm.AbsNorm

namespace Atlas.ProductLemma

open scoped NumberField
open Finset

/-! ## Étape « résidus » : une racine n-ième de l'unité est déterminée par sa réduction -/

section Residus

variable {R k : Type*} [CommRing R] [Field k] (π : R →+* k)

/-- Si tout élément de réduction non nulle est inversible (anneau local), si `n ≠ 0` dans le
corps résiduel, alors deux racines `n`-ièmes de l'unité de même réduction sont égales. -/
theorem root_unique (hunit : ∀ x : R, π x ≠ 0 → IsUnit x) {n : ℕ} (hn : (n : k) ≠ 0)
    {x y : R} (hx : x ^ n = 1) (hy : y ^ n = 1) (h : π x = π y) : x = y := by
  have hn0 : n ≠ 0 := by rintro rfl; simp at hn
  have hπx : π x ≠ 0 := by
    intro h0
    have := congrArg π hx
    rw [map_pow, h0, zero_pow hn0, map_one] at this
    exact zero_ne_one this
  have hS : IsUnit (∑ i ∈ range n, x ^ i * y ^ (n - 1 - i)) := by
    apply hunit
    rw [map_sum]
    have : ∀ i ∈ range n, π (x ^ i * y ^ (n - 1 - i)) = π x ^ (n - 1) := by
      intro i hi
      rw [map_mul, map_pow, map_pow, ← h, ← pow_add]
      congr 1
      have := mem_range.1 hi
      omega
    rw [sum_congr rfl this, sum_const, card_range, nsmul_eq_mul]
    exact mul_ne_zero hn (pow_ne_zero _ hπx)
  have hmul : (∑ i ∈ range n, x ^ i * y ^ (n - 1 - i)) * (x - y) = 0 := by
    rw [(Commute.all x y).geom_sum₂_mul, hx, hy, sub_self]
  have := hS.mul_right_eq_zero.1 hmul
  exact sub_eq_zero.1 this

/-- Donc il y a au plus `n` racines `n`-ièmes de l'unité dans `R`. -/
theorem ncard_roots_le (hunit : ∀ x : R, π x ≠ 0 → IsUnit x) {n : ℕ} (hn : (n : k) ≠ 0) :
    {x : R | x ^ n = 1}.ncard ≤ n := by
  classical
  have hn0 : 0 < n := Nat.pos_of_ne_zero (by rintro rfl; simp at hn)
  have hinj : Set.InjOn π {x : R | x ^ n = 1} := fun x hx y hy h =>
    root_unique π hunit hn hx hy h
  have hsub : π '' {x : R | x ^ n = 1} ⊆ ((Polynomial.nthRoots n (1 : k)).toFinset : Set k) := by
    rintro _ ⟨x, hx, rfl⟩
    simp only [Finset.mem_coe, Multiset.mem_toFinset, Polynomial.mem_nthRoots hn0]
    rw [← map_pow, show x ^ n = 1 from hx, map_one]
  calc {x : R | x ^ n = 1}.ncard = (π '' {x : R | x ^ n = 1}).ncard :=
        by
        simp only [Set.ncard, hinj.encard_image]
    _ ≤ ((Polynomial.nthRoots n (1 : k)).toFinset : Set k).ncard :=
        Set.ncard_le_ncard hsub (Finset.finite_toSet _)
    _ = (Polynomial.nthRoots n (1 : k)).toFinset.card := Set.ncard_coe_finset _
    _ ≤ Multiset.card (Polynomial.nthRoots n (1 : k)) := Multiset.toFinset_card_le _
    _ ≤ n := Polynomial.card_nthRoots n 1

end Residus

/-! ## Étape « séparation » : un entier algébrique petit dans une grande puissance de 𝔓 est nul -/

section Separation

variable {F : Type*} [Field F] [NumberField F]

/-- Si `p ∈ 𝔓 ≠ ⊤`, alors `p` divise la norme absolue de `𝔓`. -/
theorem prime_dvd_absNorm (𝔓 : Ideal (𝓞 F)) (h𝔓 : 𝔓 ≠ ⊤) {p : ℕ} (hp : p.Prime)
    (hp𝔓 : (p : 𝓞 F) ∈ 𝔓) : p ∣ Ideal.absNorm 𝔓 := by
  have hle : Ideal.span {(p : 𝓞 F)} ≤ 𝔓 := (Ideal.span_singleton_le_iff_mem _).2 hp𝔓
  have hdvd := Ideal.absNorm_dvd_absNorm_of_le hle
  rw [Ideal.absNorm_span_singleton] at hdvd
  have hnorm : Algebra.norm ℤ (p : 𝓞 F) = (p : ℤ) ^ Module.finrank ℤ (𝓞 F) := by
    have := Algebra.norm_algebraMap (R := ℤ) (S := 𝓞 F) (p : ℤ)
    simpa using this
  rw [hnorm, Int.natAbs_pow, Int.natAbs_natCast] at hdvd
  obtain ⟨i, -, hi⟩ := (Nat.dvd_prime_pow hp).1 hdvd
  rcases Nat.eq_zero_or_pos i with rfl | hipos
  · rw [pow_zero] at hi
    exact absurd (Ideal.absNorm_eq_one_iff.1 hi) h𝔓
  · rw [hi]; exact dvd_pow_self p hipos.ne'

/-- **Séparation.** Soit `A` un entier de `F` dont tous les conjugués complexes sont de module
`≤ B`. Si `A ∈ 𝔓^K` pour un idéal propre `𝔓` contenant `p`, et si `B^[F:ℚ] < p^K`, alors `A = 0`. -/
theorem eq_zero_of_mem_pow_of_conj_le (A : 𝓞 F) (𝔓 : Ideal (𝓞 F)) (h𝔓 : 𝔓 ≠ ⊤) {p : ℕ}
    (hp : p.Prime) (hp𝔓 : (p : 𝓞 F) ∈ 𝔓) (K : ℕ) (hA : A ∈ 𝔓 ^ K) (B : ℝ)
    (hB : ∀ σ : F →ₐ[ℚ] ℂ, ‖σ (A : F)‖ ≤ B)
    (hlt : B ^ Module.finrank ℚ F < (p : ℝ) ^ K) : A = 0 := by
  by_contra hA0
  have h1 : p ^ K ∣ Ideal.absNorm (𝔓 ^ K) := by
    rw [map_pow]; exact pow_dvd_pow_of_dvd (prime_dvd_absNorm 𝔓 h𝔓 hp hp𝔓) K
  have h2 : Ideal.absNorm (𝔓 ^ K) ∣ (Algebra.norm ℤ A).natAbs := by
    rw [← Ideal.absNorm_span_singleton]
    exact Ideal.absNorm_dvd_absNorm_of_le ((Ideal.span_singleton_le_iff_mem _).2 hA)
  have hN0 : Algebra.norm ℤ A ≠ 0 := Algebra.norm_ne_zero_iff.2 hA0
  have h3 : p ^ K ≤ (Algebra.norm ℤ A).natAbs :=
    Nat.le_of_dvd (Int.natAbs_pos.2 hN0) (h1.trans h2)
  have h4 : ((Algebra.norm ℤ A).natAbs : ℝ) = ‖(algebraMap ℚ ℂ) (Algebra.norm ℚ (A : F))‖ := by
    rw [← Algebra.coe_norm_int]
    simp [Nat.cast_natAbs]
  have h5 : ‖(algebraMap ℚ ℂ) (Algebra.norm ℚ (A : F))‖ ≤ B ^ Module.finrank ℚ F := by
    rw [Algebra.norm_eq_prod_embeddings ℚ ℂ, norm_prod]
    calc ∏ σ : F →ₐ[ℚ] ℂ, ‖σ (A : F)‖ ≤ ∏ _σ : F →ₐ[ℚ] ℂ, B :=
          Finset.prod_le_prod₀ (fun σ _ => norm_nonneg _) (fun σ _ => hB σ)
      _ = B ^ Module.finrank ℚ F := by
          rw [Finset.prod_const, Finset.card_univ, AlgHom.card]
  have h6 : (p : ℝ) ^ K ≤ B ^ Module.finrank ℚ F := by
    calc (p : ℝ) ^ K = ((p ^ K : ℕ) : ℝ) := by push_cast; rfl
      _ ≤ ((Algebra.norm ℤ A).natAbs : ℝ) := by exact_mod_cast h3
      _ ≤ B ^ Module.finrank ℚ F := h4 ▸ h5
  exact absurd hlt (not_lt.2 h6)

end Separation

/-! ## Inégalité de tailles utilisée dans la séparation -/

/-- Avec `K = 5(k+1)·4^k` et `p^4 > X ≥ 2` : `(2·X^k)^(4^k) < p^K`. -/
theorem size_ineq {p X k : ℕ} (hX : 2 ≤ X) (hp : X < p ^ 4) :
    (2 * X ^ k) ^ 4 ^ k < p ^ (5 * (k + 1) * 4 ^ k) := by
  have hp1 : 1 < p := by
    by_contra h
    have : p ^ 4 ≤ 1 := Nat.pow_le_one_iff (by norm_num) |>.2 (by omega)
    omega
  have h1 : 2 * X ^ k ≤ X ^ (k + 1) := by
    rw [pow_succ, mul_comm]; exact Nat.mul_le_mul_left _ hX
  have h2 : X ^ (k + 1) < (p ^ 4) ^ (k + 1) := Nat.pow_lt_pow_left hp (by omega)
  have h3 : (p ^ 4) ^ (k + 1) ≤ p ^ (5 * (k + 1)) := by
    rw [← pow_mul]; exact Nat.pow_le_pow_right (by omega) (by omega)
  have h4 : 2 * X ^ k < p ^ (5 * (k + 1)) := lt_of_le_of_lt h1 (lt_of_lt_of_le h2 h3)
  calc (2 * X ^ k) ^ 4 ^ k < (p ^ (5 * (k + 1))) ^ 4 ^ k :=
        Nat.pow_lt_pow_left h4 (by positivity)
    _ = p ^ (5 * (k + 1) * 4 ^ k) := by rw [← pow_mul]

/-! ## Comptage final -/

/-- Si les parties à `k` éléments de `L` prennent leurs valeurs (par `f`) dans `V`, et si chaque
valeur a au plus `r` antécédents, alors `C(|L|, k) ≤ r·|V|`. -/
theorem choose_le_of_fibers {α β : Type*} [DecidableEq α] [DecidableEq β] (L : Finset α) (k : ℕ)
    (f : Finset α → β) (V : Finset β) (hV : ∀ S ∈ L.powersetCard k, f S ∈ V) (r : ℕ)
    (hr : ∀ v ∈ V, ((L.powersetCard k).filter (fun S => f S = v)).card ≤ r) :
    L.card.choose k ≤ r * V.card := by
  rw [← Finset.card_powersetCard]
  have himg : (L.powersetCard k).image f ⊆ V := by
    intro v hv
    obtain ⟨S, hS, rfl⟩ := Finset.mem_image.1 hv
    exact hV S hS
  calc (L.powersetCard k).card ≤ r * ((L.powersetCard k).image f).card :=
        Finset.card_le_mul_card_image _ _ (fun v hv => hr v (himg hv))
    _ ≤ r * V.card := Nat.mul_le_mul_left _ (Finset.card_le_card himg)

end Atlas.ProductLemma
