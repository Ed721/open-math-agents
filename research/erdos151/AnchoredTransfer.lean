import FormalConjectures.ErdosProblems.«151»

/-! Ambient free sets extend across anticomplete anchor sets. -/
namespace Erdos151AnchoredTransfer

open Finset SimpleGraph

/-- Every nontrivial maximal clique is measured in the ambient graph. -/
def AmbientFree {V : Type*} (G : SimpleGraph V) (S : Finset V) : Prop :=
  ∀ K, G.IsBigMaximalClique K → ¬ K ⊆ S

/-- A free subset can be joined to the anchors if its vertices are either compatible
extras or in a set with no edges to the anchors. -/
theorem ambientFree_union_of_anticomplete {V : Type*} [DecidableEq V] (G : SimpleGraph V)
    {A R T B : Finset V}
    (separated : ∀ a ∈ A, ∀ r ∈ R, ¬ G.Adj a r)
    (compatible : AmbientFree G (A ∪ T))
    (located : B ⊆ R ∪ T) (free : AmbientFree G B) :
    AmbientFree G (A ∪ B) := by
  intro K hK hKsub
  classical
  by_cases meets : ∃ a ∈ K, a ∈ A
  · obtain ⟨a, haK, haA⟩ := meets
    apply compatible K hK
    intro x hxK
    rcases mem_union.mp (hKsub hxK) with hxA | hxB
    · exact mem_union_left T hxA
    · rcases mem_union.mp (located hxB) with hxR | hxT
      · by_cases e : a = x
        · exact mem_union_left T (e ▸ haA)
        · exact (separated a haA x hxR (hK.1.1 haK hxK e)).elim
      · exact mem_union_right A hxT
  · apply free K hK
    intro x hxK
    exact (mem_union.mp (hKsub hxK)).resolve_left (fun hxA => meets ⟨x, hxK, hxA⟩)

/-- Independent extras that are each compatible with the anchors are jointly compatible. -/
theorem ambientFree_union_of_independent_extras {V : Type*} [DecidableEq V]
    (G : SimpleGraph V) {A T : Finset V} (free : AmbientFree G A)
    (independent : ∀ x ∈ T, ∀ y ∈ T, ¬ G.Adj x y)
    (compatible : ∀ x ∈ T, AmbientFree G (insert x A)) :
    AmbientFree G (A ∪ T) := by
  intro K hK hKsub
  classical
  by_cases hKA : K ⊆ A
  · exact free K hK hKA
  · obtain ⟨x, hxK, hxA⟩ := not_subset.mp hKA
    have hxT := (mem_union.mp (hKsub hxK)).resolve_left hxA
    apply compatible x hxT K hK
    intro y hyK
    rcases mem_union.mp (hKsub hyK) with hyA | hyT
    · exact mem_insert_of_mem hyA
    · by_cases e : x = y
      · exact mem_insert.mpr (Or.inl e.symm)
      · exact (independent x hxT y hyT (hK.1.1 hxK hyK e)).elim

/-- Two nonadjacent vertices that each extend the anchors may both be used in
the residual. Neither the anchors nor the residual need be independent. -/
theorem ambientFree_union_of_pair {V : Type*} [DecidableEq V] (G : SimpleGraph V)
    {A R B : Finset V} {z w : V}
    (separated : ∀ a ∈ A, ∀ r ∈ R, ¬ G.Adj a r)
    (nonadjacent : ¬ G.Adj z w)
    (compatibleZ : AmbientFree G (insert z A))
    (compatibleW : AmbientFree G (insert w A))
    (located : B ⊆ R ∪ {z, w}) (free : AmbientFree G B) :
    AmbientFree G (A ∪ B) := by
  apply ambientFree_union_of_anticomplete G separated _ located free
  apply ambientFree_union_of_independent_extras G
  · exact fun K hK sub => compatibleZ K hK (fun _ h => mem_insert_of_mem (sub h))
  · intro x hx y hy
    simp only [mem_insert, mem_singleton] at hx hy
    rcases hx with rfl | rfl <;> rcases hy with rfl | rfl
    · exact G.irrefl
    · exact nonadjacent
    · exact fun h => nonadjacent h.symm
    · exact G.irrefl
  · intro x hx
    simp only [mem_insert, mem_singleton] at hx
    rcases hx with rfl | rfl
    · exact compatibleZ
    · exact compatibleW

/-- A free set of size at least k gives a clique transversal of size at most n-k. -/
theorem cliqueTransversalNumber_le_of_free {n k : ℕ} (G : SimpleGraph (Fin n))
    {S : Finset (Fin n)} (free : AmbientFree G S) (size : k ≤ S.card) :
    G.cliqueTransversalNumber ≤ n - k := by
  classical
  have hit : G.IsCliqueTransversal Sᶜ := by
    intro K hK
    by_contra h
    apply free K hK
    intro x hx
    by_contra absent
    exact h ⟨x, hx, mem_compl.mpr absent⟩
  have m : Sᶜ.card ∈ {j : ℕ | ∃ T : Finset (Fin n), G.IsCliqueTransversal T ∧ T.card = j} :=
    ⟨Sᶜ, hit, rfl⟩
  have bound : G.cliqueTransversalNumber ≤ Sᶜ.card := Nat.sInf_le m
  rw [card_compl, Fintype.card_fin] at bound
  exact bound.trans (Nat.sub_le_sub_left size n)

/-- Transfer a local free-set guarantee on the residual to the ambient
clique-transversal bound. -/
theorem cliqueTransversalNumber_le_of_anchored_residual {n k r : ℕ}
    (G : SimpleGraph (Fin n)) {A R T : Finset (Fin n)}
    (disjoint : Disjoint A (R ∪ T))
    (separated : ∀ a ∈ A, ∀ x ∈ R, ¬ G.Adj a x)
    (compatible : AmbientFree G (A ∪ T))
    (residual : ∃ B ⊆ R ∪ T, AmbientFree G B ∧ r ≤ B.card)
    (size : k ≤ A.card + r) :
    G.cliqueTransversalNumber ≤ n - k := by
  obtain ⟨B, located, free, hcard⟩ := residual
  apply cliqueTransversalNumber_le_of_free G
    (ambientFree_union_of_anticomplete G separated compatible located free)
  rw [card_union_of_disjoint (disjoint.mono_right located)]
  exact size.trans (Nat.add_le_add_left hcard _)

end Erdos151AnchoredTransfer

#print axioms Erdos151AnchoredTransfer.ambientFree_union_of_anticomplete
#print axioms Erdos151AnchoredTransfer.ambientFree_union_of_independent_extras
#print axioms Erdos151AnchoredTransfer.ambientFree_union_of_pair
#print axioms Erdos151AnchoredTransfer.cliqueTransversalNumber_le_of_free
#print axioms Erdos151AnchoredTransfer.cliqueTransversalNumber_le_of_anchored_residual
