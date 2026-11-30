import Separator

/-! Pasting across independent marks. Two steps on either side must not
close three steps on the other. -/
namespace Erdos151PortSubstitution
open SimpleGraph Finset
open scoped Classical
open Erdos151Separator (TriangleFree)

variable {X Y M : Type} (Q : SimpleGraph (X ⊕ M)) (P : SimpleGraph (Y ⊕ M))

def cross (x : X) (y : Y) : Prop :=
  ∃ i : M, Q.Adj (.inl x) (.inr i) ∧ P.Adj (.inl y) (.inr i)

def pasteAdj : X ⊕ Y → X ⊕ Y → Prop
  | .inl x, .inl x' => Q.Adj (.inl x) (.inl x')
  | .inr y, .inr y' => P.Adj (.inl y) (.inl y')
  | .inl x, .inr y | .inr y, .inl x => cross Q P x y

def paste : SimpleGraph (X ⊕ Y) where
  Adj := pasteAdj Q P
  symm := ⟨by rintro (x|y) (z|w) h <;> first | exact h | exact h.symm⟩
  loopless := ⟨by rintro (x|y) <;> simp [pasteAdj]⟩

def two {V : Type} (R : SimpleGraph (V ⊕ M)) (i j : M) : Prop :=
  ∃ x : V, R.Adj (.inl x) (.inr i) ∧ R.Adj (.inl x) (.inr j)

def three {V : Type} (R : SimpleGraph (V ⊕ M)) (i j : M) : Prop :=
  ∃ x z : V, R.Adj (.inl x) (.inr i) ∧ R.Adj (.inl x) (.inl z) ∧
    R.Adj (.inl z) (.inr j)

/-- Opposite paths of lengths two and three are the only mixed triangles. -/
theorem triangleFree (qtf : TriangleFree Q) (ptf : TriangleFree P)
    (qp : ∀ i j, three Q i j → ¬ two P i j)
    (pq : ∀ i j, three P i j → ¬ two Q i j) : TriangleFree (paste Q P) := by
  have llr (x z : X) (y : Y) (xz : Q.Adj (.inl x) (.inl z))
      (xy : cross Q P x y) (zy : cross Q P z y) : False := by
    obtain ⟨i, xi, yi⟩ := xy
    obtain ⟨j, zj, yj⟩ := zy
    exact qp i j ⟨x, z, xi, xz, zj⟩ ⟨y, yi, yj⟩
  have rrl (y w : Y) (x : X) (yw : P.Adj (.inl y) (.inl w))
      (xy : cross Q P x y) (xw : cross Q P x w) : False := by
    obtain ⟨i, xi, yi⟩ := xy
    obtain ⟨j, xj, wj⟩ := xw
    exact pq i j ⟨y, w, yi, yw, wj⟩ ⟨x, xi, xj⟩
  rintro (x|y) (z|w) (a|b) h₁ h₂ h₃
  all_goals simp only [paste, pasteAdj] at h₁ h₂ h₃
  all_goals first | exact qtf _ _ _ h₁ h₂ h₃ | exact ptf _ _ _ h₁ h₂ h₃ |
    solve_by_elim [llr,rrl]

private theorem independent_sum {V : Type} {R : SimpleGraph (V ⊕ M)}
    (a : Finset V) (b : Finset M)
    (aa : ∀ x ∈ a, ∀ z ∈ a, ¬ R.Adj (.inl x) (.inl z))
    (bb : ∀ i j : M, ¬ R.Adj (.inr i) (.inr j))
    (ab : ∀ x ∈ a, ∀ i ∈ b, ¬ R.Adj (.inl x) (.inr i)) :
    R.IsIndepSet (a.disjSum b) := by
  rintro (x|i) hx (z|j) hz _ adj
  · exact aa x (by simpa using hx) z (by simpa using hz) adj
  · exact ab x (by simpa using hx) j (by simpa using hz) adj
  · exact ab z (by simpa using hz) i (by simpa using hx) adj.symm
  · exact bb i j adj

/-- Each selected new vertex rules out some of the auxiliary marks. The
complementary parts of the mark set can be restored on opposite sides. -/
theorem card_bound [Finite X] [Finite Y] [Fintype M]
    (qi : ∀ i j : M, ¬ Q.Adj (.inr i) (.inr j))
    (pi : ∀ i j : M, ¬ P.Adj (.inr i) (.inr j))
    {s : Finset (X ⊕ Y)} (hs : (paste Q P).IsIndepSet s) :
    s.card + Fintype.card M ≤ Q.indepNum + P.indepNum := by
  classical
  let seen : Finset M := univ.filter (fun i => ∃ y ∈ s.toRight, P.Adj (.inl y) (.inr i))
  have seen_iff (i : M) : i ∈ seen ↔ ∃ y ∈ s.toRight, P.Adj (.inl y) (.inr i) := by
    simp [seen]
  have ok (a b : X ⊕ Y) (ha : a ∈ s) (hb : b ∈ s) (h : pasteAdj Q P a b) : False :=
    hs ha hb ((paste Q P).ne_of_adj h) h
  have qgood : Q.IsIndepSet (s.toLeft.disjSum seen) := by
    refine independent_sum _ _ (fun x hx z hz e => ok (.inl x) (.inl z)
      (mem_toLeft.mp hx) (mem_toLeft.mp hz) e) qi ?_
    intro x hx i hi xi
    obtain ⟨y,hy,yi⟩ := (seen_iff i).mp hi
    exact ok (.inl x) (.inr y) (mem_toLeft.mp hx) (mem_toRight.mp hy) ⟨i,xi,yi⟩
  have pgood : P.IsIndepSet (s.toRight.disjSum (univ \ seen)) := by
    refine independent_sum _ _ (fun y hy w hw e => ok (.inr y) (.inr w)
      (mem_toRight.mp hy) (mem_toRight.mp hw) e) pi ?_
    intro y hy i hi yi
    exact (mem_sdiff.mp hi).2 ((seen_iff i).mpr ⟨y,hy,yi⟩)
  have qbound := qgood.card_le_indepNum
  have pbound := pgood.card_le_indepNum
  simp only [card_disjSum] at qbound pbound
  have whole := card_sdiff_add_card_eq_card (s := seen) (t := univ) (subset_univ _)
  have split := card_toLeft_add_card_toRight (u := s)
  simp only [card_univ] at whole
  omega

