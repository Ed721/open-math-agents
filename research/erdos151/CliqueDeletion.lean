import Separator

/-! A triangle can be added to a graph partitioned into two triangle-free parts
without losing the exact Erdős 151 bound. -/

namespace Erdos151CliqueDeletion
open Finset SimpleGraph

private theorem no_four {V : Type} (G : SimpleGraph V) (hG : G.CliqueFree 4)
    {a b c d : V} (ab : G.Adj a b) (ac : G.Adj a c) (bc : G.Adj b c)
    (da : G.Adj d a) (db : G.Adj d b) (dc : G.Adj d c) : False := by
  classical
  apply hG _ ((is3Clique_triple_iff.mpr ⟨ab, ac, bc⟩).insert (a := d) ?_)
  intro w hw
  simp only [mem_insert, mem_singleton] at hw
  rcases hw with rfl | rfl | rfl <;> assumption

/-- The triangle through a, b, c uses the cyclic priority a > b > c > a.
If an outside vertex has two neighbors on it, only the winner represents it. -/
private def representative {V : Type} (G : SimpleGraph V) (a b c r x : V) : Prop :=
  (r = a ∧ G.Adj a x ∧ ¬G.Adj c x) ∨
  (r = b ∧ G.Adj b x ∧ ¬G.Adj a x) ∨
  (r = c ∧ G.Adj c x ∧ ¬G.Adj b x)

def onTriangle {V : Type} (a b c x : V) : Prop :=
  x = a ∨ x = b ∨ x = c

private theorem representative_adj {V : Type} {G : SimpleGraph V} {a b c r x : V}
    (h : representative G a b c r x) : G.Adj r x := by
  rcases h with ⟨rfl, h, _⟩ | ⟨rfl, h, _⟩ | ⟨rfl, h, _⟩ <;> exact h

private theorem representative_unique {V : Type} {G : SimpleGraph V} {a b c r s x : V}
    (hr : representative G a b c r x) (hs : representative G a b c s x) : r = s := by
  rcases hr with ⟨rfl, hr, hnr⟩ | ⟨rfl, hr, hnr⟩ | ⟨rfl, hr, hnr⟩ <;>
    rcases hs with ⟨rfl, hs, hns⟩ | ⟨rfl, hs, hns⟩ | ⟨rfl, hs, hns⟩ <;> tauto

