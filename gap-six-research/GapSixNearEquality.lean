import Mathlib

namespace GapSixNearEquality

private theorem abs_multiple {M t : ℤ} (hM : 0 ≤ M) (ht : t ≠ 0) :
    M ≤ |M*t| := by
  have hp := abs_pos.mpr ht
  have h1 : 0 ≤ |t|-1 := by omega
  rw [abs_mul, abs_of_nonneg hM]
  nlinarith [mul_nonneg hM h1]

/-- If both cofactors are one modulo M and the product of the two
    differences is small, the larger labels themselves differ by six. -/
theorem extract_gap {M A B p q : ℤ} (hm : 7 ≤ M) (ha : 0 ≤ A)
    (eqn : (1+M*B)*q - (1+M*A)*p = 6)
    (window : |((1+M*A)-(1+M*B))*(q-p)| < M*(M-6)) : q = p+6 := by
  by_cases same : A=B
  · subst B
    have hd : (1+M*A) ∣ (6:ℤ) := ⟨q-p, by nlinarith [eqn]⟩
    have hb := Int.le_of_dvd (by norm_num : (0:ℤ)<6) hd
    have hz : A=0 := by
      by_contra hn
      have h1 : 0 ≤ A-1 := by omega
      nlinarith [mul_nonneg (show 0 ≤ M by omega) h1]
    subst A
    nlinarith
  · by_contra no
    have hk : q-p-6 = M*(A*p-B*q) := by nlinarith [eqn]
    have hn : A*p-B*q ≠ 0 := by intro h; rw [h, mul_zero] at hk; omega
    have hkm := abs_multiple (by omega : 0 ≤ M) hn
    rw [← hk] at hkm
    have hu : |q-p-6| ≤ |q-p|+6 := by
      simpa using (abs_sub (q-p) (6:ℤ))
    have hkmin : M-6 ≤ |q-p| := by omega
    have hc := abs_multiple (by omega : 0 ≤ M) (sub_ne_zero.mpr same)
    have hid : (1+M*A)-(1+M*B)=M*(A-B) := by ring
    rw [hid, abs_mul] at window
    exact (not_lt_of_ge (mul_le_mul hc hkmin (by omega) (abs_nonneg _))) window

/-- An unbounded supply of actual prime labels in the separation window
    proves the precise infinite-subtype statement used by the problem. -/
theorem infinite_of_windows
    (hits : ∀ bound : ℕ, ∃ (p q : ℕ) (M A B : ℤ), bound < p ∧
      p.Prime ∧ q.Prime ∧ 7 ≤ M ∧ 0 ≤ A ∧
      (1+M*B)*(q:ℤ) - (1+M*A)*(p:ℤ) = 6 ∧
      |((1+M*A)-(1+M*B))*((q:ℤ)-(p:ℤ))| < M*(M-6)) :
    Infinite {p : ℕ | Prime p ∧ Prime (p+6)} := by
  apply Set.infinite_coe_iff.mpr
  apply Set.infinite_iff_exists_gt.mpr
  intro bound
  obtain ⟨p,q,M,A,B,hgt,hp,hq,hm,ha,eqn,win⟩ := hits bound
  have heq := extract_gap hm ha eqn win
  have hnat : q = p+6 := by exact_mod_cast heq
  subst q
  exact ⟨p, ⟨Nat.prime_iff.mp hp, Nat.prime_iff.mp hq⟩, hgt⟩

end GapSixNearEquality

#print axioms GapSixNearEquality.extract_gap
#print axioms GapSixNearEquality.infinite_of_windows
