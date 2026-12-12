import Mathlib
-- Arithmetic steps of the lower-bound proof (the graph lemmas are checked by lower/check_lemmas.py, not here).

/-- Lemma "one jump": b^(m+1) ≤ b^m + 2b - 2 forces the exceptional case. -/
theorem exceptional (b m : ℕ) (hb : 2 ≤ b) (hm : 1 ≤ m) (h : b^(m+1) + 2 ≤ b^m + 2*b) : b = 2 ∧ m = 1 := by
  have h1 : b ≤ b^m := by
    calc b = b^1 := (pow_one b).symm
      _ ≤ b^m := Nat.pow_le_pow_right (by omega) hm
  have h2 : b^m * 2 ≤ b^m * b := Nat.mul_le_mul_left _ hb
  rw [pow_succ] at h
  have h3 : b^m + 2 ≤ 2*b := by omega
  have hb2 : b = 2 := by
    by_contra hne
    have : b^m * 3 ≤ b^m * b := Nat.mul_le_mul_left _ (by omega)
    omega
  subst hb2
  refine ⟨rfl, ?_⟩
  by_contra hne
  have : 2^2 ≤ 2^m := Nat.pow_le_pow_right (by norm_num) (by omega)
  omega

/-- The exceptional case b = 2, m = 1 is impossible. -/
theorem no_exceptional (j b1 b2 : ℤ) (h1 : b1 = 2*j-1 ∨ b1 = 2*j) (h2 : b2 = 2*j+2 ∨ b2 = 2*j+3)
    (d1 : (4:ℤ) ∣ b1) (d2 : (4:ℤ) ∣ b2) : False := by omega

/-- Geometric sums used for the block count. -/
theorem geom_two_le (b M : ℕ) (hb : 2 ≤ b) : ∑ t ∈ Finset.range (M+1), b^t ≤ 2 * b^M := by
  induction M with
  | zero => simp
  | succ M ih =>
    rw [Finset.sum_range_succ]
    have : 2 * b^M ≤ b^(M+1) := by rw [pow_succ, mul_comm]; exact Nat.mul_le_mul_left _ hb
    omega

/-- Greedy decomposition: p_{h+1} ≤ b p_h, from |Q_{h+1}| ≤ b |Q_h| + 1. -/
theorem p_step (b q q' : ℕ) (hb : 2 ≤ b) (h : q' ≤ b*q + 1) : q' + 1 ≤ b*(q+1) := by
  rw [Nat.mul_add]; omega

#print axioms exceptional
#print axioms geom_two_le
