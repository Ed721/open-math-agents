import Mathlib

/-! A sufficient weighted counting inequality for prime pairs of difference six. -/
namespace GapSixMoment

/-- The exponent is zero for a prime, one for a semiprime, and counts repeated factors. -/
def exponent (n : ℕ) : ℕ := n.primeFactorsList.length - 1

private theorem positive_exponent {n : ℕ} (hn : 2 ≤ n) (hc : ¬ n.Prime) :
    1 ≤ exponent n := by
  have hprod := Nat.prod_primeFactorsList (n := n) (by omega)
  cases h : n.primeFactorsList with
  | nil => simp [h] at hprod; omega
  | cons q rest =>
    cases rest with
    | nil =>
      have hq := Nat.prime_of_mem_primeFactorsList (n := n) (p := q) (by simp [h])
      simp [h] at hprod
      exact (hc (hprod ▸ hq)).elim
    | cons r tail => simp [exponent, h]

theorem pointwise_bound {n : ℕ} (hn : 2 ≤ n) {t : ℝ} (ht : 0 ≤ t) :
    2 * t ^ exponent n - (2*t) ^ exponent n ≤ if n.Prime then (1 : ℝ) else 0 := by
  split_ifs with hp
  · norm_num [exponent, Nat.primeFactorsList_prime hp]
  · have hpow : (2 : ℝ)^1 ≤ 2 ^ exponent n :=
      pow_le_pow_right₀ (by norm_num) (positive_exponent hn hp)
    rw [mul_pow]
    exact sub_nonpos.mpr (mul_le_mul_of_nonneg_right (by simpa using hpow) (pow_nonneg ht _))

/-- Sum over prime left endpoints in the interval (x,2x]. -/
noncomputable def moment (x : ℕ) (t : ℝ) : ℝ :=
  ∑ p ∈ (Finset.Ioc x (2*x)).filter Nat.Prime, t ^ exponent (p+6)

theorem interval_bound (x : ℕ) {t : ℝ} (ht : 0 ≤ t) :
    2 * moment x t - moment x (2*t) ≤
      (((Finset.Ioc x (2*x)).filter (fun p => p.Prime ∧ (p+6).Prime)).card : ℝ) := by
  unfold moment
  rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
  calc
    _ ≤ ∑ p ∈ (Finset.Ioc x (2*x)).filter Nat.Prime,
        (if (p+6).Prime then (1 : ℝ) else 0) :=
      Finset.sum_le_sum fun p _ => pointwise_bound (n := p+6) (by omega) ht
    _ = _ := by simp [Finset.sum_boole, Finset.filter_filter]

theorem infinite_of_moment (h : ∀ B : ℕ, ∃ x ≥ B, ∃ t : ℝ, 0 < t ∧
    moment x (2*t) < 2 * moment x t) :
    Infinite {p : ℕ | p.Prime ∧ (p+6).Prime} := by
  apply Set.infinite_coe_iff.mpr
  rw [Set.infinite_iff_exists_gt]
  intro B
  obtain ⟨x,hx,t,ht,hpos⟩ := h B
  have hcount := lt_of_lt_of_le (sub_pos.mpr hpos) (interval_bound x ht.le)
  have hnat : 0 < ((Finset.Ioc x (2*x)).filter (fun p => p.Prime ∧ (p+6).Prime)).card := by
    exact_mod_cast hcount
  obtain ⟨p,hp⟩ := Finset.card_pos.mp hnat
  obtain ⟨hi,hpair⟩ := Finset.mem_filter.mp hp
  exact ⟨p, hpair, lt_of_le_of_lt hx (Finset.mem_Ioc.mp hi).1⟩

end GapSixMoment

#print axioms GapSixMoment.infinite_of_moment
