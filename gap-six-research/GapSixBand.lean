import Mathlib

namespace GapSixBand

/-- Prime starts whose partner has survived the chosen small-prime cutoff. -/
def starts (x z : ℕ) : Finset ℕ :=
  (Finset.Ioc x (2*x)).filter fun p => p.Prime ∧ z < (p+6).minFac

/-- Distinct factors still capable of witnessing compositeness of the partner. -/
def hits (x z m : ℕ) : ℕ :=
  (m.primeFactors.filter fun r => z < r ∧ r^2 ≤ 2*x+6).card

theorem cover {x z p : ℕ} (hp : p ∈ starts x z) :
    1 ≤ hits x z (p+6) + (if (p+6).Prime then 1 else 0) := by
  by_cases h : (p+6).Prime
  · simp [h]
  · obtain ⟨hi, _, hz⟩ := Finset.mem_filter.mp hp
    have hupper := (Finset.mem_Ioc.mp hi).2
    have hsq := Nat.minFac_sq_le_self (n := p+6) (by omega) h
    have hfactor : (p+6).minFac ∈ (p+6).primeFactors :=
      Nat.mem_primeFactors.mpr ⟨Nat.minFac_prime (by omega), Nat.minFac_dvd _, by omega⟩
    have hpos : 0 < hits x z (p+6) := Finset.card_pos.mpr
      ⟨(p+6).minFac, Finset.mem_filter.mpr ⟨hfactor, hz, by omega⟩⟩
    simp only [if_neg h, Nat.add_zero]
    omega

theorem interval_bound (x z : ℕ) :
    (starts x z).card ≤ (∑ p ∈ starts x z, hits x z (p+6)) +
      ((starts x z).filter fun p => (p+6).Prime).card := by
  have hh := Finset.sum_le_sum (s := starts x z) (fun p hp => cover hp)
  simpa [Finset.sum_add_distrib, Finset.sum_boole] using hh

theorem infinite_of_fewer_hits (h : ∀ B : ℕ, ∃ x ≥ B, ∃ z : ℕ,
    (∑ p ∈ starts x z, hits x z (p+6)) < (starts x z).card) :
    Infinite {p : ℕ | p.Prime ∧ (p+6).Prime} := by
  apply Set.infinite_coe_iff.mpr
  rw [Set.infinite_iff_exists_gt]
  intro B
  obtain ⟨x,hx,z,hs⟩ := h B
  have hc := interval_bound x z
  obtain ⟨p,hp⟩ := Finset.card_pos.mp
    (show 0 < ((starts x z).filter fun p => (p+6).Prime).card by omega)
  obtain ⟨hp0,hq⟩ := Finset.mem_filter.mp hp
  obtain ⟨hi,hpprime,_⟩ := Finset.mem_filter.mp hp0
  exact ⟨p, ⟨hpprime,hq⟩, lt_of_le_of_lt hx (Finset.mem_Ioc.mp hi).1⟩

end GapSixBand

#print axioms GapSixBand.infinite_of_fewer_hits
