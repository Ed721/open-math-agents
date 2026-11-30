import Mathlib

/-!
# A factorization test for prime pairs of difference six

The residue-class argument is adapted from the accepted Left to Solve proof
of MathOverflow 513625 at commit 22025b0b6edb98fb7c6ead83468e3415023b1858.
The helpers `not_prime_of_mul` and `split` below come from that proof.
This file treats both residue classes of gap-six pairs and proves an unbounded equivalence.
Adapted helpers by @rexmhall09 (PR 41878), Apache-2.0.
-/

namespace GapSixFactorization
/-- Step 1: a natural number equal to a product of two integers `≥ 2` is not prime. -/
lemma not_prime_of_mul {m : ℕ} {u v : ℤ} (hu : 2 ≤ u) (hv : 2 ≤ v) (h : (m : ℤ) = u * v) :
    ¬ m.Prime := by
  intro hp
  have hdvd : (u.toNat) ∣ m := by
    refine ⟨v.toNat, ?_⟩
    have : ((u.toNat * v.toNat : ℕ) : ℤ) = u * v := by
      push_cast; rw [Int.toNat_of_nonneg (by omega), Int.toNat_of_nonneg (by omega)]
    exact_mod_cast h.trans this.symm
  rcases (Nat.dvd_prime hp).mp hdvd with h1 | h1
  · omega
  · -- u = m forces v = 1, contradicting v ≥ 2
    have hu' : (u.toNat : ℤ) = u := Int.toNat_of_nonneg (by omega)
    rw [h1] at hu'
    rw [← hu'] at h
    have hm : (0 : ℤ) < m := by exact_mod_cast hp.pos
    nlinarith

/-- Step 2: a composite number `m ≥ 2` coprime to `6` splits as `a · b` with `a, b ≥ 5`,
both `≡ ±1 (mod 6)`. -/
lemma split {m : ℕ} (hm : 2 ≤ m) (hnp : ¬ m.Prime) (h2 : m % 2 = 1) (h3 : m % 3 ≠ 0) :
    ∃ a b : ℕ, m = a * b ∧ 5 ≤ a ∧ 5 ≤ b ∧ (a % 6 = 1 ∨ a % 6 = 5) ∧ (b % 6 = 1 ∨ b % 6 = 5) := by
  -- take a to be the least prime factor of m; it is a proper factor since m is not prime
  have hm1 : m ≠ 1 := by omega
  obtain ⟨a, ha, ha1, ham⟩ : ∃ a, a ∣ m ∧ 2 ≤ a ∧ a < m :=
    ⟨m.minFac, Nat.minFac_dvd m, (Nat.minFac_prime hm1).two_le,
      (Nat.not_prime_iff_minFac_lt hm).mp hnp⟩
  obtain ⟨b, rfl⟩ := ha
  have hb : 2 ≤ b := by
    rcases Nat.lt_or_ge b 2 with h | h
    · interval_cases b <;> omega
    · exact h
  -- neither factor is divisible by 2 or 3
  have a2 : a % 2 = 1 := by
    rcases Nat.mod_two_eq_zero_or_one a with h | h
    · exfalso; have : 2 ∣ a * b := Dvd.dvd.mul_right (Nat.dvd_of_mod_eq_zero h) b; omega
    · exact h
  have b2 : b % 2 = 1 := by
    rcases Nat.mod_two_eq_zero_or_one b with h | h
    · exfalso; have : 2 ∣ a * b := Dvd.dvd.mul_left (Nat.dvd_of_mod_eq_zero h) a; omega
    · exact h
  have a3 : a % 3 ≠ 0 := fun h => h3 (Nat.mod_eq_zero_of_dvd
    (Dvd.dvd.mul_right (Nat.dvd_of_mod_eq_zero h) b))
  have b3 : b % 3 ≠ 0 := fun h => h3 (Nat.mod_eq_zero_of_dvd
    (Dvd.dvd.mul_left (Nat.dvd_of_mod_eq_zero h) a))
  exact ⟨a, b, rfl, by omega, by omega, by omega, by omega⟩


/-- Indices of composite numbers of the form 6k+1, via their two possible
factorizations (6u+1)(6v+1) and (6u-1)(6v-1). -/
def blockedPlus (k : ℕ) : Prop :=
  ∃ u v : ℤ, 1 ≤ u ∧ 1 ≤ v ∧
    ((k : ℤ) = 6*u*v + u + v ∨ (k : ℤ) = 6*u*v - u - v)

theorem composite_iff_blocked {k : ℕ} (hk : 1 ≤ k) :
    ¬ (6*k+1).Prime ↔ blockedPlus k := by
  constructor
  · intro hc
    obtain ⟨a,b,hab,ha,hb,hra,hrb⟩ := split (m := 6*k+1) (by omega) hc (by omega) (by omega)
    have hm : 1 = (a % 6 * (b % 6)) % 6 := by
      calc
        1 = (6*k+1) % 6 := by omega
        _ = _ := by rw [hab, Nat.mul_mod]
    have he : 6*(k : ℤ)+1 = (a : ℤ)*b := by exact_mod_cast hab
    rcases hra with ha1 | ha5 <;> rcases hrb with hb1 | hb5
    · refine ⟨↑(a/6), ↑(b/6), by omega, by omega, Or.inl ?_⟩
      have ea : (a : ℤ) = 6*(↑(a/6) : ℤ)+1 := by omega
      have eb : (b : ℤ) = 6*(↑(b/6) : ℤ)+1 := by omega
      rw [ea, eb] at he
      nlinarith only [he]
    · simp [ha1,hb5] at hm
    · simp [ha5,hb1] at hm
    · refine ⟨↑((a+1)/6), ↑((b+1)/6), by omega, by omega, Or.inr ?_⟩
      have ea : (a : ℤ) = 6*(↑((a+1)/6) : ℤ)-1 := by omega
      have eb : (b : ℤ) = 6*(↑((b+1)/6) : ℤ)-1 := by omega
      rw [ea, eb] at he
      nlinarith only [he]
  · rintro ⟨u,v,hu,hv,h | h⟩
    · apply not_prime_of_mul (u := 6*u+1) (v := 6*v+1) (by omega) (by omega)
      push_cast
      nlinarith only [h]
    · apply not_prime_of_mul (u := 6*u-1) (v := 6*v-1) (by omega) (by omega)
      push_cast
      nlinarith only [h]

theorem gap_six_iff {k : ℕ} (hk : 1 ≤ k) :
    ((6*k+1).Prime ∧ (6*k+7).Prime) ↔ (¬blockedPlus k ∧ ¬blockedPlus (k+1)) := by
  have hnext : 6*k+7 = 6*(k+1)+1 := by omega
  rw [hnext, ← composite_iff_blocked hk, ← composite_iff_blocked (k := k+1) (by omega)]
  simp


/-- Indices of composite numbers of the form 6k-1. The two factors have
opposite residue classes, so a single polynomial suffices. -/
def blockedMinus (k : ℕ) : Prop :=
  ∃ u v : ℤ, 1 ≤ u ∧ 1 ≤ v ∧ (k : ℤ) = 6*u*v - u + v

theorem composite_minus_iff_blocked {k : ℕ} (hk : 1 ≤ k) :
    ¬ (6*k-1).Prime ↔ blockedMinus k := by
  constructor
  · intro hc
    obtain ⟨a,b,hab,ha,hb,hra,hrb⟩ := split (m := 6*k-1) (by omega) hc (by omega) (by omega)
    have hm : 5 = (a % 6 * (b % 6)) % 6 := by
      calc
        5 = (6*k-1) % 6 := by omega
        _ = _ := by rw [hab, Nat.mul_mod]
    have he' : ((6*k-1 : ℕ) : ℤ) = (a : ℤ)*b := by exact_mod_cast hab
    have ee : ((6*k-1 : ℕ) : ℤ) = 6*(k : ℤ)-1 := by omega
    rw [ee] at he'
    rcases hra with ha1 | ha5 <;> rcases hrb with hb1 | hb5
    · simp [ha1,hb1] at hm
    · refine ⟨↑(a/6), ↑((b+1)/6), by omega, by omega, ?_⟩
      have ea : (a : ℤ) = 6*(↑(a/6) : ℤ)+1 := by omega
      have eb : (b : ℤ) = 6*(↑((b+1)/6) : ℤ)-1 := by omega
      rw [ea, eb] at he'
      nlinarith only [he']
    · refine ⟨↑(b/6), ↑((a+1)/6), by omega, by omega, ?_⟩
      have ea : (a : ℤ) = 6*(↑((a+1)/6) : ℤ)-1 := by omega
      have eb : (b : ℤ) = 6*(↑(b/6) : ℤ)+1 := by omega
      rw [ea, eb] at he'
      nlinarith only [he']
    · simp [ha5,hb5] at hm
  · rintro ⟨u,v,hu,hv,h⟩
    apply not_prime_of_mul (u := 6*u+1) (v := 6*v-1) (by omega) (by omega)
    have ee : ((6*k-1 : ℕ) : ℤ) = 6*(k : ℤ)-1 := by omega
    rw [ee]
    nlinarith only [h]

theorem gap_six_minus_iff {k : ℕ} (hk : 1 ≤ k) :
    ((6*k-1).Prime ∧ (6*k+5).Prime) ↔ (¬blockedMinus k ∧ ¬blockedMinus (k+1)) := by
  have hnext : 6*k+5 = 6*(k+1)-1 := by omega
  rw [hnext, ← composite_minus_iff_blocked hk, ← composite_minus_iff_blocked (k := k+1) (by omega)]
  simp

theorem unbounded_gap_six_iff :
    (∀ B : ℕ, ∃ p > B, p.Prime ∧ (p+6).Prime) ↔
    (∀ K : ℕ, ∃ k > K, (¬blockedPlus k ∧ ¬blockedPlus (k+1)) ∨
                        (¬blockedMinus k ∧ ¬blockedMinus (k+1))) := by
  constructor
  · intro h K
    obtain ⟨p, hlarge, hp, hp6⟩ := h (6*K+7)
    have hn2 : ¬ 2 ∣ p := by
      intro hd
      rcases (Nat.dvd_prime hp).mp hd with h | h <;> omega
    have hn3 : ¬ 3 ∣ p := by
      intro hd
      rcases (Nat.dvd_prime hp).mp hd with h | h <;> omega
    have hodd : (p % 6) % 2 ≠ 0 := by
      rw [Nat.mod_mod_of_dvd p (by decide : 2 ∣ 6)]
      exact fun hz => hn2 (Nat.dvd_of_mod_eq_zero hz)
    have hthree : (p % 6) % 3 ≠ 0 := by
      rw [Nat.mod_mod_of_dvd p (by decide : 3 ∣ 6)]
      exact fun hz => hn3 (Nat.dvd_of_mod_eq_zero hz)
    have residues : p % 6 = 1 ∨ p % 6 = 5 := by
      have hlt := Nat.mod_lt p (by decide : 0 < 6)
      interval_cases hval : p % 6 <;> simp_all
    rcases residues with hr | hr
    · refine ⟨p/6, by omega, Or.inl ((gap_six_iff (k := p/6) (by omega)).mp ?_)⟩
      convert And.intro hp hp6 using 2 <;> omega
    · refine ⟨(p+1)/6, by omega, Or.inr ((gap_six_minus_iff (k := (p+1)/6) (by omega)).mp ?_)⟩
      convert And.intro hp hp6 using 2 <;> omega
  · intro h B
    obtain ⟨k,hk,hp | hm⟩ := h B
    · obtain ⟨ha,hb⟩ := (gap_six_iff (k := k) (by omega)).mpr hp
      exact ⟨6*k+1, by omega, ha, hb⟩
    · obtain ⟨ha,hb⟩ := (gap_six_minus_iff (k := k) (by omega)).mpr hm
      exact ⟨6*k-1, by omega, ha, by convert hb using 1; omega⟩

theorem infinite_gap_six_iff :
    Set.Infinite {p : ℕ | p.Prime ∧ (p+6).Prime} ↔
    (∀ K : ℕ, ∃ k > K, (¬blockedPlus k ∧ ¬blockedPlus (k+1)) ∨
                        (¬blockedMinus k ∧ ¬blockedMinus (k+1))) := by
  rw [Set.infinite_iff_exists_gt]
  simpa only [Set.mem_ofPred_eq, exists_prop, and_comm, and_left_comm, and_assoc] using
    unbounded_gap_six_iff

end GapSixFactorization
#print axioms GapSixFactorization.infinite_gap_six_iff
