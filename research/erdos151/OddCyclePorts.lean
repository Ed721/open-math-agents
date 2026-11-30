import PortSubstitution

/-! One-vertex growth for Ramsey comparisons from a path of compatible marks. -/

namespace Erdos151OddCyclePorts
open Finset SimpleGraph
open scoped Classical
open Erdos151Separator (TriangleFree)
open Erdos151PortSubstitution (two three)

abbrev V (m : ℕ) := Fin (m + 1) ⊕ Fin m

def adj (m : ℕ) : V m → V m → Prop
  | .inl x, .inl y => (x.val = 0 ∧ y.val = m) ∨ (x.val = m ∧ y.val = 0)
  | .inl x, .inr i | .inr i, .inl x => x.val = i.val ∨ x.val = i.val + 1
  | .inr _, .inr _ => False

def cycle (m : ℕ) (hm : 2 ≤ m) : SimpleGraph (V m) where
  Adj := adj m
  symm := ⟨by rintro (x|i) (y|j) h <;> dsimp [adj] at * <;> tauto⟩
  loopless := ⟨by rintro (x|i) h <;> dsimp [adj] at h <;> omega⟩

theorem tf (m : ℕ) (hm : 2 ≤ m) : TriangleFree (cycle m hm) := by
  rintro (x|i) (y|j) (z|k) h₁ h₂ h₃ <;> dsimp [cycle, adj] at * <;> omega

def next {m : ℕ} : V m → V m
  | .inl x => if h : x.val < m then .inr ⟨x.val,h⟩ else .inl 0
  | .inr i => .inl i.succ

theorem next_inj {m : ℕ} : Function.Injective (@next m) := by
  rintro (x|i) (y|j) eq <;> dsimp [next] at eq
  · split at eq <;> split at eq <;> simp_all [Fin.ext_iff] <;> omega
  · split at eq <;> simp_all [Fin.ext_iff]
  · split at eq <;> simp_all [Fin.ext_iff]
  · simpa using eq

theorem next_adj {m : ℕ} (hm : 2 ≤ m) (v : V m) : (cycle m hm).Adj v (next v) := by
  rcases v with x|i
  · dsimp [next]
    split <;> dsimp [cycle,adj] <;> omega
  · exact Or.inr rfl

theorem budget {m : ℕ} (hm : 2 ≤ m) : (cycle m hm).indepNum ≤ m := by
  classical
  obtain ⟨s,hs⟩ := (cycle m hm).exists_isNIndepSet_indepNum
  let f : V m ↪ V m := ⟨next,next_inj⟩
  have sub : s.map f ⊆ sᶜ := by
    intro y hy
    obtain ⟨x,hx,rfl⟩ := mem_map.mp hy
    exact mem_compl.mpr (fun e => hs.1 hx e (next_adj hm x).ne (next_adj hm x))
  have cap := card_le_card sub
  simp only [card_map, card_compl, V, Fintype.card_sum, Fintype.card_fin] at cap
  have sz := hs.card_eq
  have upper := s.card_le_univ
  simp only [V, Fintype.card_sum, Fintype.card_fin] at upper
  omega

/-- A path of independent marks adds one vertex at the same independence budget.
Consecutive marks must have no exterior three-step walk; its endpoints must
have no exterior two-step walk. -/
theorem gain_one {X : Type} [Fintype X] {m : ℕ} (hm : 2 ≤ m)
    (Q : SimpleGraph (X ⊕ Fin m)) (qtf : TriangleFree Q)
    (qi : ∀ i j : Fin m, ¬ Q.Adj (.inr i) (.inr j))
    (path : ∀ i j : Fin m, i.val + 1 = j.val ∨ j.val + 1 = i.val → ¬ three Q i j)
    (ends : ∀ i j : Fin m, i.val = 0 ∧ j.val + 1 = m ∨ j.val = 0 ∧ i.val + 1 = m →
      ¬ two Q i j) :
    Erdos151.H (Fintype.card X + m + 1) ≤ Q.indepNum := by
  have guard₁ (i j : Fin m) (a : three Q i j) (b : two (cycle m hm) i j) : False := by
    obtain ⟨x,xi,xj⟩ := b
    dsimp [cycle,adj] at xi xj
    by_cases eq : i = j
    · subst j
      obtain ⟨y,z,yi,yz,zi⟩ := a
      exact qtf _ _ _ yi yz zi.symm
    · exact path i j (by have ne : i.val ≠ j.val := fun h => eq (Fin.ext h); omega) a
  have guard₂ (i j : Fin m) (a : three (cycle m hm) i j) (b : two Q i j) : False := by
    obtain ⟨x,y,xi,xy,yj⟩ := a
    dsimp [cycle,adj] at xi xy yj
    exact ends i j (by omega) b
  have size : Fintype.card X + m + 1 ≤ Fintype.card (X ⊕ Fin (m+1)) := by simp
  have bound := Erdos151PortSubstitution.H_bound Q (cycle m hm) size qtf (tf m hm)
    guard₁ guard₂ qi (fun _ _ => id)
  have aux := budget hm
  simp only [Fintype.card_fin] at bound
  omega

end Erdos151OddCyclePorts
#print axioms Erdos151OddCyclePorts.gain_one
