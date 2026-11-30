import Separator

/-! Orient graph edges. On each triangle, the signed sum of a cocycle is
zero. If the shortcut of each transitively oriented triangle has value zero,
the three values in their own edge directions also sum to zero. -/
namespace Erdos151Orientation
open SimpleGraph

theorem of_cocycle {n : ℕ} (G : SimpleGraph (Fin n))
    (arrow : Fin n → Fin n → Bool)
    (opp : ∀ x y, G.Adj x y → arrow y x = !(arrow x y))
    (z : Fin n → Fin n → ℤ) (skew : ∀ x y, z y x = -(z x y))
    (closed : ∀ x y t, G.Adj x y → G.Adj x t → G.Adj y t →
      z x y + z y t = z x t)
    (shortcut : ∀ x y t, G.Adj x y → G.Adj x t → G.Adj y t →
      arrow x y = true → arrow y t = true → arrow x t = true → z x t = 0)
    (localColor : Fin n → Fin n → Bool) (symm : ∀ x y, localColor x y = localColor y x)
    (zeroTriangles : ∀ x y t, G.Adj x y → G.Adj x t → G.Adj y t →
      z x y = 0 → z x t = 0 → z y t = 0 → ∀ e,
      ¬ (localColor x y = e ∧ localColor x t = e ∧ localColor y t = e)) :
    G.cliqueTransversalNumber ≤ n - Erdos151.H n := by
  classical
  let w (x y : Fin n) := if arrow x y then z x y else -z x y
  have wsum (x y t : Fin n) (xy : G.Adj x y) (xt : G.Adj x t) (yt : G.Adj y t) :
      w x y + w x t + w y t = 0 := by
    have h := closed x y t xy xt yt
    have o₁ := opp x y xy
    have o₂ := opp x t xt
    have o₃ := opp y t yt
    have s₁ := shortcut x y t xy xt yt
    have s₂ := shortcut x t y xt xy yt.symm
    have s₃ := shortcut y x t xy.symm yt xt
    have s₄ := shortcut y t x yt xy.symm xt.symm
    have s₅ := shortcut t x y xt.symm yt.symm xy
    have s₆ := shortcut t y x yt.symm xt.symm xy.symm
    have z₁ := skew x y
    have z₂ := skew x t
    have z₃ := skew y t
    cases a : arrow x y <;> cases b : arrow x t <;> cases c : arrow y t <;>
      simp [a, b, c] at o₁ o₂ o₃ <;>
      simp [a, b, c, o₁, o₂, o₃] at s₁ s₂ s₃ s₄ s₅ s₆ <;>
      simp [w, a, b, c] <;> omega
  let col (x y : Fin n) := if G.Adj x y then
    (if w x y = 0 then localColor x y else decide (0 < w x y)) else false
  apply Erdos151Separator.transversal_of_edge_coloring G col
  · intro x y
    by_cases h : G.Adj x y
    · have rev := opp x y h
      have eqw : w y x = w x y := by cases o : arrow x y <;> simp [w, rev, o, skew x y]
      simp only [col, h, h.symm, if_true, eqw, symm x y]
    · have h' : ¬G.Adj y x := fun a => h a.symm
      simp [col, h, h']
  · intro x y t xy xt yt e mono
    have total := wsum x y t xy xt yt
    have zeros (i j) (h : w i j = 0) : z i j = 0 := by
      cases a : arrow i j <;> simpa [w, a] using h
    by_cases a : w x y = 0 <;> by_cases b : w x t = 0 <;> by_cases c : w y t = 0
    all_goals first
    | exact zeroTriangles x y t xy xt yt (zeros _ _ a) (zeros _ _ b) (zeros _ _ c) e
        (by simpa [col, xy, xt, yt, a, b, c] using mono)
    | cases e <;> simp [col, xy, xt, yt, a, b, c] at mono <;> omega

/-- Label the vertices with integer potentials. A transitive triangle's
shortcut endpoints have the same label. Colors need only be supplied inside
the individual label classes. -/
theorem of_shortcut_labels {n : ℕ} (G : SimpleGraph (Fin n))
    (arrow : Fin n → Fin n → Bool)
    (opp : ∀ x y, G.Adj x y → arrow y x = !(arrow x y))
    (label : Fin n → ℤ)
    (shortcut : ∀ x y t, G.Adj x y → G.Adj x t → G.Adj y t →
      arrow x y = true → arrow y t = true → arrow x t = true → label x = label t)
    (localColor : Fin n → Fin n → Bool) (symm : ∀ x y, localColor x y = localColor y x)
    (inside : ∀ x y t, G.Adj x y → G.Adj x t → G.Adj y t →
      label x = label y → label y = label t → ∀ e,
      ¬ (localColor x y = e ∧ localColor x t = e ∧ localColor y t = e)) :
    G.cliqueTransversalNumber ≤ n - Erdos151.H n := by
  refine of_cocycle G arrow opp (fun x y => label y - label x) (by intros; omega)
    (by intros; omega) ?_ localColor symm ?_
  · intro x y t xy xt yt a b c
    rw [shortcut x y t xy xt yt a b c]
    exact sub_self _
  · intro x y t xy xt yt a _ b
    exact inside x y t xy xt yt (by omega) (by omega)

#print axioms of_shortcut_labels
end Erdos151Orientation
