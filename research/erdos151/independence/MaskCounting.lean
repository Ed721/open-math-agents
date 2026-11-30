import Mathlib

/-! The incidence counting for an independent pivot.
The graph enters only through the supplied mask and common-incidence conditions. -/

namespace Erdos151MaskCounting

open scoped BigOperators
open Finset

variable {I X : Type*} [Fintype I] [DecidableEq I] [Fintype X]
variable (M : X → Finset I)

def degree (i : I) : ℕ := ∑ x, if i ∈ M x then 1 else 0

def privateCount (i : I) : ℕ := ∑ x, if M x = {i} then 1 else 0

def common (i j : I) : ℕ := ∑ x, if i ∈ M x ∧ j ∈ M x then 1 else 0

def Good (k : ℕ) (i : I) : Prop := privateCount M i = 2 ∧ degree M i = k

instance (k : ℕ) (i : I) : Decidable (Good M k i) :=
  inferInstanceAs (Decidable (_ = 2 ∧ _ = k))

private theorem sum_mem (T : Finset I) :
    (∑ i : I, if i ∈ T then 1 else 0) = T.card := by
  classical
  rw [← Finset.sum_filter]
  simp

private theorem sum_degree :
    (∑ i : I, degree M i) = ∑ x : X, (M x).card := by
  unfold degree
  rw [Finset.sum_comm]
  exact Finset.sum_congr rfl (fun x _ => sum_mem (M x))

private theorem singleton_sum (T : Finset I) :
    (∑ i : I, if T = {i} then 1 else 0) = if T.card = 1 then 1 else 0 := by
  classical
  by_cases h : T.card = 1
  · obtain ⟨i, rfl⟩ := Finset.card_eq_one.mp h
    simp
  · rw [if_neg h]
    apply Finset.sum_eq_zero
    intro i _
    apply if_neg
    intro he
    apply h
    simp [he]

private theorem sum_private :
    (∑ i : I, privateCount M i) = ∑ x : X, if (M x).card = 1 then 1 else 0 := by
  classical
  unfold privateCount
  rw [Finset.sum_comm]
  exact Finset.sum_congr rfl (fun x _ => singleton_sum (M x))

private theorem incidence_identity (hne : ∀ x, (M x).Nonempty) :
    (∑ i : I, degree M i) + (∑ i : I, privateCount M i) =
      2 * Fintype.card X + ∑ x : X, ((M x).card - 2) := by
  classical
  rw [sum_degree, sum_private, ← Finset.sum_add_distrib]
  calc
    _ = ∑ x : X, (2 + ((M x).card - 2)) := by
      apply Finset.sum_congr rfl
      intro x _
      have hpos := Finset.card_pos.mpr (hne x)
      split <;> omega
    _ = _ := by simp [Finset.sum_add_distrib, Nat.mul_comm]

private theorem row_count (i : I) :
    (∑ j ∈ Finset.univ.erase i, common M i j) =
      ∑ x : X, if i ∈ M x then (M x).card - 1 else 0 := by
  classical
  unfold common
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro x _
  by_cases hi : i ∈ M x
  · simp only [hi, true_and, if_true]
    rw [← Finset.sum_filter]
    have he : (Finset.univ.erase i).filter (fun j => j ∈ M x) = (M x).erase i := by
      ext j
      simp [and_comm]
    rw [he]
    simp [Finset.card_erase_of_mem hi]
  · simp [hi]

