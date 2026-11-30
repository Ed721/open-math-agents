import Mathlib

namespace GuardedRecoloring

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
  sameGuard : ∀ a x b y, mark a x → mark b y → side a = side b →
    adj a b → ¬ Representative mark a b →
    ∃ i j k, ({i,j,k} : Set V) ⊆ {a,x,b,y} ∧ adj i j ∧ adj j k ∧ adj i k
  mirror : ∀ a x b y, mark a x → mark b y → side a ≠ side b →
    adj a b → adj b x → adj a y
  leavesRed : ∀ a b c, adj a b → adj a c → adj b c →
    side a = side b → side a = side c →
    ¬ (Representative mark a b ∧ Representative mark a c ∧ Representative mark b c)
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
    (hsame : side a = side b) (hopp : side a ≠ side c)
    (unmarked : ¬ Representative mark a b)
    (hs : Spoke adj mark a c ∨ Spoke adj mark c a)
    (ht : Spoke adj mark b c ∨ Spoke adj mark c b) : False := by
  rcases hs with ⟨x, hax, hcx⟩ | ⟨x, hcx, hax⟩
  · rcases ht with ⟨y, hby, hcy⟩ | ⟨y, hcy, hby⟩
    · obtain ⟨i,j,k,hin,hij,hjk,hik⟩ := h.sameGuard a x b y hax hby hsame hab unmarked
      have hadj : ∀ u ∈ ({a,x,b,y} : Set V), adj c u := by
        intro u hu
        simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hu
        rcases hu with rfl | rfl | rfl | rfl
        · exact h.symm hac
        · exact hcx
        · exact h.symm hbc
        · exact hcy
      exact h.noCliqueFour c i j k (hadj _ (hin (by simp))) (hadj _ (hin (by simp)))
        (hadj _ (hin (by simp))) hij hik hjk
    · have hay := h.mirror a x c y hax hcy hopp hac hcx
      exact h.noCliqueFour a b c y hab hac hay hbc hby (h.markEdge c y hcy)
  · rcases ht with ⟨y, hby, hcy⟩ | ⟨y, hcy, hby⟩
    · have hbx := h.mirror b y c x hby hcx (fun t => hopp (hsame.trans t)) hbc hcy
      exact h.noCliqueFour a b c x hab hac hax hbc hbx (h.markEdge c x hcx)
    · obtain rfl := h.unique c x y hcx hcy
      exact h.noCliqueFour c x a b (h.markEdge c x hcx) (h.symm hac)
        (h.symm hbc) (h.symm hax) (h.symm hby) hab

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
    (hr : Red adj side mark a c) (hu : Red adj side mark b c) : ¬ Red adj side mark a b := by
  intro habRed
  have unmarked : ¬ Representative mark a b := by simpa [Red, hs] using habRed
  have hv : side b ≠ side c := fun e => ht (hs.trans e)
  simp only [Red, if_neg ht, if_neg hv] at hr hu
  exact spoke_wedge h hac hbc hab hs ht unmarked hr hu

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
      have hn := h.leavesRed a b c hab hac hbc hAB hAC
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

end GuardedRecoloring
