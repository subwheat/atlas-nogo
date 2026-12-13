/-
Atlas des no-go — papier « Lucas », lemme des produits (Lemma 5.7) : verrous formels partiels.

Le lemme 5.7 borne le nombre de lignes (P,Q) de hauteur ≤ X sur lesquelles p^K divise U_τ.
Sa preuve a cinq étapes : résidus, séparation, choix des places, comptage des représentations,
conclusion. Ce fichier vérifie :
* les étapes « résidus » et « séparation » (deux versions, dont une qui ne dépend que du degré
  de l'élément et pas du corps ambiant), l'inégalité de tailles, le comptage final ;
* leur assemblage en un « squelette » du lemme (`choose_le_of_lines`) : C(M, k) ≤ r·n, sous
  des hypothèses explicites ;
* un lemme de moyenne (`exists_choice_card_ge`) pour le choix des places et un lemme des signes
  (`inverted_set_empty`) pour le comptage des représentations.
* le branchement sur des lignes de Lucas (`choose_le_of_lucas_lines`) : le degré ≤ 4^k des
  différences croisées et le lien entre p^K | U_n et la congruence des racines sont démontrés.
Il reste DEUX hypothèses non démontrées pour les données de Lucas : la non-ramification en p
(𝔓^K ∩ ℤ ⊆ p^K ℤ) et la borne r sur le nombre de représentations (places au-dessus des premiers
de Q, théorie de Galois du compositum, unités, d_k(N)).
Le lemme 5.7 n'est donc pas certifié de bout en bout. Aucun `sorry`, aucun axiome ajouté.
-/
import Mathlib.NumberTheory.NumberField.Norm
import Mathlib.NumberTheory.NumberField.InfinitePlace.Embeddings
import Mathlib.RingTheory.Ideal.Norm.AbsNorm
import Mathlib.FieldTheory.IntermediateField.Adjoin.Basic
import AtlasLean.LucasWieferich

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

/-- Module d'un produit de complexes tous de module `≤ B`. -/
theorem norm_multiset_prod_le (s : Multiset ℂ) (B : ℝ) (h : ∀ z ∈ s, ‖z‖ ≤ B) :
    ‖s.prod‖ ≤ B ^ Multiset.card s := by
  induction s using Multiset.induction_on with
  | empty => simp
  | cons a s ih =>
    rw [Multiset.prod_cons, norm_mul, Multiset.card_cons, pow_succ']
    exact mul_le_mul (h a (Multiset.mem_cons_self a s))
      (ih fun z hz => h z (Multiset.mem_cons_of_mem hz)) (norm_nonneg _)
      ((norm_nonneg a).trans (h a (Multiset.mem_cons_self a s)))

/-- **Séparation, version sans le degré du corps ambiant.** Soit `J` un idéal de `𝓞 F` dont les
entiers rationnels sont tous multiples de `N` (pour `J = 𝔓^K` avec `𝔓` non ramifié au-dessus de
`p` : `N = p^K`). Soit `A ∈ J` de degré `≤ d` sur `ℚ` (degré du polynôme minimal), dont tous les
conjugués complexes sont de module `≤ B`, avec `B ≥ 1`. Si `B^d < N`, alors `A = 0`.
Le degré de `F` n'intervient pas : seul compte le degré de `A`. -/
theorem eq_zero_of_mem_of_degree_le (A : 𝓞 F) (J : Ideal (𝓞 F)) (N : ℕ)
    (hJ : ∀ m : ℤ, (m : 𝓞 F) ∈ J → (N : ℤ) ∣ m) (hA : A ∈ J) (B : ℝ) (hB1 : 1 ≤ B)
    (hB : ∀ σ : F →ₐ[ℚ] ℂ, ‖σ (A : F)‖ ≤ B) (d : ℕ) (hd : (minpoly ℤ A).natDegree ≤ d)
    (hlt : B ^ d < (N : ℝ)) : A = 0 := by
  have hint : IsIntegral ℤ A := NumberField.RingOfIntegers.isIntegral A
  have hintF : IsIntegral ℤ (A : F) := NumberField.RingOfIntegers.isIntegral_coe A
  set P := minpoly ℤ A with hP
  -- le terme constant est dans J
  have hmem : ((P.coeff 0 : ℤ) : 𝓞 F) ∈ J := by
    have h : Polynomial.aeval A (P.divX * Polynomial.X + Polynomial.C (P.coeff 0)) = 0 := by
      rw [Polynomial.divX_mul_X_add]; exact minpoly.aeval ℤ A
    simp only [map_add, map_mul, Polynomial.aeval_X, Polynomial.aeval_C] at h
    have h' : ((P.coeff 0 : ℤ) : 𝓞 F) = -(Polynomial.aeval A P.divX) * A := by
      rw [← eq_intCast (algebraMap ℤ (𝓞 F))]; linear_combination h
    rw [h']
    exact J.mul_mem_left _ hA
  have hdiv : (N : ℤ) ∣ P.coeff 0 := hJ _ hmem
  -- borne du terme constant par les conjugués
  set Pc := P.map (Int.castRingHom ℂ) with hPc
  have hmonic : Pc.Monic := (minpoly.monic hint).map _
  have hsplit : Pc.Splits := IsAlgClosed.splits _
  have hroots : ∀ z ∈ Pc.roots, ‖z‖ ≤ B := by
    intro z hz
    have hmin : (minpoly ℚ (A : F)).map (algebraMap ℚ ℂ) = Pc := by
      rw [minpoly.isIntegrallyClosed_eq_field_fractions' ℚ hintF,
        NumberField.RingOfIntegers.minpoly_coe, Polynomial.map_map]
      congr 1
    have hzset : z ∈ (minpoly ℚ (A : F)).rootSet ℂ := by
      rw [Polynomial.rootSet_def, Finset.mem_coe, Multiset.mem_toFinset, Polynomial.aroots_def,
        hmin]
      exact hz
    rw [← Algebra.IsAlgebraic.range_eval_eq_rootSet_minpoly] at hzset
    obtain ⟨σ, rfl⟩ := hzset
    exact hB σ
  have hbound : ((|P.coeff 0| : ℤ) : ℝ) ≤ B ^ d := by
    have h0 : Pc.coeff 0 = ((P.coeff 0 : ℤ) : ℂ) := by
      rw [hPc, Polynomial.coeff_map, eq_intCast]
    have h1 : ‖((P.coeff 0 : ℤ) : ℂ)‖ ≤ B ^ P.natDegree := by
      rw [← h0, hsplit.coeff_zero_eq_prod_roots_of_monic hmonic, norm_mul, norm_pow, norm_neg,
        norm_one, one_pow, one_mul]
      have hc : Multiset.card Pc.roots = P.natDegree := by
        rw [← hsplit.natDegree_eq_card_roots, hPc,
          (minpoly.monic hint).natDegree_map]
      rw [← hc]
      exact norm_multiset_prod_le _ _ hroots
    calc ((|P.coeff 0| : ℤ) : ℝ) = ‖((P.coeff 0 : ℤ) : ℂ)‖ := by
          rw [Complex.norm_intCast]; push_cast; rfl
      _ ≤ B ^ P.natDegree := h1
      _ ≤ B ^ d := pow_le_pow_right₀ hB1 hd
  have h0 : P.coeff 0 = 0 := by
    apply Int.eq_zero_of_abs_lt_dvd hdiv
    have : ((|P.coeff 0| : ℤ) : ℝ) < ((N : ℤ) : ℝ) := by
      push_cast; push_cast at hbound; exact lt_of_le_of_lt hbound hlt
    exact_mod_cast this
  have hq : (minpoly ℚ (A : F)).coeff 0 = 0 := by
    rw [minpoly.isIntegrallyClosed_eq_field_fractions' ℚ hintF,
      NumberField.RingOfIntegers.minpoly_coe, Polynomial.coeff_map, ← hP, h0, map_zero]
  have hAF : (A : F) = 0 :=
    (minpoly.coeff_zero_eq_zero (Algebra.IsIntegral.isIntegral (A : F))).1 hq
  exact_mod_cast hAF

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

/-! ## Assemblage « résidus + séparation » dans un corps de nombres -/

section Assemblage

/-- Un élément hors d'un idéal maximal `𝔓` est inversible modulo `𝔓^K`. -/
theorem isUnit_mk_pow_of_notMem {A : Type*} [CommRing A] (𝔓 : Ideal A) [h𝔓 : 𝔓.IsMaximal] (K : ℕ)
    {y : A} (hy : y ∉ 𝔓) : IsUnit (Ideal.Quotient.mk (𝔓 ^ K) y) := by
  obtain ⟨z, i, hi, hz⟩ := h𝔓.exists_inv hy
  have hnil : IsNilpotent (Ideal.Quotient.mk (𝔓 ^ K) i) :=
    ⟨K, by rw [← map_pow]; exact Ideal.Quotient.eq_zero_iff_mem.2 (Ideal.pow_mem_pow hi K)⟩
  have h1 : Ideal.Quotient.mk (𝔓 ^ K) z * Ideal.Quotient.mk (𝔓 ^ K) y
      = 1 - Ideal.Quotient.mk (𝔓 ^ K) i := by
    rw [← map_mul, ← map_one (Ideal.Quotient.mk (𝔓 ^ K)), ← map_sub]
    congr 1
    linear_combination hz
  have h2 : IsUnit (Ideal.Quotient.mk (𝔓 ^ K) z * Ideal.Quotient.mk (𝔓 ^ K) y) := by
    rw [h1]; exact hnil.isUnit_one_sub
  exact isUnit_of_mul_isUnit_right h2

variable {F : Type*} [Field F] [NumberField F]

omit [NumberField F] in
open Classical in
/-- **Résidus + séparation + comptage, assemblés.** Soit `𝔓` un idéal maximal de `𝓞 F`,
`K ≥ 1` et `n` premier à `𝔓`. Soit une famille de « fractions » `a s / b s` (`b s ∉ 𝔓`)
avec `(a s)^n ≡ (b s)^n mod 𝔓^K`. Si une différence croisée
`a s * b t - a t * b s` qui tombe dans `𝔓^K` est nulle (séparation), et si chaque fraction est
répétée au plus `r` fois dans la famille, alors la famille a au plus `r * n` éléments. -/
theorem card_le_mul_of_pow_congr (𝔓 : Ideal (𝓞 F)) [h𝔓 : 𝔓.IsMaximal]
    {K : ℕ} (hK : K ≠ 0) {n : ℕ} (hn : (n : 𝓞 F) ∉ 𝔓)
    {ι : Type*} (T : Finset ι) (a b : ι → 𝓞 F)
    (hb : ∀ s ∈ T, b s ∉ 𝔓)
    (hab : ∀ s ∈ T, a s ^ n - b s ^ n ∈ 𝔓 ^ K)
    (hsep : ∀ s ∈ T, ∀ t ∈ T, a s * b t - a t * b s ∈ 𝔓 ^ K → a s * b t = a t * b s)
    (r : ℕ) (hr : ∀ s ∈ T, (T.filter (fun t => a s * b t = a t * b s)).card ≤ r) :
    T.card ≤ r * n := by
  classical
  let : Field (𝓞 F ⧸ 𝔓) := Ideal.Quotient.field 𝔓
  let mk := Ideal.Quotient.mk (𝔓 ^ K)
  let π : (𝓞 F ⧸ 𝔓 ^ K) →+* (𝓞 F ⧸ 𝔓) := Ideal.Quotient.factor (Ideal.pow_le_self hK)
  have hunit : ∀ x : 𝓞 F ⧸ 𝔓 ^ K, π x ≠ 0 → IsUnit x := by
    intro x hx
    obtain ⟨y, rfl⟩ := Ideal.Quotient.mk_surjective x
    apply isUnit_mk_pow_of_notMem
    intro hy
    apply hx
    change Ideal.Quotient.factor _ (Ideal.Quotient.mk _ y) = 0
    rw [Ideal.Quotient.factor_mk]
    exact Ideal.Quotient.eq_zero_iff_mem.2 hy
  have hn' : ((n : ℕ) : 𝓞 F ⧸ 𝔓) ≠ 0 := by
    intro h0
    apply hn
    rw [← map_natCast (Ideal.Quotient.mk 𝔓)] at h0
    exact Ideal.Quotient.eq_zero_iff_mem.1 h0
  have hn0 : 0 < n := Nat.pos_of_ne_zero (by rintro rfl; simp at hn')
  let g : ι → 𝓞 F ⧸ 𝔓 ^ K := fun s => mk (a s) * Ring.inverse (mk (b s))
  let φ : ι → 𝓞 F ⧸ 𝔓 := fun s => π (g s)
  have hinv : ∀ s ∈ T, Ring.inverse (mk (b s)) * mk (b s) = 1 := fun s hs =>
    Ring.inverse_mul_cancel _ (isUnit_mk_pow_of_notMem 𝔓 K (hb s hs))
  have hg : ∀ s ∈ T, g s ^ n = 1 := by
    intro s hs
    have e : mk (a s) ^ n = mk (b s) ^ n := by
      rw [← map_pow, ← map_pow]
      exact (Ideal.Quotient.eq).2 (hab s hs)
    change (mk (a s) * Ring.inverse (mk (b s))) ^ n = 1
    rw [mul_pow, e, ← mul_pow, mul_comm, hinv s hs, one_pow]
  -- même résidu ⇒ même fraction
  have hkey : ∀ s ∈ T, ∀ t ∈ T, φ s = φ t → a s * b t = a t * b s := by
    intro s hs t ht hst
    have hgst : g s = g t := root_unique π hunit hn' (hg s hs) (hg t ht) hst
    have hcross : mk (a s) * mk (b t) = mk (a t) * mk (b s) := by
      have h1 := hinv s hs
      have h2 := hinv t ht
      have h3 : mk (a s) * Ring.inverse (mk (b s)) = mk (a t) * Ring.inverse (mk (b t)) := hgst
      linear_combination (mk (b s) * mk (b t)) * h3 - mk (a s) * mk (b t) * h1
        + mk (a t) * mk (b s) * h2
    have hmem : a s * b t - a t * b s ∈ 𝔓 ^ K := by
      apply (Ideal.Quotient.eq).1
      simpa [mk] using hcross
    exact hsep s hs t ht hmem
  have himg : T.image φ ⊆ (Polynomial.nthRoots n (1 : 𝓞 F ⧸ 𝔓)).toFinset := by
    intro c hc
    obtain ⟨s, hs, rfl⟩ := Finset.mem_image.1 hc
    change π (g s) ∈ _
    rw [Multiset.mem_toFinset, Polynomial.mem_nthRoots hn0, ← map_pow, hg s hs, map_one]
  have hfib : ∀ c ∈ T.image φ, (T.filter (fun t => φ t = c)).card ≤ r := by
    intro c hc
    obtain ⟨s, hs, rfl⟩ := Finset.mem_image.1 hc
    refine le_trans (Finset.card_le_card ?_) (hr s hs)
    intro t ht
    rw [Finset.mem_filter] at ht ⊢
    exact ⟨ht.1, hkey s hs t ht.1 ht.2.symm⟩
  calc T.card ≤ r * (T.image φ).card := Finset.card_le_mul_card_image T r hfib
    _ ≤ r * n := Nat.mul_le_mul_left r <|
        (Finset.card_le_card himg).trans <|
          (Multiset.toFinset_card_le _).trans (Polynomial.card_nthRoots n 1)

open Classical in
/-- **Squelette du lemme des produits.** `L` : ensemble fini de lignes, chacune avec ses deux
racines `α i, β i ∈ 𝓞 F` ; `𝔓` maximal, `β i ∉ 𝔓`,
`(α i)^n ≡ (β i)^n mod 𝔓^K` ; les entiers rationnels de `𝔓^K` sont multiples de `N`
(`N = p^K` si `𝔓` est non ramifié au-dessus de `p`) ; tous les conjugués des `α i, β i` de module
`≤ c` (`c = √X` dans l'article) ; chaque différence croisée de deux produits de `k` facteurs est
de degré `≤ d` sur `ℚ` (`d = 4^k` dans l'article) ; `(2 c^(2k))^d < N` ; chaque produit de `k`
fractions `α i / β i` a au plus `r` représentations. Alors `C(|L|, k) ≤ r * n`.
Le degré de `F` (le compositum de toutes les lignes) n'intervient pas. -/
theorem choose_le_of_lines (𝔓 : Ideal (𝓞 F)) [h𝔓 : 𝔓.IsMaximal]
    {K : ℕ} (hK : K ≠ 0) {n : ℕ} (hn : (n : 𝓞 F) ∉ 𝔓)
    {ι : Type*} (L : Finset ι) (k : ℕ) (α β : ι → 𝓞 F)
    (hβ : ∀ i ∈ L, β i ∉ 𝔓)
    (hαβ : ∀ i ∈ L, α i ^ n - β i ^ n ∈ 𝔓 ^ K)
    (N : ℕ) (hunram : ∀ m : ℤ, (m : 𝓞 F) ∈ 𝔓 ^ K → (N : ℤ) ∣ m)
    (c : ℝ) (hc : 1 ≤ c)
    (hα' : ∀ i ∈ L, ∀ σ : F →ₐ[ℚ] ℂ, ‖σ (α i : F)‖ ≤ c)
    (hβ' : ∀ i ∈ L, ∀ σ : F →ₐ[ℚ] ℂ, ‖σ (β i : F)‖ ≤ c)
    (d : ℕ)
    (hdeg : ∀ S ∈ L.powersetCard k, ∀ S' ∈ L.powersetCard k,
      (minpoly ℤ ((∏ i ∈ S, α i) * (∏ i ∈ S', β i) - (∏ i ∈ S', α i) * (∏ i ∈ S, β i))).natDegree
        ≤ d)
    (hlt : (2 * c ^ (2 * k)) ^ d < (N : ℝ))
    (r : ℕ)
    (hr : ∀ S ∈ L.powersetCard k, ((L.powersetCard k).filter (fun S' =>
      (∏ i ∈ S, α i) * (∏ i ∈ S', β i) = (∏ i ∈ S', α i) * (∏ i ∈ S, β i))).card ≤ r) :
    L.card.choose k ≤ r * n := by
  classical
  rw [← Finset.card_powersetCard k L]
  have hprod : ∀ (f : ι → 𝓞 F), (∀ i ∈ L, ∀ σ : F →ₐ[ℚ] ℂ, ‖σ (f i : F)‖ ≤ c) →
      ∀ S ∈ L.powersetCard k, ∀ σ : F →ₐ[ℚ] ℂ, ‖σ ((∏ i ∈ S, f i : 𝓞 F) : F)‖ ≤ c ^ k := by
    intro f hf S hS σ
    obtain ⟨hSL, hSk⟩ := Finset.mem_powersetCard.1 hS
    push_cast
    rw [map_prod, norm_prod, ← hSk, ← Finset.prod_const]
    exact Finset.prod_le_prod₀ (fun i _ => norm_nonneg _) (fun i hi => hf i (hSL hi) σ)
  have hc0 : 0 ≤ c := zero_le_one.trans hc
  refine card_le_mul_of_pow_congr 𝔓 hK hn (L.powersetCard k)
    (fun S => ∏ i ∈ S, α i) (fun S => ∏ i ∈ S, β i) ?_ ?_ ?_ r hr
  · intro S hS hmem
    obtain ⟨i, hi, hi'⟩ := (h𝔓.isPrime.prod_mem_iff).1 hmem
    exact hβ i ((Finset.mem_powersetCard.1 hS).1 hi) hi'
  · intro S hS
    apply (Ideal.Quotient.eq).1
    rw [← Finset.prod_pow, ← Finset.prod_pow, map_prod, map_prod]
    exact Finset.prod_congr rfl fun i hi =>
      (Ideal.Quotient.eq).2 (hαβ i ((Finset.mem_powersetCard.1 hS).1 hi))
  · intro S hS S' hS' hmem
    have hB1 : (1 : ℝ) ≤ 2 * c ^ (2 * k) := by
      have := one_le_pow₀ hc (n := 2 * k)
      linarith
    refine sub_eq_zero.1 (eq_zero_of_mem_of_degree_le _ (𝔓 ^ K) N hunram hmem (2 * c ^ (2 * k))
      hB1 ?_ d (hdeg S hS S' hS') hlt)
    intro σ
    have e : c ^ (2 * k) = c ^ k * c ^ k := by rw [two_mul, pow_add]
    have h1 := hprod α hα' S hS σ
    have h2 := hprod β hβ' S' hS' σ
    have h3 := hprod α hα' S' hS' σ
    have h4 := hprod β hβ' S hS σ
    have hck : 0 ≤ c ^ k := pow_nonneg hc0 k
    push_cast
    rw [map_sub, map_mul, map_mul]
    calc _ ≤ ‖σ ((∏ i ∈ S, α i : 𝓞 F) : F) * σ ((∏ i ∈ S', β i : 𝓞 F) : F)‖
          + ‖σ ((∏ i ∈ S', α i : 𝓞 F) : F) * σ ((∏ i ∈ S, β i : 𝓞 F) : F)‖ := by
          push_cast; exact norm_sub_le _ _
      _ ≤ c ^ k * c ^ k + c ^ k * c ^ k := by
          rw [norm_mul, norm_mul]
          exact add_le_add (mul_le_mul h1 h2 (norm_nonneg _) hck)
            (mul_le_mul h3 h4 (norm_nonneg _) hck)
      _ = 2 * c ^ (2 * k) := by rw [e]; ring

end Assemblage

/-! ## Étape « choix des places » : un choix garde au moins la moyenne -/

/-- **Lemme de moyenne.** `Ω` : ensemble fini (non vide) des choix ; `E i` : choix pour lesquels
la ligne `i` est gardée. Alors un choix `ω` garde au moins `∑ |E i| / |Ω|` lignes. -/
theorem exists_choice_card_ge {Ω ι : Type*} [Fintype Ω] [Nonempty Ω] [DecidableEq Ω]
    (s : Finset ι) (E : ι → Finset Ω) :
    ∃ ω : Ω, ∑ i ∈ s, (E i).card ≤ Fintype.card Ω * (s.filter (fun i => ω ∈ E i)).card := by
  classical
  obtain ⟨ω, -, hω⟩ := Finset.exists_max_image (univ : Finset Ω)
    (fun ω => (s.filter (fun i => ω ∈ E i)).card) univ_nonempty
  refine ⟨ω, ?_⟩
  calc ∑ i ∈ s, (E i).card = ∑ i ∈ s, ∑ ω' : Ω, (if ω' ∈ E i then 1 else 0) := by simp
    _ = ∑ ω' : Ω, ∑ i ∈ s, (if ω' ∈ E i then 1 else 0) := Finset.sum_comm
    _ = ∑ ω' : Ω, (s.filter (fun i => ω' ∈ E i)).card := by simp only [Finset.card_filter]
    _ ≤ (univ : Finset Ω).card • (s.filter (fun i => ω ∈ E i)).card :=
        Finset.sum_le_card_nsmul _ _ _ (fun ω' _ => hω ω' (mem_univ _))
    _ = Fintype.card Ω * (s.filter (fun i => ω ∈ E i)).card := by simp

/-! ## Étape « comptage des représentations » : lemme des signes -/

/-- **Lemme des signes.** Soit `v l` des valuations (morphismes vers un groupe ordonné) telles que
`v l (γ j) ≥ 1` (« positif ») pour tout `l` et tout `j ∈ S`, et telles que chaque `γ j` ait une
valuation `> 1`. Si l'on inverse les facteurs d'une partie `T ⊆ S` sans changer le produit, alors
`T` est vide : un automorphisme qui fixe le produit fixe chaque facteur. -/
theorem inverted_set_empty {G H ι Λ : Type*} [CommGroup G] [CommGroup H] [LinearOrder H]
    [IsOrderedMonoid H] [DecidableEq ι] (v : Λ → G →* H) (γ : ι → G) (S T : Finset ι)
    (hnn : ∀ l, ∀ j ∈ S, 1 ≤ v l (γ j)) (hpos : ∀ j ∈ S, ∃ l, 1 < v l (γ j)) (hT : T ⊆ S)
    (h : ∏ j ∈ S, (if j ∈ T then (γ j)⁻¹ else γ j) = ∏ j ∈ S, γ j) : T = ∅ := by
  by_contra hne
  obtain ⟨i, hi⟩ := Finset.ne_empty_iff_nonempty.1 hne
  obtain ⟨l, hl⟩ := hpos i (hT hi)
  have h' := congrArg (v l) h
  rw [map_prod, map_prod] at h'
  have hlt : ∏ j ∈ S, v l (if j ∈ T then (γ j)⁻¹ else γ j) < ∏ j ∈ S, v l (γ j) := by
    apply Finset.prod_lt_prod
    · intro j hj
      split_ifs
      · rw [map_inv]; exact (inv_le_one.2 (hnn l j hj)).trans (hnn l j hj)
      · exact le_rfl
    · exact ⟨i, hT hi, by rw [ite_eq_left hi, map_inv]; exact (inv_lt_one.2 hl).trans hl⟩
  exact hlt.ne h'

/-! ## Branchement sur les lignes quadratiques : degré `≤ 4^k` et lien avec `U_n` -/

section Degre

variable {F : Type*} [Field F] [NumberField F]

/-- Le compositum de `|S|` corps de degré `≤ 2` est de degré `≤ 2^|S|`. -/
theorem finrank_sup_le_two_pow {ι : Type*} (E : ι → IntermediateField ℚ F) (S : Finset ι)
    (hE : ∀ i ∈ S, Module.finrank ℚ (E i) ≤ 2) :
    Module.finrank ℚ ↥(S.sup E) ≤ 2 ^ S.card := by
  classical
  induction S using Finset.induction_on with
  | empty =>
    simp only [Finset.card_empty, pow_zero]
    exact IntermediateField.finrank_bot.le
  | insert i S hi ih =>
    rw [Finset.sup_insert, Finset.card_insert_of_notMem hi, pow_succ']
    exact (IntermediateField.finrank_sup_le _ _).trans
      (Nat.mul_le_mul (hE i (Finset.mem_insert_self i S))
        (ih fun j hj => hE j (Finset.mem_insert_of_mem hj)))

/-- Un entier de `F` qui vit dans un sous-corps `G` est de degré `≤ [G:ℚ]`. -/
theorem natDegree_minpoly_le_of_mem (A : 𝓞 F) (G : IntermediateField ℚ F) (hA : (A : F) ∈ G) :
    (minpoly ℤ A).natDegree ≤ Module.finrank ℚ G := by
  have hintF := NumberField.RingOfIntegers.isIntegral_coe A
  have h1 : (minpoly ℚ (A : F)).natDegree = (minpoly ℤ A).natDegree := by
    rw [minpoly.isIntegrallyClosed_eq_field_fractions' ℚ hintF,
      NumberField.RingOfIntegers.minpoly_coe,
      (minpoly.monic (NumberField.RingOfIntegers.isIntegral A)).natDegree_map]
  rw [← h1, ← IntermediateField.minpoly_eq (⟨(A : F), hA⟩ : G)]
  exact minpoly.natDegree_le _

open Classical in
/-- **Squelette pour des lignes quadratiques.** Comme `choose_le_of_lines`, mais l'hypothèse de
degré est démontrée : si chaque ligne `i` a ses racines `α i, β i` dans un sous-corps `E i` de
degré `≤ 2`, les différences croisées sont de degré `≤ 4^k`. Il reste en hypothèse :
`(α i)^n ≡ (β i)^n mod 𝔓^K`, les entiers rationnels de `𝔓^K` multiples de `N`, la taille
`(2 c^(2k))^(4^k) < N`, et la borne `r` sur le nombre de représentations. -/
theorem choose_le_of_quadratic_lines (𝔓 : Ideal (𝓞 F)) [h𝔓 : 𝔓.IsMaximal]
    {K : ℕ} (hK : K ≠ 0) {n : ℕ} (hn : (n : 𝓞 F) ∉ 𝔓)
    {ι : Type*} (L : Finset ι) (k : ℕ) (α β : ι → 𝓞 F)
    (E : ι → IntermediateField ℚ F) (hE : ∀ i ∈ L, Module.finrank ℚ (E i) ≤ 2)
    (hαE : ∀ i ∈ L, (α i : F) ∈ E i) (hβE : ∀ i ∈ L, (β i : F) ∈ E i)
    (hβ : ∀ i ∈ L, β i ∉ 𝔓)
    (hαβ : ∀ i ∈ L, α i ^ n - β i ^ n ∈ 𝔓 ^ K)
    (N : ℕ) (hunram : ∀ m : ℤ, (m : 𝓞 F) ∈ 𝔓 ^ K → (N : ℤ) ∣ m)
    (c : ℝ) (hc : 1 ≤ c)
    (hα' : ∀ i ∈ L, ∀ σ : F →ₐ[ℚ] ℂ, ‖σ (α i : F)‖ ≤ c)
    (hβ' : ∀ i ∈ L, ∀ σ : F →ₐ[ℚ] ℂ, ‖σ (β i : F)‖ ≤ c)
    (hlt : (2 * c ^ (2 * k)) ^ 4 ^ k < (N : ℝ))
    (r : ℕ)
    (hr : ∀ S ∈ L.powersetCard k, ((L.powersetCard k).filter (fun S' =>
      (∏ i ∈ S, α i) * (∏ i ∈ S', β i) = (∏ i ∈ S', α i) * (∏ i ∈ S, β i))).card ≤ r) :
    L.card.choose k ≤ r * n := by
  refine choose_le_of_lines 𝔓 hK hn L k α β hβ hαβ N hunram c hc hα' hβ' (4 ^ k) ?_ hlt r hr
  intro S hS S' hS'
  obtain ⟨hSL, hSk⟩ := Finset.mem_powersetCard.1 hS
  obtain ⟨hSL', hSk'⟩ := Finset.mem_powersetCard.1 hS'
  have hsub : S ∪ S' ⊆ L := Finset.union_subset hSL hSL'
  set G := (S ∪ S').sup E with hG
  have hle : ∀ i ∈ S ∪ S', E i ≤ G := fun i hi => Finset.le_sup (f := E) hi
  have hmemα : ∀ T ⊆ S ∪ S', ((∏ i ∈ T, α i : 𝓞 F) : F) ∈ G := by
    intro T hT
    push_cast
    exact prod_mem fun i hi => hle i (hT hi) (hαE i (hsub (hT hi)))
  have hmemβ : ∀ T ⊆ S ∪ S', ((∏ i ∈ T, β i : 𝓞 F) : F) ∈ G := by
    intro T hT
    push_cast
    exact prod_mem fun i hi => hle i (hT hi) (hβE i (hsub (hT hi)))
  have hA : (((∏ i ∈ S, α i) * (∏ i ∈ S', β i) - (∏ i ∈ S', α i) * (∏ i ∈ S, β i) : 𝓞 F) : F)
      ∈ G := by
    have h := G.sub_mem
      (G.mul_mem (hmemα S Finset.subset_union_left) (hmemβ S' Finset.subset_union_right))
      (G.mul_mem (hmemα S' Finset.subset_union_right) (hmemβ S Finset.subset_union_left))
    simpa using h
  refine (natDegree_minpoly_le_of_mem _ G hA).trans ?_
  refine (finrank_sup_le_two_pow E (S ∪ S') fun i hi => hE i (hsub hi)).trans ?_
  have hcard : (S ∪ S').card ≤ 2 * k := by
    have := Finset.card_union_le S S'
    omega
  calc 2 ^ (S ∪ S').card ≤ 2 ^ (2 * k) := Nat.pow_le_pow_right (by norm_num) hcard
    _ = 4 ^ k := by rw [pow_mul]; norm_num

end Degre

/-- **Lien avec la suite de Lucas.** Dans un anneau commutatif, si `a + b = P`, `a b = Q` et si
`M` divise l'entier `U_n(P, Q)`, alors `a^n - b^n` est dans tout idéal contenant `M`.
(Avec `M = p^K` et un idéal contenant `p^K`, par exemple `𝔓^K` si `p ∈ 𝔓`.) -/
theorem pow_sub_pow_mem_of_dvd_U {A : Type*} [CommRing A] (J : Ideal A) (P Q : ℤ) (a b : A)
    (hP : a + b = (P : A)) (hQ : a * b = (Q : A)) (n : ℕ) (M : ℤ)
    (hM : (M : A) ∈ J) (hdvd : M ∣ Atlas.LucasWieferich.U P Q n) : a ^ n - b ^ n ∈ J := by
  obtain ⟨t, ht⟩ := hdvd
  rw [← Atlas.LucasWieferich.binet, hP, hQ]
  have : Atlas.LucasWieferich.U (P : A) (Q : A) n = (M : A) * (t : A) := by
    have := Atlas.LucasWieferich.map_U (Int.castRingHom A) P Q n
    simp only [eq_intCast] at this
    rw [← this, ht]; push_cast; rfl
  rw [this]
  exact J.mul_mem_left _ (J.mul_mem_right _ hM)

open Classical in
/-- **Squelette pour des lignes de Lucas.** `L` : lignes `(P i, Q i)` entières, de racines
`α i, β i ∈ 𝓞 F` (`α i + β i = P i`, `α i β i = Q i`) dans un sous-corps `E i` de degré `≤ 2`.
Si `p^K` divise `U_n(P i, Q i)` pour toute ligne, si `𝔓` est maximal au-dessus de `p`,
`n ∉ 𝔓`, `β i ∉ 𝔓`, si `𝔓^K ∩ ℤ ⊆ p^K ℤ` (non-ramification), si les conjugués sont de module
`≤ c`, si `(2 c^(2k))^(4^k) < p^K` et si chaque produit a au plus `r` représentations, alors
`C(|L|, k) ≤ r * n`. -/
theorem choose_le_of_lucas_lines {F : Type*} [Field F] [NumberField F]
    (𝔓 : Ideal (𝓞 F)) [h𝔓 : 𝔓.IsMaximal] {p : ℕ} (hp𝔓 : (p : 𝓞 F) ∈ 𝔓)
    {K : ℕ} (hK : K ≠ 0) {n : ℕ} (hn : (n : 𝓞 F) ∉ 𝔓)
    {ι : Type*} (L : Finset ι) (k : ℕ) (P Q : ι → ℤ) (α β : ι → 𝓞 F)
    (hP : ∀ i ∈ L, α i + β i = (P i : 𝓞 F)) (hQ : ∀ i ∈ L, α i * β i = (Q i : 𝓞 F))
    (hU : ∀ i ∈ L, (p : ℤ) ^ K ∣ Atlas.LucasWieferich.U (P i) (Q i) n)
    (E : ι → IntermediateField ℚ F) (hE : ∀ i ∈ L, Module.finrank ℚ (E i) ≤ 2)
    (hαE : ∀ i ∈ L, (α i : F) ∈ E i) (hβE : ∀ i ∈ L, (β i : F) ∈ E i)
    (hβ : ∀ i ∈ L, β i ∉ 𝔓)
    (hunram : ∀ m : ℤ, (m : 𝓞 F) ∈ 𝔓 ^ K → ((p ^ K : ℕ) : ℤ) ∣ m)
    (c : ℝ) (hc : 1 ≤ c)
    (hα' : ∀ i ∈ L, ∀ σ : F →ₐ[ℚ] ℂ, ‖σ (α i : F)‖ ≤ c)
    (hβ' : ∀ i ∈ L, ∀ σ : F →ₐ[ℚ] ℂ, ‖σ (β i : F)‖ ≤ c)
    (hlt : (2 * c ^ (2 * k)) ^ 4 ^ k < ((p ^ K : ℕ) : ℝ))
    (r : ℕ)
    (hr : ∀ S ∈ L.powersetCard k, ((L.powersetCard k).filter (fun S' =>
      (∏ i ∈ S, α i) * (∏ i ∈ S', β i) = (∏ i ∈ S', α i) * (∏ i ∈ S, β i))).card ≤ r) :
    L.card.choose k ≤ r * n := by
  refine choose_le_of_quadratic_lines 𝔓 hK hn L k α β E hE hαE hβE hβ ?_ (p ^ K) hunram c hc
    hα' hβ' hlt r hr
  intro i hi
  refine pow_sub_pow_mem_of_dvd_U (𝔓 ^ K) (P i) (Q i) (α i) (β i) (hP i hi) (hQ i hi) n
    ((p : ℤ) ^ K) ?_ (hU i hi)
  have := Ideal.pow_mem_pow hp𝔓 K
  simpa using this

end Atlas.ProductLemma