set_option maxHeartbeats 800000 in
/-- If deleting a triangle leaves a partition into two triangle-free parts, then
the original K₄-free graph satisfies the exact Erdős 151 bound. -/
theorem vertex_partition_after_triangle {n : ℕ} (G : SimpleGraph (Fin n)) (hG : G.CliqueFree 4)
    (a b c : Fin n) (ab : G.Adj a b) (ac : G.Adj a c) (bc : G.Adj b c)
    (p : Fin n → Prop)
    (mixed : ∀ x y z, ¬ onTriangle a b c x → ¬ onTriangle a b c y → ¬ onTriangle a b c z →
      G.Adj x y → G.Adj x z → G.Adj y z →
      ¬ ((p x ∧ p y ∧ p z) ∨ (¬p x ∧ ¬p y ∧ ¬p z))) :
    G.cliqueTransversalNumber ≤ n - Erdos151.H n := by
  classical
  let core := onTriangle a b c
  let rep := representative G a b c
  let shared (x y : Fin n) := ∃ r, rep r x ∧ rep r y
  let red (x y : Fin n) :=
    (core x ∧ core y ∧ ((x = a ∧ y = b) ∨ (x = b ∧ y = a))) ∨
    (core x ∧ ¬core y ∧ rep x y) ∨ (core y ∧ ¬core x ∧ rep y x) ∨
    (¬core x ∧ ¬core y ∧ ¬(p x ↔ p y) ∧ ¬shared x y)
  have symmetry (x y : Fin n) : red x y ↔ red y x := by
    have swap (u v : Fin n) : red u v → red v u := by
      rintro (⟨hu, hv, corner⟩ | ⟨hu, hv, spoke⟩ | ⟨hv, hu, spoke⟩ |
        ⟨hu, hv, cut, noShare⟩)
      · rcases corner with ⟨ua, vb⟩ | ⟨ub, va⟩
        · exact Or.inl ⟨hv, hu, Or.inr ⟨vb, ua⟩⟩
        · exact Or.inl ⟨hv, hu, Or.inl ⟨va, ub⟩⟩
      · exact Or.inr (Or.inr (Or.inl ⟨hu, hv, spoke⟩))
      · exact Or.inr (Or.inl ⟨hv, hu, spoke⟩)
      · exact Or.inr (Or.inr (Or.inr ⟨hv, hu, (fun h => cut h.symm),
          (fun ⟨r, hvr, hur⟩ => noShare ⟨r, hur, hvr⟩)⟩))
    exact ⟨swap x y, swap y x⟩
  have ha : core a := Or.inl rfl
  have hb : core b := Or.inr (Or.inl rfl)
  have hc : core c := Or.inr (Or.inr rfl)
  have coreColor : red a b ∧ ¬ red a c := by
    refine ⟨Or.inl ⟨ha, hb, Or.inl ⟨rfl, rfl⟩⟩, ?_⟩
    simp [red, ha, hc, ac.ne.symm, bc.ne.symm]
  have repA (x : Fin n) : rep a x ↔ G.Adj a x ∧ ¬G.Adj c x := by
    simp [rep, representative, ab.ne, ac.ne]
  have repB (x : Fin n) : rep b x ↔ G.Adj b x ∧ ¬G.Adj a x := by
    simp [rep, representative, ab.ne.symm, bc.ne]
  have repC (x : Fin n) : rep c x ↔ G.Adj c x ∧ ¬G.Adj b x := by
    simp [rep, representative, ac.ne.symm, bc.ne.symm]
  have twoCore (r s x : Fin n) (hr : core r) (hs : core s) (rs : r ≠ s)
      (rx : G.Adj r x) (sx : G.Adj s x) :
      rep r x ↔ ¬ rep s x := by
    have noCommon : ¬(G.Adj a x ∧ G.Adj b x ∧ G.Adj c x) := by
      rintro ⟨ax, bx, cx⟩
      exact no_four G hG ab ac bc ax.symm bx.symm cx.symm
    change onTriangle a b c r at hr
    change onTriangle a b c s at hs
    rcases hr with rfl | rfl | rfl <;> rcases hs with rfl | rfl | rfl <;> try contradiction
    all_goals
      simp only [repA, repB, repC]
      clear * - rx sx noCommon
      tauto
  have oneCore (r x y : Fin n) (hr : core r) (rx : G.Adj r x) (ry : G.Adj r y)
      (xy : G.Adj x y) : rep r x ∨ rep r y := by
    have forbid {s : Fin n} (rs : G.Adj r s) (sx : G.Adj s x) (sy : G.Adj s y) :
        False := no_four G hG rs rx sx ry.symm sy.symm xy.symm
    by_contra! miss
    change onTriangle a b c r at hr
    rcases hr with rfl | rfl | rfl
    · exact forbid ac
        (by by_contra hn; exact miss.1 ((repA x).mpr ⟨rx, hn⟩))
        (by by_contra hn; exact miss.2 ((repA y).mpr ⟨ry, hn⟩))
    · exact forbid ab.symm
        (by by_contra hn; exact miss.1 ((repB x).mpr ⟨rx, hn⟩))
        (by by_contra hn; exact miss.2 ((repB y).mpr ⟨ry, hn⟩))
    · exact forbid bc.symm
        (by by_contra hn; exact miss.1 ((repC x).mpr ⟨rx, hn⟩))
        (by by_contra hn; exact miss.2 ((repC y).mpr ⟨ry, hn⟩))
  have colorTwo (r s x : Fin n) (hr : core r) (hs : core s) (hx : ¬core x)
      (rs : G.Adj r s) (rx : G.Adj r x) (sx : G.Adj s x) :
      red r x ↔ ¬ red s x := by
    simpa [red, hr, hs, hx] using twoCore r s x hr hs rs.ne rx sx
  have colorOne (r x y : Fin n) (hr : core r) (hx : ¬core x) (hy : ¬core y)
      (rx : G.Adj r x) (ry : G.Adj r y) (xy : G.Adj x y) :
      ¬ (red r x ∧ red r y ∧ red x y) ∧ ¬ (¬red r x ∧ ¬red r y ∧ ¬red x y) := by
    have h : rep r x → rep r y → shared x y := fun h₁ h₂ => ⟨r, h₁, h₂⟩
    have h' := oneCore r x y hr rx ry xy
    simp only [red, hr, hx, hy, not_true_eq_false, not_false_eq_true, true_and,
      and_false, false_and, or_false, false_or]
    exact ⟨fun ⟨rx, ry, _, disjoint⟩ => disjoint (h rx ry),
      fun ⟨nx, ny, _⟩ => h'.elim nx ny⟩
  have colorOutside (x y z : Fin n) (hx : ¬core x) (hy : ¬core y) (hz : ¬core z)
      (xy : G.Adj x y) (xz : G.Adj x z) (yz : G.Adj y z) :
      ¬ (red x y ∧ red x z ∧ red y z) ∧ ¬ (¬red x y ∧ ¬red x z ∧ ¬red y z) := by
    have noShared (r s t : Fin n) (rs : G.Adj r s) (rt : G.Adj r t) (st : G.Adj s t)
        (S₁ : shared r s) (S₂ : shared r t) : False := by
      obtain ⟨u, ur, us⟩ := S₁
      obtain ⟨v, vr, vt⟩ := S₂
      have same := representative_unique ur vr
      subst v
      exact no_four G hG rs rt st (representative_adj ur) (representative_adj us)
        (representative_adj vt)
    have h₁ := fun h₃ h₄ => noShared x y z xy xz yz h₃ h₄
    have h₂ := fun h₃ h₄ => noShared y x z xy.symm yz xz h₃ h₄
    have h₃ := fun h₄ h₅ => noShared z x y xz.symm yz.symm xy h₄ h₅
    have swap (r s : Fin n) : shared r s → shared s r :=
      fun ⟨u, ur, us⟩ => ⟨u, us, ur⟩
    have h₂' : ¬ (shared x y ∧ shared y z) := fun h => h₂ (swap x y h.1) h.2
    have h₃' : ¬ (shared x z ∧ shared y z) := fun h => h₃ (swap x z h.1) (swap y z h.2)
    have hp := mixed x y z hx hy hz xy xz yz
    simp only [red, hx, hy, hz, not_false_eq_true, true_and, false_and, false_or]
    constructor
    · rintro ⟨⟨differentXY, _⟩, ⟨differentXZ, _⟩, ⟨differentYZ, _⟩⟩
      by_cases px : p x <;> by_cases py : p y <;> by_cases pz : p z <;>
        simp [px, py, pz] at differentXY differentXZ differentYZ
    · rintro ⟨blueXY, blueXZ, blueYZ⟩
      by_cases px : p x <;> by_cases py : p y <;> by_cases pz : p z <;>
        simp [px, py, pz] at blueXY blueXZ blueYZ hp
      all_goals
        first | exact h₁ blueXY blueXZ | exact h₂' ⟨blueXY, blueYZ⟩ |
          exact h₃' ⟨blueXZ, blueYZ⟩
  have allCore (x y z : Fin n) (hx : core x) (hy : core y) (hz : core z)
      (xy : G.Adj x y) (xz : G.Adj x z) (yz : G.Adj y z) :
      ¬ (red x y ∧ red x z ∧ red y z) ∧ ¬ (¬red x y ∧ ¬red x z ∧ ¬red y z) := by
    have nxy := xy.ne
    have nxz := xz.ne
    have nyz := yz.ne
    have redBA := (symmetry a b).mp coreColor.1
    have blueCA : ¬ red c a := fun h => coreColor.2 ((symmetry c a).mp h)
    change onTriangle a b c x at hx
    change onTriangle a b c y at hy
    change onTriangle a b c z at hz
    rcases hx with rfl | rfl | rfl <;> rcases hy with rfl | rfl | rfl <;>
      rcases hz with rfl | rfl | rfl <;> try contradiction
    · exact ⟨fun h => coreColor.2 h.2.1, fun h => h.1 coreColor.1⟩
    · exact ⟨fun h => coreColor.2 h.1, fun h => h.2.1 coreColor.1⟩
    · exact ⟨fun h => coreColor.2 h.2.2, fun h => h.1 redBA⟩
    · exact ⟨fun h => blueCA h.2.2, fun h => h.2.1 redBA⟩
    · exact ⟨fun h => blueCA h.1, fun h => h.2.2 coreColor.1⟩
    · exact ⟨fun h => blueCA h.2.1, fun h => h.2.2 redBA⟩
  apply Erdos151Separator.transversal_of_edge_coloring G (fun x y => decide (red x y))
  · intro x y
    simp [symmetry x y]
  · rintro x y z xy xz yz color ⟨hxy, hxz, hyz⟩
    have sxy := symmetry x y
    have sxz := symmetry x z
    have syz := symmetry y z
    have notMono :
        ¬ (red x y ∧ red x z ∧ red y z) ∧ ¬ (¬red x y ∧ ¬red x z ∧ ¬red y z) := by
      by_cases cx : core x <;> by_cases cy : core y <;> by_cases cz : core z
      · exact allCore x y z cx cy cz xy xz yz
      · have h := colorTwo x y z cx cy cz xy xz yz
        exact ⟨fun h' => h.mp h'.2.1 h'.2.2, fun h' => h'.2.1 (h.mpr h'.2.2)⟩
      · have h := colorTwo x z y cx cz cy xz xy yz.symm
        exact ⟨fun h' => h.mp h'.1 (syz.mp h'.2.2),
          fun h' => h'.1 (h.mpr (fun e => h'.2.2 (syz.mpr e)))⟩
      · exact colorOne x y z cx cy cz xy xz yz
      · have h := colorTwo y z x cy cz cx yz xy.symm xz.symm
        exact ⟨fun h' => h.mp (sxy.mp h'.1) (sxz.mp h'.2.1),
          fun h' => h'.1 (sxy.mpr (h.mpr (fun e => h'.2.1 (sxz.mpr e))))⟩
      · have h := colorOne y x z cy cx cz xy.symm yz xz
        exact ⟨fun h' => h.1 ⟨sxy.mp h'.1, h'.2.2, h'.2.1⟩,
          fun h' => h.2 ⟨fun e => h'.1 (sxy.mpr e), h'.2.2, h'.2.1⟩⟩
      · have h := colorOne z x y cz cx cy xz.symm yz.symm xy
        exact ⟨fun h' => h.1 ⟨sxz.mp h'.2.1, syz.mp h'.2.2, h'.1⟩,
          fun h' => h.2 ⟨(fun e => h'.2.1 (sxz.mpr e)), (fun e => h'.2.2 (syz.mpr e)), h'.1⟩⟩
      · exact colorOutside x y z cx cy cz xy xz yz
    cases color <;> simp only [decide_eq_true_eq, decide_eq_false_iff_not] at hxy hxz hyz
    · exact notMono.2 ⟨hxy, hxz, hyz⟩
    · exact notMono.1 ⟨hxy, hxz, hyz⟩

/-- Adjoining at most six vertices to a triangle-free graph preserves the exact
Erdős 151 bound when the resulting graph is K₄-free. -/
theorem triangle_deletion_six {n : ℕ} (G : SimpleGraph (Fin n)) (hG : G.CliqueFree 4)
    (D : Finset (Fin n)) (size : D.card ≤ 6)
    (hit : ∀ x y z, G.Adj x y → G.Adj x z → G.Adj y z → x ∈ D ∨ y ∈ D ∨ z ∈ D) :
    G.cliqueTransversalNumber ≤ n - Erdos151.H n := by
  classical
  by_cases inside : ∃ a ∈ D, ∃ b ∈ D, ∃ c ∈ D, G.Adj a b ∧ G.Adj a c ∧ G.Adj b c
  · obtain ⟨a, ha, b, hb, c, hc, ab, ac, bc⟩ := inside
    let C : Finset (Fin n) := {a, b, c}
    have sub : C ⊆ D := by
      intro w hw
      simp only [C, mem_insert, mem_singleton] at hw
      rcases hw with rfl | rfl | rfl <;> assumption
    have three : C.card = 3 := by simp [C, ab.ne, ac.ne, bc.ne]
    let E := D \ C
    have small : E.card ≤ 3 := by
      dsimp [E]
      rw [card_sdiff_of_subset sub, three]
      omega
    have outside {w : Fin n} (h : ¬onTriangle a b c w) : w ∉ C := by
      simpa [onTriangle, C] using h
    have residualHit (x y z : Fin n) (hx : ¬onTriangle a b c x)
        (hy : ¬onTriangle a b c y) (hz : ¬onTriangle a b c z)
        (xy : G.Adj x y) (xz : G.Adj x z) (yz : G.Adj y z) : x ∈ E ∨ y ∈ E ∨ z ∈ E := by
      exact (hit x y z xy xz yz).imp
        (fun h => mem_sdiff.mpr ⟨h, outside hx⟩)
        (Or.imp (fun h => mem_sdiff.mpr ⟨h, outside hy⟩) (fun h => mem_sdiff.mpr ⟨h, outside hz⟩))
    by_cases insideE : ∃ r ∈ E, ∃ s ∈ E, ∃ t ∈ E, G.Adj r s ∧ G.Adj r t ∧ G.Adj s t
    · obtain ⟨r, hr, s, hs, t, ht, rs, rt, st⟩ := insideE
      have eq : ({r,s,t} : Finset (Fin n)) = E := eq_of_subset_of_card_le
        (by
          intro w hw
          simp only [mem_insert, mem_singleton] at hw
          rcases hw with rfl | rfl | rfl <;> assumption)
        (by simpa [rs.ne, rt.ne, st.ne] using small)
      have dominant (w : Fin n) (hw : w ∈ E) : w = r ∨ G.Adj r w := by
        rw [←eq] at hw
        simp only [mem_insert, mem_singleton] at hw
        rcases hw with rfl | rfl | rfl <;> tauto
      apply vertex_partition_after_triangle G hG a b c ab ac bc (G.Adj r)
      intro x y z hx hy hz xy xz yz bad
      rcases bad with ⟨rx, ry, rz⟩ | ⟨nx, ny, nz⟩
      · exact no_four G hG xy xz yz rx ry rz
      · rcases residualHit x y z hx hy hz xy xz yz with dx | dy | dz
        · rcases dominant x dx with rfl | h
          · exact ny xy
          · exact nx h
        · rcases dominant y dy with rfl | h
          · exact nz yz
          · exact ny h
        · rcases dominant z dz with rfl | h
          · exact nx xz.symm
          · exact nz h
    · apply vertex_partition_after_triangle G hG a b c ab ac bc (· ∈ E)
      intro x y z hx hy hz xy xz yz failure
      rcases failure with ⟨ex, ey, ez⟩ | ⟨nx, ny, nz⟩
      · exact insideE ⟨x, ex, y, ey, z, ez, xy, xz, yz⟩
      · exact (residualHit x y z hx hy hz xy xz yz).elim nx (fun h => h.elim ny nz)
  · apply Erdos151Separator.vertex_partition G (· ∈ D)
    intro x y z xy xz yz bad
    rcases bad with ⟨hx, hy, hz⟩ | ⟨nx, ny, nz⟩
    · exact inside ⟨x, hx, y, hy, z, hz, xy, xz, yz⟩
    · exact (hit x y z xy xz yz).elim nx (fun h => h.elim ny nz)

end Erdos151CliqueDeletion

#print axioms Erdos151CliqueDeletion.vertex_partition_after_triangle
#print axioms Erdos151CliqueDeletion.triangle_deletion_six
