import Separator

/-! Avoiding prescribed neighbors in a sharp Ramsey comparison. -/

namespace Erdos151RootedAvoidance
open Finset SimpleGraph
open Erdos151Separator (TriangleFree)
open scoped Classical
variable {V : Type} (J : SimpleGraph V) (A : Set V)

def apexAdj : Option V → Option V → Prop
  | none, none => False
  | none, some v | some v, none => v ∈ A
  | some v, some w => J.Adj v w

def apex : SimpleGraph (Option V) where
  Adj := apexAdj J A
  symm := ⟨by rintro (_|v) (_|w) h <;> first | exact h | exact h.symm⟩
  loopless := ⟨by rintro (_|v) <;> simp [apexAdj]⟩

theorem apex_triangleFree (tf : TriangleFree J) (ind : J.IsIndepSet A) :
    TriangleFree (apex J A) := by
  rintro (_|x) (_|y) (_|z) e f g
  all_goals simp only [apex,apexAdj] at e f g
  all_goals first | contradiction | exact tf _ _ _ e f g |
    exact ind e f g.ne g | exact ind e g f.ne f | exact ind f g e.ne e

theorem avoiding [Fintype V] {k : ℕ} (tf : TriangleFree J) (ind : J.IsIndepSet A)
    (cap : J.indepNum ≤ k) (threshold : k + 1 ≤ Erdos151.H (Fintype.card V + 1)) :
    ∃ S : Finset V, J.IsIndepSet S ∧ S.card = k ∧ ∀ v ∈ S, v ∉ A := by
  classical
  let n := Fintype.card V + 1
  have sz : n = Fintype.card (Option V) := by simp [n]
  let e : Fin n ↪ Option V := (Fin.castLEEmb sz.le).trans (Fintype.equivFin _).symm.toEmbedding
  have ht : TriangleFree ((apex J A).comap e) := fun x y z =>
    apex_triangleFree J A tf ind (e x) (e y) (e z)
  obtain ⟨Q, hQ⟩ := Erdos151Separator.attained _ ((Erdos151Separator.triangleFree_iff _).mp ht)
  let U := Q.map e
  have hU : (apex J A).IsIndepSet U := by
    intro x hx y hy ne adj
    obtain ⟨a,ha,rfl⟩ := mem_map.mp hx
    obtain ⟨b,hb,rfl⟩ := mem_map.mp hy
    exact hQ.1 ha hb (fun eq => ne (congrArg e eq)) adj
  have large : k+1 ≤ U.card := by simpa [U,hQ.card_eq,n] using threshold
  have interior : J.IsIndepSet U.eraseNone := by
    intro x hx y hy nxy e
    exact hU (mem_eraseNone.mp hx) (mem_eraseNone.mp hy) (fun q => nxy (Option.some.inj q)) e
  have small := interior.card_le_indepNum.trans cap
  have apexmem : none ∈ U := by
    by_contra h
    rw [card_eraseNone_of_not_mem h] at small
    omega
  refine ⟨U.eraseNone,interior,?_,?_⟩
  · rw [card_eraseNone_of_mem apexmem] at small ⊢
    omega
  · intro v hv av
    exact hU apexmem (mem_eraseNone.mp hv) (by simp) av

end Erdos151RootedAvoidance

#print axioms Erdos151RootedAvoidance.avoiding
