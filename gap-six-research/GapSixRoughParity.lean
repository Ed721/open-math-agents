import Mathlib

namespace GapSixRoughParity

private theorem lower_bound_prod (b : ℕ) (l : List ℕ) (hl : ∀ a ∈ l, b ≤ a) :
    b ^ l.length ≤ l.prod := by
  induction l with
  | nil => simp
  | cons a t ih =>
    rw [List.length_cons, pow_succ, List.prod_cons, Nat.mul_comm a t.prod]
    exact Nat.mul_le_mul (ih fun x hx => hl x (List.mem_cons_of_mem a hx))
      (hl a List.mem_cons_self)

/-- For a sufficiently rough integer, the number of factors modulo m detects primes. -/
theorem prime_iff_factor_count {n b m : ℕ} (hn : n ≠ 0) (hb : 0 < b) (hm : 1 < m)
    (hsize : n < b ^ (m + 1)) (hrough : ∀ p ∈ n.primeFactorsList, b ≤ p) :
    n.Prime ↔ n.primeFactorsList.length % m = 1 := by
  have hprod := Nat.prod_primeFactorsList hn
  constructor
  · intro hp
    simp [Nat.primeFactorsList_prime hp, Nat.mod_eq_of_lt hm]
  · intro hres
    have hlen : n.primeFactorsList.length < m + 1 := by
      by_contra! h
      have hpow := Nat.pow_le_pow_right hb h
      have hbound := lower_bound_prod b n.primeFactorsList hrough
      omega
    have hlt : n.primeFactorsList.length < m := by
      by_contra! h
      have heq : n.primeFactorsList.length = m := by omega
      simp [heq] at hres
    rw [Nat.mod_eq_of_lt hlt] at hres
    obtain ⟨p, hlist⟩ := List.length_eq_one_iff.mp hres
    have hp : p.Prime := Nat.prime_of_mem_primeFactorsList (by simp [hlist] : p ∈ n.primeFactorsList)
    have heq : p = n := by simpa [hlist] using hprod
    exact heq ▸ hp

/-- At the cube-root cutoff, odd factor counts on the two endpoints detect a prime pair. -/
theorem gap_six_iff_both_odd {n b : ℕ} (hn : 0 < n) (hb : 0 < b)
    (hsize : n + 6 < b ^ 3) (hleft : ∀ p ∈ n.primeFactorsList, b ≤ p)
    (hright : ∀ p ∈ (n + 6).primeFactorsList, b ≤ p) :
    n.Prime ∧ (n + 6).Prime ↔
      n.primeFactorsList.length % 2 = 1 ∧ (n + 6).primeFactorsList.length % 2 = 1 :=
  and_congr (prime_iff_factor_count hn.ne' hb (by decide) (lt_trans (by omega) hsize) hleft)
    (prime_iff_factor_count (by omega) hb (by decide) hsize hright)

end GapSixRoughParity
