import Separator

/-! Matching exchange for the clique-transversal bound. -/
namespace Erdos151MatchingExchange
open SimpleGraph Finset
open scoped Classical

/-- An edge of the ambient graph with no common neighbor. -/
def Bare {V : Type} (G : SimpleGraph V) (x y : V) : Prop :=
  G.Adj x y ∧ ¬ ∃ z, G.Adj x z ∧ G.Adj y z

theorem Bare.symm {V : Type} {G : SimpleGraph V} {x y : V} (h : Bare G x y) :
    Bare G y x :=
  ⟨h.1.symm, fun ⟨z, hy, hx⟩ => h.2 ⟨z, hx, hy⟩⟩

variable {V : Type} [DecidableEq V] (G : SimpleGraph V) (D : Finset V) (m : V → V)

def comparisonAdj (x y : V) : Prop :=
  (x ∉ D ∧ y ∉ D ∧ Bare G x y) ∨ (x ∈ D ∧ y = m x) ∨ (y ∈ D ∧ x = m y)

def comparison (hm : ∀ x ∈ D, m x ∉ D) : SimpleGraph V where
  Adj := comparisonAdj G D m
  symm := ⟨by
    intro x y h
    rcases h with ⟨hx, hy, hxy⟩ | h | h
    · exact Or.inl ⟨hy, hx, hxy.symm⟩
    · exact Or.inr (Or.inr h)
    · exact Or.inr (Or.inl h)⟩
  loopless := ⟨by
    intro x h
    rcases h with ⟨_, _, hxx⟩ | ⟨hx, heq⟩ | ⟨hx, heq⟩
    · exact G.loopless.irrefl x hxx.1
    · exact hm x hx (heq ▸ hx)
    · exact hm x hx (heq ▸ hx)⟩

omit [DecidableEq V] in
theorem comparison_triangleFree (hm : ∀ x ∈ D, m x ∉ D)
    (isol : ∀ x ∈ D, ∀ y ∉ D, ¬ Bare G (m x) y) :
    Erdos151Separator.TriangleFree (comparison G D m hm) := by
  intro x y z hxy hxz hyz
  change comparisonAdj G D m x y at hxy
  change comparisonAdj G D m x z at hxz
  change comparisonAdj G D m y z at hyz
  have noLoop (a : V) : ¬ Bare G a a := fun h => G.loopless.irrefl a h.1
  have symmBare {a b : V} (h : Bare G a b) := h.symm
  have noTriangle {a b c : V} (ab : Bare G a b) (ac : Bare G a c)
      (bc : Bare G b c) : False := ab.2 ⟨c, ac.1, bc.1⟩
  grind [comparisonAdj]

noncomputable def exchange (x : V) : V := if x ∈ D then m x else x

