import Mathlib

/-! Algebraic core of the proof of  Mo(G) ≤ n m − min σ  (c82).
Setting (from the graph proof): n = |V(G)|; for every non-root vertex x of a BFS tree,
τ x = size of the subtree of x,  D x = σ(x) − σ(parent x),  δ x = n − |D x| (the edge deficiency).
Graph-theoretic inputs, proved by hand in the paper:
  0 ≤ τ ≤ n,  |D| ≤ n,  D ≤ n − 2τ,  Σ τ·D ≥ 0 (telescoping),  Σ τ = σ(r). -/

/-- Pointwise inequality: δ ≥ τ + τ·D/n. -/
theorem pointwise (n τ D : ℝ) (hn : 0 < n) (hτ0 : 0 ≤ τ) (hτn : τ ≤ n)
    (hD : |D| ≤ n) (hDτ : D ≤ n - 2 * τ) :
    τ + τ * D / n ≤ n - |D| := by
  have hD1 : -n ≤ D := by have := neg_abs_le D; linarith
  have key : n * τ + τ * D ≤ n * (n - |D|) := by
    rcases le_total 0 D with h | h
    · rw [abs_of_nonneg h]
      nlinarith [mul_nonneg hτ0 (sub_nonneg.2 hτn), mul_nonneg hτ0 hτ0, mul_nonneg hτ0 h,
                 mul_nonneg h (sub_nonneg.2 hτn), mul_nonneg hτ0 (sub_nonneg.2 hDτ),
                 mul_nonneg (sub_nonneg.2 hDτ) (sub_nonneg.2 hτn)]
    · rw [abs_of_nonpos h]
      nlinarith [mul_nonneg (sub_nonneg.2 hτn) (by linarith : 0 ≤ n + D)]
  have : τ + τ * D / n = (n * τ + τ * D) / n := by field_simp
  rw [this, div_le_iff₀ hn]
  nlinarith [key]

/-- Summed form: Σ δ ≥ Σ τ when Σ τ·D ≥ 0. -/
theorem summed {ι : Type*} [Fintype ι] (n : ℝ) (hn : 0 < n) (τ D : ι → ℝ)
    (h0 : ∀ x, 0 ≤ τ x) (hτn : ∀ x, τ x ≤ n) (hD : ∀ x, |D x| ≤ n)
    (hDτ : ∀ x, D x ≤ n - 2 * τ x) (htele : 0 ≤ ∑ x, τ x * D x) :
    ∑ x, τ x ≤ ∑ x, (n - |D x|) := by
  have h1 : ∀ x, τ x + τ x * D x / n ≤ n - |D x| := fun x =>
    pointwise n (τ x) (D x) hn (h0 x) (hτn x) (hD x) (hDτ x)
  have h2 : ∑ x, (τ x + τ x * D x / n) ≤ ∑ x, (n - |D x|) := Finset.sum_le_sum fun x _ => h1 x
  have h3 : ∑ x, (τ x + τ x * D x / n) = ∑ x, τ x + (∑ x, τ x * D x) / n := by
    rw [Finset.sum_add_distrib, ← Finset.sum_div]
  have h4 : 0 ≤ (∑ x, τ x * D x) / n := div_nonneg htele hn.le
  linarith

#print axioms pointwise
#print axioms summed

/-- Mutation control: dropping the hypothesis D ≤ n − 2τ must make `pointwise` false
(n = 4, τ = 3, D = 4: then τ + τD/n = 6 > n − |D| = 0). -/
example : ¬ (3 + 3 * 4 / (4:ℝ) ≤ 4 - |(4:ℝ)|) := by
  norm_num [abs_of_nonneg]
