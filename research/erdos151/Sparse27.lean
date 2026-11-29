import OMAReductions.R_RamseyNumbers_ramsey_number_three_nine_R2

/-! Density lemma extracted from the checked R(3,9) proof, reduction 2.
We reuse the neighborhood and classification argument of sturdy4days and the
authors of its three checked inputs. The conclusion applies directly on 27 vertices. -/
open Finset SimpleGraph RamseyNumbers
namespace Erdos151Transfer
open OMA.R_RamseyNumbers_ramsey_number_three_nine_R2

theorem sparse27 (h1 : OMA.R_RamseyNumbers_ramsey_number_three_nine_R2.H1) (h2 : OMA.R_RamseyNumbers_ramsey_number_three_nine_R2.H2)
    (h3 : OMA.R_RamseyNumbers_ramsey_number_three_nine_R2.H3) (K : SimpleGraph (Fin 27)) [DecidableRel K.Adj]
    (tk : K.CliqueFree 3) (ed : K.edgeFinset.card ≤ 80) :
    ∃ S, K.IsNIndepSet 8 S := by
  classical
  by_contra no
  have ik : Kᶜ.CliqueFree 8 := by
    intro s hs
    exact no ⟨s, (by simpa using hs)⟩
  have mn := RamseyDeficiency.min_four_of_small K tk ik ed h1
  obtain ⟨v,hv⟩ := Ramsey39.focused21 K tk ik mn ed h1
  let N := K.neighborFinset v
  let B := Kᶜ.neighborFinset v
  let D := K.induce (B : Set (Fin 27))
  let A := fun i : N => (univ : Finset B).filter fun x => K.Adj i.val x.val
  obtain ⟨bc,nc,td,id,ec,rows,total,avoid⟩ := hv
  change D.edgeFinset.card + 5 + (∑ i, (A i).card) = 80 at total
  change ∀ S : Finset B, Dᶜ.IsClique S → ((univ : Finset N).filter fun i => Disjoint (A i) S).card + S.card ≤ 7 at avoid
  change D.edgeFinset.card = 51 ∨ (D.edgeFinset.card = 52 ∧ ∃ w, D.degree w ≤ 3) at ec
  rcases ec with e51 | ⟨e52,w,low⟩
  · rw [e51] at total
    have rowSum : (∑ i : N, (A i).card) = 24 := by omega
    obtain ⟨vs,unique,full,member⟩ := h2 B D bc td id e51
    obtain ⟨F,hF,weight,obstruction⟩ := Ramsey39.five_rows D nc A rows rowSum avoid
    exact GlueSeed.graph_four_no_five D vs unique full F hF weight obstruction member
  · have high := h3 B D bc td id e52 w
    omega

#print axioms sparse27
end Erdos151Transfer