theorem exchanged_free {I : Finset V} (hm : ∀ x ∈ D, m x ∉ D)
    (inj : Set.InjOn m (↑D : Set V))
    (isol : ∀ x ∈ D, ∀ y ∉ D, ¬ Bare G (m x) y)
    (hit : ∀ x y z, G.Adj x y → G.Adj x z → G.Adj y z → x ∈ D ∨ y ∈ D ∨ z ∈ D)
    (hi : (comparison G D m hm).IsIndepSet I) :
    (I.image (exchange D m)).card = I.card ∧
      Erdos151Separator.Free G (I.image (exchange D m)) := by
  classical
  have noAdj (x y : V) (hx : x ∈ I) (hy : y ∈ I)
      (h : comparisonAdj G D m x y) : False :=
    hi hx hy ((comparison G D m hm).ne_of_adj h) h
  have routeInj : Set.InjOn (exchange D m) (↑I : Set V) := by
    intro x hx y hy he
    by_cases dx : x ∈ D <;> by_cases dy : y ∈ D
    · exact inj dx dy (by simpa [exchange, dx, dy] using he)
    · exact (noAdj x y hx hy (Or.inr (Or.inl ⟨dx, by simpa [exchange, dx, dy] using he.symm⟩))).elim
    · exact (noAdj x y hx hy (Or.inr (Or.inr ⟨dy, by simpa [exchange, dx, dy] using he⟩))).elim
    · simpa [exchange, dx, dy] using he
  have out (x : V) (hx : x ∈ I.image (exchange D m)) : x ∉ D := by
    obtain ⟨u, _, rfl⟩ := mem_image.mp hx
    by_cases du : u ∈ D
    · simpa [exchange, du] using hm u du
    · simp [exchange, du]
  have bareFree (x y : V) (hx : x ∈ I.image (exchange D m))
      (hy : y ∈ I.image (exchange D m)) (b : Bare G x y) : False := by
    have dx := out x hx
    have dy := out y hy
    obtain ⟨u, hu, rfl⟩ := mem_image.mp hx
    obtain ⟨v, hv, rfl⟩ := mem_image.mp hy
    by_cases du : u ∈ D
    · exact isol u du _ dy (by simpa [exchange, du] using b)
    by_cases dv : v ∈ D
    · exact isol v dv _ dx (by simpa [exchange, dv] using b.symm)
    · exact noAdj u v hu hv (Or.inl ⟨du, dv, by simpa [exchange, du, dv] using b⟩)
  refine ⟨card_image_of_injOn routeInj, ?_⟩
  intro K hK contained
  obtain ⟨x, hx, y, hy, ne⟩ : ∃ x ∈ K, ∃ y ∈ K, x ≠ y := by
    by_contra! all
    have le := Finset.card_le_one.mpr all
    have big := hK.2
    omega
  have xy := hK.1.1 hx hy ne
  have kdx := out x (contained hx)
  have kdy := out y (contained hy)
  have pair (z : V) (hz : z ∈ K) : z = x ∨ z = y := by
    by_contra! neq
    rcases hit x y z xy (hK.1.1 hx hz neq.1.symm) (hK.1.1 hy hz neq.2.symm) with d | d | d
    · exact kdx d
    · exact kdy d
    · exact out z (contained hz) d
  apply bareFree x y (contained hx) (contained hy) ⟨xy, ?_⟩
  intro ⟨z, xz, yz⟩
  have az (u : V) (hu : u ∈ K) : G.Adj z u := by
    rcases pair u hu with rfl | rfl
    · exact xz.symm
    · exact yz.symm
  have insertClique : G.IsClique (↑(insert z K) : Set V) := by
    intro u hu v hv uv
    simp only [Finset.coe_insert, Set.mem_insert_iff] at hu hv
    rcases hu with e | hu'
    · subst u
      rcases hv with e | hv'
      · exact (uv e.symm).elim
      · exact az v hv'
    · rcases hv with e | hv'
      · subst v
        exact (az u hu').symm
      · exact hK.1.1 hu' hv' uv
  have hz := hK.1.2 insertClique (Finset.subset_insert z K) (Finset.mem_insert_self z K)
  rcases pair z hz with eq | eq
  · exact G.ne_of_adj xz eq.symm
  · exact G.ne_of_adj yz eq.symm

/-- One may replace a triangle transversal by distinct isolated vertices of the
ambient bare-edge graph on the complement. -/
theorem matching_exchange {n : ℕ} (G : SimpleGraph (Fin n)) (D : Finset (Fin n))
    (m : Fin n → Fin n) (out : ∀ x ∈ D, m x ∉ D) (inj : Set.InjOn m (↑D : Set (Fin n)))
    (isol : ∀ x ∈ D, ∀ y ∉ D, ¬ Bare G (m x) y)
    (hit : ∀ x y z, G.Adj x y → G.Adj x z → G.Adj y z → x ∈ D ∨ y ∈ D ∨ z ∈ D) :
    G.cliqueTransversalNumber ≤ n - Erdos151.H n := by
  classical
  let F := comparison G D m out
  have tf : F.CliqueFree 3 :=
    (Erdos151Separator.triangleFree_iff F).mp (comparison_triangleFree G D m out isol)
  obtain ⟨I, hi⟩ := Erdos151Separator.attained F tf
  obtain ⟨card, free⟩ := exchanged_free G D m out inj isol hit hi.isIndepSet
  exact Erdos151Separator.bound_of_free G _ free (by rw [card, hi.card_eq])

noncomputable def residualIsolates {V : Type} [Fintype V] [DecidableEq V]
    (G : SimpleGraph V) (D : Finset V) : Finset V :=
  univ.filter (fun x => x ∉ D ∧ ∀ y ∉ D, ¬ Bare G x y)

theorem mem_residualIsolates {V : Type} [Fintype V] [DecidableEq V]
    (G : SimpleGraph V) (D : Finset V) (x : V) :
    x ∈ residualIsolates G D ↔ x ∉ D ∧ ∀ y ∉ D, ¬ Bare G x y := by
  classical
  simp [residualIsolates]

/-- Enough isolated vertices in the ambient bare-edge graph after discarding a
triangle transversal give the Erdős bound at every order. -/
theorem matching_exchange_of_card {n : ℕ} (G : SimpleGraph (Fin n)) (D : Finset (Fin n))
    (enough : D.card ≤ (residualIsolates G D).card)
    (hit : ∀ x y z, G.Adj x y → G.Adj x z → G.Adj y z → x ∈ D ∨ y ∈ D ∨ z ∈ D) :
    G.cliqueTransversalNumber ≤ n - Erdos151.H n := by
  classical
  obtain ⟨f, hf⟩ := Function.Embedding.exists_of_card_le_finset
    (α := ↥D) (s := residualIsolates G D) (by simpa using enough)
  let m (x : Fin n) : Fin n := if hx : x ∈ D then f ⟨x, hx⟩ else x
  have spec (x : Fin n) (hx : x ∈ D) : m x ∉ D ∧ ∀ y ∉ D, ¬ Bare G (m x) y := by
    have mem : m x ∈ residualIsolates G D := by
      simpa [m, hx] using hf ⟨⟨x, hx⟩, rfl⟩
    exact (mem_residualIsolates G D (m x)).mp mem
  have inj : Set.InjOn m (↑D : Set (Fin n)) := by
    intro x hx y hy he
    change x ∈ D at hx
    change y ∈ D at hy
    have eq : f ⟨x, hx⟩ = f ⟨y, hy⟩ := by simpa [m, hx, hy] using he
    exact congrArg Subtype.val (f.injective eq)
  exact matching_exchange G D m (fun x hx => (spec x hx).1) inj
    (fun x hx => (spec x hx).2) hit

end Erdos151MatchingExchange

#print axioms Erdos151MatchingExchange.matching_exchange

#print axioms Erdos151MatchingExchange.matching_exchange_of_card