/-- A Ramsey comparison at any order fitting in the two exterior sets. -/
theorem H_bound [Fintype X] [Fintype Y] [Fintype M] {n : ℕ}
    (hn : n ≤ Fintype.card (X ⊕ Y))
    (qtf : TriangleFree Q) (ptf : TriangleFree P)
    (qp : ∀ i j, three Q i j → ¬ two P i j)
    (pq : ∀ i j, three P i j → ¬ two Q i j)
    (qi : ∀ i j : M, ¬ Q.Adj (.inr i) (.inr j))
    (pi : ∀ i j : M, ¬ P.Adj (.inr i) (.inr j)) :
    Erdos151.H n + Fintype.card M ≤ Q.indepNum + P.indepNum := by
  classical
  let e : Fin n ↪ X ⊕ Y := (Fin.castLEEmb hn).trans (Fintype.equivFin _).symm.toEmbedding
  let R := paste Q P
  have tf : TriangleFree (R.comap e) := fun x y z =>
    triangleFree Q P qtf ptf qp pq (e x) (e y) (e z)
  obtain ⟨s,hs⟩ := Erdos151Separator.attained _ ((Erdos151Separator.triangleFree_iff _).mp tf)
  have ok : R.IsIndepSet (s.map e) := by
    intro x hx y hy ne adj
    obtain ⟨a,ha,rfl⟩ := mem_map.mp hx
    obtain ⟨b,hb,rfl⟩ := mem_map.mp hy
    exact hs.1 ha hb (fun eq => ne (congrArg e eq)) adj
  simpa [hs.card_eq] using card_bound Q P qi pi ok

/-- The ambient graph can use a comparison on a smaller set of vertices.
The auxiliary graph restores the discarded order at no independence cost
when its marks form a maximum independent set. -/
theorem clique_transversal [Fintype X] [Fintype Y] [Fintype M] {n : ℕ}
    (G : SimpleGraph (Fin n)) (hn : n ≤ Fintype.card (X ⊕ Y))
    (qtf : TriangleFree Q) (ptf : TriangleFree P)
    (qp : ∀ i j, three Q i j → ¬ two P i j)
    (pq : ∀ i j, three P i j → ¬ two Q i j)
    (qi : ∀ i j : M, ¬ Q.Adj (.inr i) (.inr j))
    (pi : ∀ i j : M, ¬ P.Adj (.inr i) (.inr j))
    (budget : P.indepNum ≤ Fintype.card M)
    (transfer : ∀ s : Finset (X ⊕ M), Q.IsIndepSet s →
      ∃ t : Finset (Fin n), Erdos151Separator.Free G t ∧ s.card ≤ t.card) :
    G.cliqueTransversalNumber ≤ n - Erdos151.H n := by
  classical
  obtain ⟨s,hs⟩ := Q.exists_isNIndepSet_indepNum
  obtain ⟨t,ht,sz⟩ := transfer s hs.1
  apply Erdos151Separator.bound_of_free G t ht
  have bound := H_bound Q P hn qtf ptf qp pq qi pi
  have size := hs.card_eq
  omega

/-- Doubling the exterior of a maximum independent set gives a triangle-free
comparison if no closed walk of length five uses two of the selected marks. -/
theorem self_paste [Fintype X] [Fintype M] {n : ℕ}
    (hn : n ≤ Fintype.card (X ⊕ X))
    (qtf : TriangleFree Q)
    (noFive : ∀ (i j : M) (x y z : X), Q.Adj (.inr i) (.inl x) →
      Q.Adj (.inl x) (.inl y) → Q.Adj (.inl y) (.inr j) →
      Q.Adj (.inr j) (.inl z) → Q.Adj (.inl z) (.inr i) → False)
    (qi : ∀ i j : M, ¬ Q.Adj (.inr i) (.inr j))
    (maximum : Q.indepNum = Fintype.card M) : Erdos151.H n ≤ Q.indepNum := by
  have guard (i j : M) (a : three Q i j) (b : two Q i j) : False := by
    obtain ⟨x,y,ix,xy,yj⟩ := a
    obtain ⟨z,zi,zj⟩ := b
    exact noFive i j x y z ix.symm xy yj zj.symm zi
  have bound := H_bound Q Q hn qtf qtf guard guard qi qi
  omega

end Erdos151PortSubstitution

#print axioms Erdos151PortSubstitution.H_bound
#print axioms Erdos151PortSubstitution.clique_transversal
#print axioms Erdos151PortSubstitution.self_paste
