import Mathlib

namespace GapSixSpread

private theorem square_mod_four (a : ℤ) : a^2 % 4 = 0 ∨ a^2 % 4 = 1 := by
  rw [pow_two, Int.mul_emod]
  have h0 := Int.emod_nonneg a (by decide : (4 : ℤ) ≠ 0)
  have h1 := Int.emod_lt_of_pos a (by decide : (0 : ℤ) < 4)
  interval_cases (a % 4) <;> norm_num

/-- Distinct integer squares cannot differ by six. -/
theorem no_square_gap_six (a b : ℤ) : a^2 ≠ b^2 + 6 := by
  rcases square_mod_four a with ha | ha <;>
    rcases square_mod_four b with hb | hb <;> omega

/-- In two centered odd factorizations six apart, the absolute difference
    between the squared half-spreads plus the shift is at least the sum
    of their centers. -/
theorem spread_separation {s t a b : ℤ} (hs : 0 ≤ s) (ht : 0 ≤ t)
    (h : (t - b)*(t + b) = (s - a)*(s + a) + 6) :
    s + t ≤ |6 + b^2 - a^2| := by
  have hdiff : 6 + b^2 - a^2 = (t - s)*(t + s) := by nlinarith
  have hne : t ≠ s := by
    intro hsame
    subst t
    exact no_square_gap_six a b (by nlinarith)
  have hone : (1 : ℤ) ≤ |t-s| := by
    rcases lt_or_gt_of_ne hne with hlt | hgt
    · rw [abs_of_neg (by omega : t-s < 0)]; omega
    · rw [abs_of_nonneg (by omega : 0 ≤ t-s)]; omega
  rw [hdiff, abs_mul, abs_of_nonneg (by omega : 0 ≤ t+s)]
  nlinarith [mul_nonneg (by omega : 0 ≤ |t-s|-1) (by omega : 0 ≤ t+s)]

/-- A divisor test with ten additional units of factor spread in one class. -/
def Passes (m : ℕ) : Prop :=
  (∀ u : ℕ, m ≠ u*u) ∧ ∀ d : ℕ, d ∣ m → 1 < d →
    m ≤ d * (d + if m % 3 = 1 then 10 else 0)