private theorem row_upper (i : I) :
    (∑ j ∈ Finset.univ.erase i, common M i j) + privateCount M i ≤
      degree M i + ∑ x : X, ((M x).card - 2) := by
  classical
  rw [row_count]
  unfold privateCount degree
  rw [← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
  apply Finset.sum_le_sum
  intro x _
  by_cases hi : i ∈ M x
  · by_cases hs : M x = {i}
    · simp [hs]
    · have hne : (M x).card ≠ 1 := by
        intro h
        obtain ⟨j, hj⟩ := Finset.card_eq_one.mp h
        have hij : i = j := by simpa [hj] using hi
        exact hs (by simpa [hij] using hj)
      simp only [hi, if_true, hs, if_false, Nat.add_zero]
      omega
  · have hs : M x ≠ {i} := by
      intro h
      apply hi
      simp [h]
    simp [hi, hs]

/-- A row is untouched if every mask containing its label has size at most two. -/
def Untouched (i : I) : Prop := ∀ x, i ∈ M x → (M x).card ≤ 2

/-- Global counting bound from actual finite incidence masks. -/
theorem bound (k : ℕ)
    (hne : ∀ x, (M x).Nonempty)
    (hp : ∀ i, privateCount M i ≤ 2)
    (hd : ∀ i, degree M i ≤ k)
    (hcommon : ∀ i j, Good M k i → Untouched M i → i ≠ j → 1 ≤ common M i j)
    (hgood : ∀ i j, Good M k i → Untouched M i → Good M k j → i ≠ j → 2 ≤ common M i j) :
    2 * (Fintype.card I + Fintype.card X) +
      min (2 * Fintype.card I - k) ((Fintype.card I + 2) / 3) ≤
      Fintype.card I * (k + 4) := by
  classical
  let A : Finset I := Finset.univ.filter (Good M k)
  let E : ℕ := ∑ x : X, ((M x).card - 2)
  let P : ℕ := ∑ i : I, (2 - privateCount M i)
  let D : ℕ := ∑ i : I, (k - degree M i)
  have hP : P + ∑ i : I, privateCount M i = Fintype.card I * 2 := by
    dsimp [P]
    rw [← Finset.sum_add_distrib]
    simp [Nat.sub_add_cancel (hp _)]
  have hD : D + ∑ i : I, degree M i = Fintype.card I * k := by
    dsimp [D]
    rw [← Finset.sum_add_distrib]
    simp [Nat.sub_add_cancel (hd _)]
  have hident := incidence_identity M hne
  change (∑ i : I, degree M i) + (∑ i : I, privateCount M i) =
    2 * Fintype.card X + E at hident
  have hslack : Fintype.card I ≤ A.card + P + D := by
    calc
      Fintype.card I = ∑ _ : I, 1 := by simp
      _ ≤ ∑ i : I, ((if Good M k i then 1 else 0) +
          (2 - privateCount M i) + (k - degree M i)) := by
        apply Finset.sum_le_sum
        intro i _
        by_cases hg : Good M k i
        · simp [hg, hg.1, hg.2]
        · have hp' := hp i
          have hd' := hd i
          simp only [if_neg hg, zero_add]
          unfold Good at hg
          omega
      _ = A.card + P + D := by
        rw [Finset.sum_add_distrib, Finset.sum_add_distrib]
        simp [A, P, D]
  by_cases hA : ∃ i, Good M k i ∧ Untouched M i
  · obtain ⟨i, hi, hu⟩ := hA
    have hiA : i ∈ A := Finset.mem_filter.mpr ⟨Finset.mem_univ i, hi⟩
    have hrow := row_upper M i
    rw [hi.1, hi.2] at hrow
    change (∑ j ∈ Finset.univ.erase i, common M i j) + 2 ≤ k + E at hrow
    have hLo :
        (∑ j ∈ Finset.univ.erase i, (1 + if Good M k j then 1 else 0)) ≤
          ∑ j ∈ Finset.univ.erase i, common M i j := by
      apply Finset.sum_le_sum
      intro j hj
      have hji : i ≠ j := Ne.symm (Finset.mem_erase.mp hj).1
      by_cases hjg : Good M k j
      · simpa [hjg] using hgood i j hi hu hjg hji
      · simpa [hjg] using hcommon i j hi hu hji
    have hfilter : (Finset.univ.erase i).filter (Good M k) = A.erase i := by
      ext j
      simp [A]
    rw [Finset.sum_add_distrib, ← Finset.sum_filter, hfilter] at hLo
    simp only [Finset.sum_const, nsmul_eq_mul, mul_one, Finset.card_erase_of_mem hiA,
      Finset.card_erase_of_mem (Finset.mem_univ i), Finset.card_univ] at hLo
    change (Fintype.card I - 1) + (A.card - 1) ≤
      ∑ j ∈ Finset.univ.erase i, common M i j at hLo
    have ha0 : 0 < Fintype.card I := Fintype.card_pos_iff.mpr ⟨i⟩
    have hg0 : 0 < A.card := Finset.card_pos.mpr ⟨i, hiA⟩
    have ha1 : Fintype.card I - 1 + 1 = Fintype.card I :=
      Nat.sub_add_cancel ha0
    have hg1 : A.card - 1 + 1 = A.card := Nat.sub_add_cancel hg0
    suffices 2 * (Fintype.card I + Fintype.card X) + (2 * Fintype.card I - k) ≤
        Fintype.card I * (k + 4) by
      exact (Nat.add_le_add_left (min_le_left _ _) _).trans this
    simp only [Nat.mul_add]
    omega
  · let B : Finset X := Finset.univ.filter (fun x => 2 < (M x).card)
    have hcov : A ⊆ B.biUnion M := by
      intro i hi
      have hg : Good M k i := (Finset.mem_filter.mp hi).2
      have hu : ¬ Untouched M i := fun h => hA ⟨i, hg, h⟩
      unfold Untouched at hu
      push Not at hu
      obtain ⟨x, hix, hx⟩ := hu
      exact Finset.mem_biUnion.mpr ⟨x, Finset.mem_filter.mpr ⟨Finset.mem_univ x, hx⟩, hix⟩
    have hE : A.card ≤ 3 * E := by
      calc
        _ ≤ (B.biUnion M).card := Finset.card_le_card hcov
        _ ≤ ∑ x ∈ B, (M x).card := Finset.card_biUnion_le
        _ ≤ ∑ x ∈ B, 3 * ((M x).card - 2) := by
          apply Finset.sum_le_sum
          intro x hx
          have hx' : 2 < (M x).card := (Finset.mem_filter.mp hx).2
          omega
        _ ≤ 3 * E := by
          rw [← Finset.mul_sum]
          apply Nat.mul_le_mul_left
          dsimp [E]
          exact Finset.sum_le_sum_of_subset (Finset.subset_univ _)
    suffices 2 * (Fintype.card I + Fintype.card X) + ((Fintype.card I + 2) / 3) ≤
        Fintype.card I * (k + 4) by
      exact (Nat.add_le_add_left (min_le_right _ _) _).trans this
    simp only [Nat.mul_add]
    omega

theorem no_67 (hI : Fintype.card I = 8) (hX : Fintype.card X = 59)
    (hne : ∀ x, (M x).Nonempty)
    (hp : ∀ i, privateCount M i ≤ 2)
    (hd : ∀ i, degree M i ≤ 13)
    (hcommon : ∀ i j, Good M 13 i → Untouched M i → i ≠ j → 1 ≤ common M i j)
    (hgood : ∀ i j, Good M 13 i → Untouched M i → Good M 13 j →
      i ≠ j → 2 ≤ common M i j) : False := by
  have h := bound M 13 hne hp hd hcommon hgood
  rw [hI, hX] at h
  norm_num at h

end Erdos151MaskCounting

#print axioms Erdos151MaskCounting.bound

#print axioms Erdos151MaskCounting.no_67
