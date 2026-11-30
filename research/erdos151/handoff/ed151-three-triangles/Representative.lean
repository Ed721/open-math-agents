import Mathlib

namespace RepresentativeRecoloring

variable {V : Type*} (adj : V → V → Prop) (side : V → Bool) (mark : V → V → Prop)

/-- An unordered representative edge has one chosen orientation. -/
def Representative (a b : V) : Prop :=
  mark a b ∨ mark b a

/-- Recolor from a chosen center to each exterior common neighbor of its edge. -/
def Spoke (a b : V) : Prop :=
  ∃ c, mark a c ∧ adj b c

/-- Internal representatives are blue, and exterior edges start blue. -/
def Red (a b : V) : Prop :=
  if side a = side b then ¬ Representative mark a b
  else Spoke adj mark a b ∨ Spoke adj mark b a

structure Hypotheses : Prop where
  symm : ∀ ⦃a b⦄, adj a b → adj b a
  irrefl : ∀ a, ¬ adj a a
  noCliqueFour : ∀ a b c d, adj a b → adj a c → adj a d →
    adj b c → adj b d → adj c d → False
  markEdge : ∀ a b, mark a b → adj a b
  markSide : ∀ a b, mark a b → side a = side b
  unique : ∀ a b c, mark a b → mark a c → b = c
  independent : ∀ a b c d, mark a b → mark c d → ¬ adj a c
  hits : ∀ a b c, adj a b → adj a c → adj b c →
    side a = side b → side a = side c →
      Representative mark a b ∨ Representative mark a c ∨ Representative mark b c

variable {adj side mark}

theorem symmetric_red {a b : V} (h : Red adj side mark a b) : Red adj side mark b a := by
  unfold Red Representative at *
  by_cases hs : side a = side b
  · simp only [if_pos hs, if_pos hs.symm] at *
    tauto
  · simp only [if_neg hs, if_neg (Ne.symm hs)] at *
    tauto

private theorem spoke_wedge (h : Hypotheses adj side mark)
    {a b c : V} (hac : adj a c) (hbc : adj b c) (hab : adj a b)
    (hs : Spoke adj mark a c ∨ Spoke adj mark c a)
    (ht : Spoke adj mark b c ∨ Spoke adj mark c b) : False := by
  rcases hs with ⟨x, hax, hcx⟩ | ⟨x, hcx, hax⟩
  · rcases ht with ⟨y, hby, _⟩ | ⟨y, hcy, _⟩
    · exact h.independent a x b y hax hby hab
    · exact h.independent a x c y hax hcy hac
  · rcases ht with ⟨y, hby, _⟩ | ⟨y, hcy, hby⟩
    · exact h.independent b y c x hby hcx hbc
    · obtain rfl := h.unique c x y hcx hcy
      exact h.noCliqueFour c x a b (h.markEdge c x hcx) (h.symm hac)
        (h.symm hbc) (h.symm hax) (h.symm hby) hab

private theorem selected_wedge (h : Hypotheses adj side mark)
    {a b c : V} (hac : adj a c) (hbc : adj b c) (hab : adj a b)
    (hs : Representative mark a c) (ht : Representative mark b c) : False := by
  rcases hs with hx | hx
  · rcases ht with hy | hy
    · exact h.independent a c b c hx hy hab
    · exact h.independent a c c b hx hy hac
  · rcases ht with hy | hy
    · exact h.independent b c c a hy hx hbc
    · obtain rfl := h.unique c a b hx hy
      exact h.irrefl a hab

private theorem mixed_blue (h : Hypotheses adj side mark)
    {a b c : V} (hac : adj a c) (hbc : adj b c)
    (hs : side a = side b) (ht : side a ≠ side c)
    (hab : ¬ Red adj side mark a b) :
    Red adj side mark a c ∨ Red adj side mark b c := by
  have hu : side b ≠ side c := fun e => ht (hs.trans e)
  simp only [Red, if_pos hs, if_neg ht, if_neg hu, not_not] at *
  rcases hab with he | he
  · exact Or.inl (Or.inl ⟨b, he, h.symm hbc⟩)
  · exact Or.inr (Or.inl ⟨a, he, h.symm hac⟩)

private theorem mixed_red (h : Hypotheses adj side mark)
    {a b c : V} (hab : adj a b) (hac : adj a c) (hbc : adj b c)
    (hs : side a = side b) (ht : side a ≠ side c)
    (hr : Red adj side mark a c) (hu : Red adj side mark b c) : False := by
  have hv : side b ≠ side c := fun e => ht (hs.trans e)
  simp only [Red, if_neg ht, if_neg hv] at hr hu
  exact spoke_wedge h hac hbc hab hr hu

/-- Every triangle has both colors under the representative recoloring. -/
theorem good_recoloring (h : Hypotheses adj side mark)
    {a b c : V} (hab : adj a b) (hac : adj a c) (hbc : adj b c) :
    (Red adj side mark a b ∨ Red adj side mark a c ∨ Red adj side mark b c) ∧
    ¬ (Red adj side mark a b ∧ Red adj side mark a c ∧ Red adj side mark b c) := by
  classical
  by_cases hAB : side a = side b
  · by_cases hAC : side a = side c
    · have hBC := hAB.symm.trans hAC
      have hh := h.hits a b c hab hac hbc hAB hAC
      have hn := selected_wedge h hac hbc hab
      simp only [Red, if_pos hAB, if_pos hAC, if_pos hBC]
      tauto
    · have hh := mixed_blue h hac hbc hAB hAC
      have hn := mixed_red h hab hac hbc hAB hAC
      tauto
  · by_cases hAC : side a = side c
    · have hh := mixed_blue h hab (h.symm hbc) hAC hAB
      have hn := mixed_red h hac hab (h.symm hbc) hAC hAB
      have hs : Red adj side mark c b ↔ Red adj side mark b c :=
        ⟨fun hr => symmetric_red hr, fun hr => symmetric_red hr⟩
      rw [hs] at hh hn
      tauto
    · have hBC : side b = side c := by
        cases hsa : side a <;> cases hsb : side b <;> cases hsc : side c <;> simp_all
      have hh := mixed_blue h (h.symm hab) (h.symm hac) hBC (Ne.symm hAB)
      have hn := mixed_red h hbc (h.symm hab) (h.symm hac) hBC (Ne.symm hAB)
      have hs : Red adj side mark b a ↔ Red adj side mark a b :=
        ⟨fun hr => symmetric_red hr, fun hr => symmetric_red hr⟩
      have ht : Red adj side mark c a ↔ Red adj side mark a c :=
        ⟨fun hr => symmetric_red hr, fun hr => symmetric_red hr⟩
      rw [hs, ht] at hh hn
      tauto

/-- The triangle condition and symmetry give an undirected good edge coloring. -/
theorem exists_good_coloring (h : Hypotheses adj side mark) :
    ∃ red : V → V → Prop,
      (∀ ⦃a b⦄, red a b → red b a) ∧
      (∀ ⦃a b c⦄, adj a b → adj a c → adj b c →
        (red a b ∨ red a c ∨ red b c) ∧ ¬ (red a b ∧ red a c ∧ red b c)) := by
  refine ⟨Red adj side mark, ?_, ?_⟩
  · intro a b hr
    exact symmetric_red hr
  · intro a b c hab hac hbc
    exact good_recoloring h hab hac hbc

#print axioms exists_good_coloring

end RepresentativeRecoloring
