import Separator

/-! A sufficient condition for the exact Erdős 151 comparison, with no bound
on the order or degrees. Restore vertices in reverse order. Each component of
each forward link may contain one exceptional edge relative to a bipartition. -/
namespace Erdos151Links
open SimpleGraph

private abbrev Color (n : ℕ) := Fin n → Fin n → Bool

private def GoodFrom {n : ℕ} (G : SimpleGraph (Fin n)) (b : ℕ) (c : Color n) :=
  ∀ x y z : Fin n, b ≤ x.val → x < y → y < z →
    G.Adj x y → G.Adj x z → G.Adj y z →
    ∀ e, ¬ (c x y = e ∧ c x z = e ∧ c y z = e)

/-- An ordering whose forward-link constraints always extend yields the
comparison. The old coloring is completely arbitrary outside those links. -/
theorem of_forward_extension {n : ℕ} (G : SimpleGraph (Fin n))
    (ext : ∀ (v : Fin n) (c : Color n), (∀ a b, c a b = c b a) →
      ∃ s : Fin n → Bool, ∀ a b, v < a → a < b →
        G.Adj v a → G.Adj v b → G.Adj a b →
        ¬ (s a = c a b ∧ s b = c a b)) :
    G.cliqueTransversalNumber ≤ n - Erdos151.H n := by
  classical
  have build (t : ℕ) : ∃ c : Color n, (∀ a b, c a b = c b a) ∧ GoodFrom G (n-t) c := by
    induction t with
    | zero =>
      refine ⟨fun _ _ => false, fun _ _ => rfl, ?_⟩
      intro x y z h
      have := x.isLt
      omega
    | succ t ih =>
      obtain ⟨c, symm, good⟩ := ih
      by_cases ht : t < n
      · let v : Fin n := ⟨n - (t+1), by omega⟩
        obtain ⟨s, hs⟩ := ext v c symm
        let d (a b : Fin n) := if a = v then s b else if b = v then s a else c a b
        refine ⟨d, ?_, ?_⟩
        · intro a b
          by_cases av : a = v <;> by_cases bv : b = v <;> simp [d, av, bv, symm a b]
        · intro x y z lo xy yz gxy gxz gyz e
          have vx : v ≤ x := lo
          have vy := lt_of_le_of_lt vx xy
          have vz := lt_trans vy yz
          by_cases xv : x = v
          · subst x
            have forbid := hs y z xy yz gxy gxz gyz
            simpa [d, vy.ne', vz.ne'] using
              (show ¬ (s y = e ∧ s z = e ∧ c y z = e) by
                rintro ⟨ey, ez, ce⟩
                exact forbid ⟨ey.trans ce.symm, ez.trans ce.symm⟩)
          · have strict := lt_of_le_of_ne vx (Ne.symm xv)
            have val : n - (t+1) < x.val := strict
            have next : n-t ≤ x.val := by omega
            simpa [d, xv, vy.ne', vz.ne'] using good x y z next xy yz gxy gxz gyz e
      · exact ⟨c, symm, by simpa [Nat.sub_eq_zero_of_le (by omega : n ≤ t),
                  Nat.sub_eq_zero_of_le (by omega : n ≤ t+1)] using good⟩
  obtain ⟨c, symm, good⟩ := build n
  apply Erdos151Separator.transversal_of_edge_coloring G c symm
  intro x y z xy xz yz e mono
  have ordered (a b d : Fin n) (ab : a < b) (bd : b < d)
      (gab : G.Adj a b) (gad : G.Adj a d) (gbd : G.Adj b d) :=
    good a b d (by omega) ab bd gab gad gbd e
  have dist₁ := xy.ne
  have dist₂ := xz.ne
  have dist₃ := yz.ne
  rcases lt_or_gt_of_ne dist₁ with hxy | hyx
  · rcases lt_or_gt_of_ne dist₃ with hyz | hzy
    · exact ordered x y z hxy hyz xy xz yz mono
    · rcases lt_or_gt_of_ne dist₂ with hxz | hzx
      · apply ordered x z y hxz hzy xz xy yz.symm
        grind
      · apply ordered z x y hzx hxy xz.symm yz.symm xy
        grind
  · rcases lt_or_gt_of_ne dist₂ with hxz | hzx
    · apply ordered y x z hyx hxz xy.symm yz xz
      grind
    · rcases lt_or_gt_of_ne dist₃ with hyz | hzy
      · apply ordered y z x hyz hzx yz xy.symm xz.symm
        grind
      · apply ordered z y x hzy hyx yz.symm xz.symm xy.symm
        grind

/-- For each forward link assign component labels, a bipartition and at most
one exceptional edge per label. Edges between the two parts need no guard. -/
theorem one_edge_per_link_component {n : ℕ} (G : SimpleGraph (Fin n))
    (part : Fin n → Fin n → Bool) (group : Fin n → Fin n → Fin n)
    (first last : Fin n → Fin n → Fin n)
    (loc : ∀ v a b, v < a → a < b → G.Adj v a → G.Adj v b → G.Adj a b →
      group v a = group v b ∧ (part v a ≠ part v b ∨
        (a = first v (group v a) ∧ b = last v (group v a)) ∨
        (b = first v (group v a) ∧ a = last v (group v a)))) :
    G.cliqueTransversalNumber ≤ n - Erdos151.H n := by
  apply of_forward_extension G
  intro v c symm
  let s (u : Fin n) := let g := group v u
                        let color := c (first v g) (last v g)
                        if part v u = part v (first v g) then !color else color
  refine ⟨s, ?_⟩
  intro a b va ab gva gvb gab
  obtain ⟨same, sides | guard | guard⟩ := loc v a b va ab gva gvb gab
  · simp only [s, ← same]
    cases pa : part v a <;> cases pb : part v b <;>
      cases pr : part v (first v (group v a)) <;>
      cases cc : c (first v (group v a)) (last v (group v a)) <;>
      cases col : c a b <;> simp_all
  · obtain ⟨u,w⟩ := guard
    simp only [s, ← same, ← u, ← w]
    cases col : c a b <;> simp
  · obtain ⟨u,w⟩ := guard
    simp only [s, ← same, ← u, ← w, symm b a]
    cases col : c a b <;> simp

end Erdos151Links
