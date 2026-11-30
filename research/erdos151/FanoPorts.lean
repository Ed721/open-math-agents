import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fin.Basic
import Mathlib.Tactic

/-! The two finite boundary tests for pasting subcubic triangle configurations. -/

namespace Erdos151FanoPorts

def line : Fin 7 → Fin 7 × Fin 7 × Fin 7
  | 0 => (0,1,2) | 1 => (0,3,4) | 2 => (0,5,6)
  | 3 => (1,3,5) | 4 => (1,4,6) | 5 => (2,3,6) | _ => (2,4,5)

def colorPattern (c : Fin 7 → Bool) (i : Fin 7) (a b d : Bool) : Prop :=
  c (line i).1 = a ∧ c (line i).2.1 = b ∧ c (line i).2.2 = d

instance (c : Fin 7 → Bool) (i : Fin 7) (a b d : Bool) :
    Decidable (colorPattern c i a b d) := by unfold colorPattern; infer_instance

set_option maxRecDepth 8000 in
set_option maxHeartbeats 2000000 in
theorem monochrome : ∀ c : Fin 7 → Bool, ∃ i : Fin 7, ∃ b : Bool,
    colorPattern c i b b b := by decide

set_option maxRecDepth 8000 in
set_option maxHeartbeats 2000000 in
theorem mixed : ∀ c : Fin 7 → Bool, (¬ ∃ b : Bool, colorPattern c 0 b b b) →
    ∃ i : Fin 7, i ≠ 0 ∧ ∃ b : Bool, colorPattern c i (!b) b b := by decide

def closed (R : Bool → Bool → Bool → Prop) : Prop :=
  ∀ a b d, R a b d → R (!a) (!b) (!d)

theorem uniformExtension {R : Bool → Bool → Bool → Prop} (hc : closed R)
    (c : Fin 7 → Bool) (h : ∀ i, R (c (line i).1) (c (line i).2.1) (c (line i).2.2)) :
    ∀ b : Bool, R b b b := by
  obtain ⟨i,b,e₁,e₂,e₃⟩ := monochrome c
  have z := h i
  rw [e₁,e₂,e₃] at z
  have z' := hc _ _ _ z
  cases b <;> rintro (_|_) <;> first | exact z | exact z'

theorem mixedExtension {R : Bool → Bool → Bool → Prop} (hc : closed R)
    (c : Fin 7 → Bool) (h₀ : ¬ ∃ b : Bool, colorPattern c 0 b b b)
    (h : ∀ i, i ≠ 0 → R (c (line i).1) (c (line i).2.1) (c (line i).2.2)) :
    ∀ b : Bool, R (!b) b b := by
  obtain ⟨i,hi,b,e₁,e₂,e₃⟩ := mixed c h₀
  have z := h i hi
  rw [e₁,e₂,e₃] at z
  have z' := hc _ _ _ z
  cases b <;> rintro (_|_) <;> first | exact z | exact z'

#print axioms uniformExtension
#print axioms mixedExtension
end Erdos151FanoPorts
