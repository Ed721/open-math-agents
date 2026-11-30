import Ramsey66Checker
import Ramsey66Data

/-! Kolodyazhny's 66-vertex triangle-free Ramsey witness, checked by replaying
a finite certificate with ordinary Lean kernel reduction. -/

namespace Ramsey66
open Finset SimpleGraph

private inductive Checked : List State → List Packet → Prop where
  | done : Checked [] []
  | more {before after : List State} {ops : List Nat} {tail : List Packet}
      (check : run before ops = some after) (rest : Checked after tail) :
      Checked before ((ops, after) :: tail)

private theorem replay {before : List State} {program : List Packet}
    (h : Checked before program) : RefutedList before := by
  induction h with
  | done => intro p hp; simp at hp
  | more check _ ih => exact run_sound check ih

set_option maxHeartbeats 0 in
set_option maxRecDepth 100000 in
private theorem checked : Checked [(fullMask,14)] packets := by
  unfold packets
  repeat' (apply Checked.more; · decide +kernel)
  exact Checked.done

/-- The matrix has no independent set of size 14. -/
theorem no_independent_fourteen (s : Finset Vertex) (ind : graph.IsIndepSet s) :
    s.card < 14 := by
  have bound : Refuted (fullMask,14) := replay checked (fullMask,14) (by simp)
  exact bound s (by rw [fullSet]; exact Finset.subset_univ s) ind

/-- The explicit 66-vertex witness proves the lower bound R(3,14) ≥ 67. -/
theorem ramsey_witness :
    ∃ G : SimpleGraph (Fin 66), G.CliqueFree 3 ∧ G.indepNum ≤ 13 := by
  refine ⟨graph, graph_triangleFree, ?_⟩
  obtain ⟨s, hs⟩ := graph.exists_isNIndepSet_indepNum
  have size := no_independent_fourteen s hs.isIndepSet
  rw [hs.card_eq] at size
  omega

theorem H_sixty_six : Erdos151.H 66 ≤ 13 := by
  have many : ∃ s, graph.IsNIndepSet (Erdos151.H 66) s := by
    have h0 : 0 ∈ {k | ∀ G : SimpleGraph (Fin 66), G.CliqueFree 3 →
        ∃ s, G.IsNIndepSet k s} := fun _ _ => ⟨∅, by simp [isNIndepSet_iff]⟩
    have bounded : BddAbove {k | ∀ G : SimpleGraph (Fin 66), G.CliqueFree 3 →
        ∃ s, G.IsNIndepSet k s} := by
      refine ⟨66, fun k hk => ?_⟩
      obtain ⟨s, hs⟩ := hk ⊥ (cliqueFree_bot (by decide))
      simpa [← hs.card_eq] using s.card_le_univ
    exact (Nat.sSup_mem ⟨0, h0⟩ bounded : Erdos151.H 66 ∈
      {k | ∀ G : SimpleGraph (Fin 66), G.CliqueFree 3 → ∃ s, G.IsNIndepSet k s})
      graph graph_triangleFree
  obtain ⟨s, hs⟩ := many
  have size := no_independent_fourteen s hs.isIndepSet
  rw [hs.card_eq] at size
  omega

end Ramsey66

#print axioms Ramsey66.graph_triangleFree
#print axioms Ramsey66.ramsey_witness
#print axioms Ramsey66.H_sixty_six
