import Mathlib

/-! Seven weight-two edge vectors cannot realize a binary Fano plane. -/

namespace Erdos151FanoIncidence
open Finset

def forms (a b c : Bool) : Fin 7 → Bool
  | 0 => a | 1 => b | 2 => c | 3 => xor a b | 4 => xor a c
  | 5 => xor b c | _ => xor (xor a b) c

theorem rowDivisible : ∀ a b c : Bool,
    4 ∣ (∑ i : Fin 7, if forms a b c i = true then 1 else 0 : ℕ) := by decide

/-- Each column is the endpoint set of a graph edge. The pointwise linear forms
are imposed by the four triangles of a Pasch and one further triangle. -/
theorem impossible {V : Type*} [Fintype V] [DecidableEq V] (s : Fin 7 → Finset V)
    (hsize : ∀ i, (s i).card = 2)
    (hrow : ∀ x : V, ∃ a b c : Bool, ∀ i, x ∈ s i ↔ forms a b c i = true) :
    False := by
  have one (x : V) : 4 ∣ ∑ i : Fin 7, (if x ∈ s i then 1 else 0 : ℕ) := by
    obtain ⟨a,b,c,h⟩ := hrow x
    simpa only [h] using rowDivisible a b c
  have total : 4 ∣ ∑ x : V, ∑ i : Fin 7, (if x ∈ s i then 1 else 0 : ℕ) :=
    Finset.dvd_sum (fun x _ => one x)
  rw [Finset.sum_comm] at total
  have col (i : Fin 7) : (∑ x : V, if x ∈ s i then 1 else 0 : ℕ) = 2 := by
    simpa using hsize i
  simp_rw [col] at total
  norm_num at total

/-- In a graph triangle, membership of a vertex in one edge is the exclusive
or of its memberships in the other two edges. -/
def triangleParity {V : Type*} [DecidableEq V] (a b d : Finset V) : Prop :=
  ∀ x, decide (x ∈ d) = xor (decide (x ∈ a)) (decide (x ∈ b))

theorem localObstruction {V : Type*} [Fintype V] [DecidableEq V] (s : Fin 7 → Finset V)
    (hsize : ∀ i, (s i).card = 2)
    (h₃ : triangleParity (s 0) (s 1) (s 3))
    (h₄ : triangleParity (s 0) (s 2) (s 4))
    (h₅ : triangleParity (s 1) (s 2) (s 5))
    (h₆ : triangleParity (s 3) (s 2) (s 6)) : False := by
  apply impossible s hsize
  intro x
  refine ⟨decide (x ∈ s 0), decide (x ∈ s 1), decide (x ∈ s 2), ?_⟩
  intro i
  fin_cases i <;> simp [forms, ← h₃ x, ← h₄ x, ← h₅ x, ← h₆ x]

theorem graphTriangleParity {V : Type*} [DecidableEq V] {u v w : V}
    (huv : u ≠ v) (huw : u ≠ w) (hvw : v ≠ w) :
    triangleParity ({u,v} : Finset V) {v,w} {u,w} := by
  intro x
  by_cases a : x = u <;> by_cases b : x = v <;> by_cases d : x = w <;>
    simp_all [Ne.symm]

#print axioms localObstruction
#print axioms graphTriangleParity
end Erdos151FanoIncidence