/-- A large composite passing the test contains a pair of prime factors six apart. -/
theorem factor_pair_of_passes {m B : ℕ} (hm : (B+20)^2 < m)
    (pass : Passes m) (hc : ¬m.Prime) :
    ∃ q : ℕ, B < q ∧ q.Prime ∧ (q+6).Prime ∧ m = q*(q+6) := by
  let q := m.minFac
  have hm1 : m ≠ 1 := by nlinarith [Nat.zero_le B]
  have hqp : q.Prime := Nat.minFac_prime hm1
  have hq2 : 2 ≤ q := hqp.two_le
  obtain ⟨r, eqn⟩ := Nat.minFac_dvd m
  change m = q*r at eqn
  have hbound := pass.2 q (Nat.minFac_dvd m) (by omega)
  have h10 : r ≤ q+10 := by
    by_contra! h
    have hh : q*(q+10) < q*r := Nat.mul_lt_mul_of_pos_left h (by omega)
    split_ifs at hbound <;> nlinarith
  have hbig : B+10 < q := by
    by_contra! h
    have hh := Nat.mul_le_mul (show q ≤ B+20 by omega) (show r ≤ B+20 by omega)
    nlinarith
  have hr2 : 2 ≤ r := by
    by_contra! h
    interval_cases r <;> simp_all
  have hrdiv : r ∣ m := ⟨q, by simpa [Nat.mul_comm] using eqn⟩
  have hqr : q ≤ r := Nat.minFac_le_of_dvd hr2 hrdiv
  have hlt : q < r := by
    have hns := pass.1 q
    have hne : q ≠ r := by intro e; apply hns; simpa [e] using eqn
    omega
  have hres : m % 3 = 1 := by
    by_contra h
    simp [h] at hbound
    nlinarith [Nat.mul_lt_mul_of_pos_left hlt (by omega : 0 < q)]
  have hrp : r.Prime := by
    by_contra hn
    have hsmall := Nat.minFac_le_div (by omega : 0 < r) hn
    have hfac := Nat.minFac_dvd r
    have hlow : q ≤ r.minFac := Nat.minFac_le_of_dvd
      (Nat.minFac_prime (by omega : r ≠ 1)).two_le (dvd_trans hfac hrdiv)
    have hsq := Nat.mul_le_mul hlow (le_trans hlow hsmall)
    rw [Nat.mul_div_cancel' hfac] at hsq
    nlinarith [Nat.zero_le ((q-2)^2)]
  have hqo := hqp.mod_two_eq_one_iff_ne_two.mpr (by omega)
  have hro := hrp.mod_two_eq_one_iff_ne_two.mpr (by omega)
  rw [eqn, Nat.mul_mod] at hres
  have eq6 : r = q+6 := by
    have qres := Nat.mod_lt q (by decide : 0 < 3)
    have rres := Nat.mod_lt r (by decide : 0 < 3)
    have same : q % 3 = r % 3 := by
      interval_cases (q % 3) <;> interval_cases (r % 3) <;> norm_num at *
    have e3 : r % 3 + 3 * (q / 3) = q := by omega
    have ksmall : r / 3 = q / 3 + 1 ∨ r / 3 = q / 3 + 2 ∨ r / 3 = q / 3 + 3 := by omega
    rcases ksmall with h | h | h <;> omega
  exact ⟨q, by omega, hqp, eq6 ▸ hrp, eq6 ▸ eqn⟩

/-- An arbitrarily large pair passing the test yields genuinely large primes six apart. -/
theorem extract_gap_six {m B : ℕ} (hm : (B+20)^2 < m)
    (p0 : Passes m) (p6 : Passes (m+6)) :
    ∃ q : ℕ, B < q ∧ q.Prime ∧ (q+6).Prime := by
  by_cases h0 : m.Prime
  · by_cases h6 : (m+6).Prime
    · exact ⟨m, by nlinarith [Nat.zero_le B], h0, h6⟩
    · obtain ⟨q, hq, hp, hp6, _⟩ := factor_pair_of_passes (B := B) (by omega) p6 h6
      exact ⟨q, hq, hp, hp6⟩
  · obtain ⟨q, hq, hp, hp6, _⟩ := factor_pair_of_passes hm p0 h0
    exact ⟨q, hq, hp, hp6⟩

theorem prime_passes {m : ℕ} (hp : m.Prime) : Passes m := by
  constructor
  · exact fun u h => (Nat.prime_iff.mp hp).not_isSquare ⟨u, h⟩
  · intro d hd hgt
    rcases (Nat.dvd_prime hp).mp hd with h | h
    · omega
    · subst d
      have hm := hp.two_le
      split_ifs <;> nlinarith

/-- The divisor test has exactly the same infinitude question as the original
    prime-pair statement. It requires no positive-density hypothesis. -/
theorem infinite_iff_passing_pairs :
    Infinite {p : ℕ | Prime p ∧ Prime (p+6)} ↔
      ∀ B : ℕ, ∃ m : ℕ, B < m ∧ Passes m ∧ Passes (m+6) := by
  constructor
  · intro hinf B
    obtain ⟨m, ⟨hp, hp6⟩, hgt⟩ :=
      Set.infinite_iff_exists_gt.mp (Set.infinite_coe_iff.mp hinf) B
    exact ⟨m, hgt, prime_passes (Nat.prime_iff.mpr hp),
      prime_passes (Nat.prime_iff.mpr hp6)⟩
  · intro h
    apply Set.infinite_coe_iff.mpr
    apply Set.infinite_iff_exists_gt.mpr
    intro B
    obtain ⟨m, hm, p0, p6⟩ := h ((B+20)^2)
    obtain ⟨q, hq, hp, hp6⟩ := extract_gap_six hm p0 p6
    exact ⟨q, ⟨Nat.prime_iff.mp hp, Nat.prime_iff.mp hp6⟩, hq⟩

end GapSixSpread

#print axioms GapSixSpread.spread_separation
#print axioms GapSixSpread.extract_gap_six

#print axioms GapSixSpread.infinite_iff_passing_pairs
