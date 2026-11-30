import FormalConjectures.ErdosProblems.«151»

/-! A separator bound for Erdős 151, using Construction 1 of Xu, Xie and
Radziszowski, "A Constructive Approach for the Lower Bounds on the Ramsey
Numbers R(s,t)". The two comparison graphs need only share an independent set. -/

namespace Erdos151Separator
open Finset SimpleGraph
open scoped Classical

inductive Vertex (X Y I : Type) where
  | left : X → Vertex X Y I
  | right : Y → Vertex X Y I
  | extra : I → Vertex X Y I
  deriving DecidableEq, Fintype

variable {X Y I : Type} (G : SimpleGraph X) (J : SimpleGraph Y)
  (f : I ↪ X) (g : I ↪ Y)

def glueAdj : Vertex X Y I → Vertex X Y I → Prop
  | .left x, .left x' => G.Adj x x'
  | .right y, .right y' => J.Adj y y'
  | .left x, .right y | .right y, .left x => ∃ i, x = f i ∧ y = g i
  | .left x, .extra i | .extra i, .left x => G.Adj x (f i)
  | .right y, .extra i | .extra i, .right y => J.Adj y (g i)
  | .extra _, .extra _ => False

def glue : SimpleGraph (Vertex X Y I) where
  Adj := glueAdj G J f g
  symm := ⟨by
    rintro (x|y|i) (z|w|j) h <;> first | exact h | exact h.symm⟩
  loopless := ⟨by rintro (x|y|i) <;> simp [glueAdj]⟩

def TriangleFree {V : Type} (F : SimpleGraph V) :=
  ∀ x y z, F.Adj x y → F.Adj x z → F.Adj y z → False

theorem triangleFree_iff {V : Type} (F : SimpleGraph V) :
    TriangleFree F ↔ F.CliqueFree 3 := by
  classical
  constructor
  · intro h s hs
    obtain ⟨a,b,c,ab,ac,bc,_⟩ := is3Clique_iff.mp hs
    exact h a b c ab ac bc
  · intro h x y z xy xz yz
    exact h _ (is3Clique_triple_iff.mpr ⟨xy,xz,yz⟩)

theorem glue_triangleFree (hG : TriangleFree G) (hJ : TriangleFree J)
    (hf : ∀ i j, ¬G.Adj (f i) (f j)) (_hg : ∀ i j, ¬J.Adj (g i) (g j)) :
    TriangleFree (glue G J f g) := by
  rintro (x|y|i) (x'|y'|j) (x''|y''|k) ab ac bc
  all_goals simp only [glue, glueAdj] at ab ac bc
  all_goals grind [TriangleFree, SimpleGraph.adj_comm]

noncomputable def route (s : Finset (Vertex X Y I)) : Vertex X Y I → X ⊕ Y
  | .left x => .inl x
  | .right y => .inr y
  | .extra i => if .left (f i) ∈ s then .inr (g i) else .inl (f i)

theorem glue_card [Finite X] [Finite Y] (s : Finset (Vertex X Y I))
    (hs : (glue G J f g).IsIndepSet s)
    (hf : ∀ i j, ¬G.Adj (f i) (f j)) (hg : ∀ i j, ¬J.Adj (g i) (g j)) :
    s.card ≤ G.indepNum + J.indepNum := by
  classical
  have noEdge (u v : Vertex X Y I) (hu : u ∈ s) (hv : v ∈ s) :
      ¬glueAdj G J f g u v := fun h => hs hu hv ((glue G J f g).ne_of_adj h) h
  have unmatched (i : I) (hl : .left (f i) ∈ s) (hr : .right (g i) ∈ s) : False :=
    noEdge (.left (f i)) (.right (g i)) hl hr ⟨i,rfl,rfl⟩
  have inj : Set.InjOn (route f g s) s := by
    rintro (x|y|i) hu (z|w|j) hv eq
    all_goals simp only [route] at eq
    all_goals grind
  let out := s.image (route f g s)
  have leftOK : G.IsIndepSet out.toLeft := by
    intro x hx z hz _ e
    obtain ⟨u,hu,eu⟩ := mem_image.mp (mem_toLeft.mp hx)
    obtain ⟨v,hv,ev⟩ := mem_image.mp (mem_toLeft.mp hz)
    have h := noEdge u v hu hv
    cases u <;> cases v <;> simp only [route] at eu ev <;>
      simp only [glueAdj] at h <;> grind [SimpleGraph.adj_comm]
  have rightOK : J.IsIndepSet out.toRight := by
    intro y hy w hw _ e
    obtain ⟨u,hu,eu⟩ := mem_image.mp (mem_toRight.mp hy)
    obtain ⟨v,hv,ev⟩ := mem_image.mp (mem_toRight.mp hw)
    have h := noEdge u v hu hv
    cases u <;> cases v <;> simp only [route] at eu ev <;>
      simp only [glueAdj] at h <;> grind [SimpleGraph.adj_comm]
  calc s.card = out.card := (card_image_of_injOn inj).symm
       _ = out.toLeft.card + out.toRight.card := card_toLeft_add_card_toRight.symm
       _ ≤ _ := Nat.add_le_add leftOK.card_le_indepNum rightOK.card_le_indepNum

private def sizes (n : ℕ) : Set ℕ :=
  {k | ∀ F : SimpleGraph (Fin n), F.CliqueFree 3 → ∃ s, F.IsNIndepSet k s}

private theorem bounded_sizes (n : ℕ) : BddAbove (sizes n) := by
  refine ⟨n, fun k hk => ?_⟩
  obtain ⟨s,hs⟩ := hk ⊥ (cliqueFree_bot (by decide))
  simpa [← hs.card_eq] using s.card_le_univ

theorem attained {n : ℕ} (F : SimpleGraph (Fin n)) (ht : F.CliqueFree 3) :
    ∃ s, F.IsNIndepSet (Erdos151.H n) s := by
  have h0 : 0 ∈ sizes n := fun _ _ => ⟨∅, by simp [isNIndepSet_iff]⟩
  exact (Nat.sSup_mem ⟨0,h0⟩ (bounded_sizes n) : Erdos151.H n ∈ sizes n) F ht

theorem extremizer (n : ℕ) :
    ∃ F : SimpleGraph (Fin n), F.CliqueFree 3 ∧ F.indepNum = Erdos151.H n := by
  classical
  by_contra! h
  have bigger : Erdos151.H n + 1 ∈ sizes n := by
    intro F ht
    obtain ⟨t,htop⟩ := F.exists_isNIndepSet_indepNum
    obtain ⟨s,hs⟩ := attained F ht
    have low := hs.isIndepSet.card_le_indepNum
    have ne := h F ht
    obtain ⟨u,hu,size⟩ := t.exists_subset_card_eq (n := Erdos151.H n + 1)
      (by have := hs.card_eq; have := htop.card_eq; omega)
    exact ⟨u,htop.isIndepSet.mono (by exact_mod_cast hu),size⟩
  exact Nat.not_succ_le_self _ (le_csSup (bounded_sizes n) bigger)

private theorem marks {n c : ℕ} (F : SimpleGraph (Fin n)) (ht : F.CliqueFree 3)
    (hc : c ≤ Erdos151.H n) :
    ∃ e : Fin c ↪ Fin n, ∀ i j, ¬F.Adj (e i) (e j) := by
  classical
  obtain ⟨s,hs⟩ := attained F ht
  have le : c ≤ Fintype.card s := by simpa [hs.card_eq] using hc
  let e := (Fin.castLEEmb le).trans (Fintype.equivFin s).symm.toEmbedding
  refine ⟨e.trans (Function.Embedding.subtype _), fun i j edge => ?_⟩
  exact hs.1 (e i).property (e j).property edge.ne edge

private theorem H_sample {n : ℕ} {V : Type} (F : SimpleGraph V)
    (ht : TriangleFree F) (e : Fin n ↪ V) :
    ∃ t : Finset V, F.IsIndepSet t ∧ t.card = Erdos151.H n := by
  classical
  have good : TriangleFree (F.comap e) := fun x y z => ht (e x) (e y) (e z)
  obtain ⟨s,hs⟩ := attained _ ((triangleFree_iff _).mp good)
  refine ⟨s.map e, ?_, by simpa using hs.card_eq⟩
  intro x hx y hy hxy adj
  obtain ⟨a,ha,rfl⟩ := mem_map.mp hx
  obtain ⟨b,hb,rfl⟩ := mem_map.mp hy
  exact hs.1 ha hb (fun eq => hxy (congrArg e eq)) adj

private def vertexEquiv : Vertex X Y I ≃ (X ⊕ Y) ⊕ I where
  toFun
    | .left x => .inl (.inl x)
    | .right y => .inl (.inr y)
    | .extra i => .inr i
  invFun
    | .inl (.inl x) => .left x
    | .inl (.inr y) => .right y
    | .inr i => .extra i
  left_inv := by rintro (_|_|_) <;> rfl
  right_inv := by rintro ((_ | _) | _) <;> rfl

/-- The two extremizers absorb up to the smaller of their independence numbers
in extra vertices while their combined independence budget stays fixed. -/
theorem H_glue {a b c n : ℕ} (ha : c ≤ Erdos151.H a) (hb : c ≤ Erdos151.H b)
    (hn : n ≤ a+b+c) : Erdos151.H n ≤ Erdos151.H a + Erdos151.H b := by
  classical
  obtain ⟨G,tG,eqG⟩ := extremizer a
  obtain ⟨J,tJ,eqJ⟩ := extremizer b
  obtain ⟨f,hf⟩ := marks G tG ha
  obtain ⟨g,hg⟩ := marks J tJ hb
  let V := Vertex (Fin a) (Fin b) (Fin c)
  have card : Fintype.card V = a+b+c :=
    (Fintype.card_congr vertexEquiv).trans (by simp)
  let e := (Fin.castLEEmb (hn.trans_eq card.symm)).trans (Fintype.equivFin V).symm.toEmbedding
  obtain ⟨s,hs,size⟩ := H_sample (glue G J f g) (glue_triangleFree G J f g
    ((triangleFree_iff G).mpr tG) ((triangleFree_iff J).mpr tJ) hf hg) e
  simpa only [size,eqG,eqJ] using glue_card G J f g s hs hf hg

/-- A free set contains no entire nontrivial maximal clique of the ambient graph. -/
def Free {V : Type} (G : SimpleGraph V) (s : Finset V) :=
  ∀ t, G.IsBigMaximalClique t → ¬ t ⊆ s

theorem free_of_bound {m : ℕ} (G : SimpleGraph (Fin m))
    (h : G.cliqueTransversalNumber ≤ m - Erdos151.H m) :
    ∃ s : Finset (Fin m), Free G s ∧ Erdos151.H m ≤ s.card := by
  classical
  have witness : ∃ T : Finset (Fin m), G.IsCliqueTransversal T ∧
      T.card = G.cliqueTransversalNumber := by
    apply Nat.sInf_mem (s := {k | ∃ T : Finset (Fin m), G.IsCliqueTransversal T ∧ T.card = k})
    refine ⟨m,univ,fun t ht => ?_,by simp⟩
    obtain ⟨v,hv⟩ := card_pos.mp (show 0 < t.card by have := ht.2; omega)
    exact ⟨v,hv,mem_univ _⟩
  obtain ⟨T,trans,eq⟩ := witness
  refine ⟨Tᶜ, fun t ht sub => ?_, ?_⟩
  · obtain ⟨v,hv,hit⟩ := trans t ht
    exact (mem_compl.mp (sub hv)) hit
  · have ⟨s,hs⟩ := attained (⊥ : SimpleGraph (Fin m)) (cliqueFree_bot (by decide))
    have le : Erdos151.H m ≤ m := by simpa [← hs.card_eq] using s.card_le_univ
    rw [card_compl,Fintype.card_fin]
    omega

theorem free_map {V W : Type} (G : SimpleGraph V) (e : W ↪ V) {s : Finset W}
    (hs : Free (G.comap e) s) : Free G (s.map e) := by
  classical
  intro t ht sub
  obtain ⟨u,hu,rfl⟩ := subset_map_iff.mp sub
  have liftClique (t : Finset W) (c : (G.comap e).IsClique t) : G.IsClique (t.map e) := by
    intro x hx y hy ne
    obtain ⟨a,ha,rfl⟩ := mem_map.mp hx
    obtain ⟨b,hb,rfl⟩ := mem_map.mp hy
    exact c ha hb (fun h => ne (congrArg e h))
  apply hs u _ hu
  refine ⟨⟨?_,?_⟩, by simpa using ht.2⟩
  · intro x hx y hy ne
    exact ht.1.1 (mem_map_of_mem e hx) (mem_map_of_mem e hy) (e.injective.ne ne)
  · intro z hz uz
    exact map_subset_map.mp (ht.1.2 (liftClique z hz) (map_subset_map.mpr uz))

/-- No maximal clique surviving inside the two ranges uses both sides.
Edges between the ranges are allowed when every maximal clique containing such
an edge also uses a discarded vertex. -/
def Split {V : Type} (G : SimpleGraph V) (A B : Finset V) [DecidableEq V] :=
  ∀ t, G.IsBigMaximalClique t → t ⊆ A ∪ B → t ⊆ A ∨ t ⊆ B

theorem free_union {V : Type} [DecidableEq V] (G : SimpleGraph V)
    {A B U W : Finset V} (hab : Disjoint A B) (cut : Split G A B)
    (hu : U ⊆ A) (hw : W ⊆ B) (fu : Free G U) (fw : Free G W) : Free G (U ∪ W) := by
  intro t ht h
  rcases cut t ht (h.trans (union_subset_union hu hw)) with l | r
  · apply fu t ht
    intro x hx
    rcases mem_union.mp (h hx) with mem | mem
    · exact mem
    · exact False.elim (disjoint_left.mp hab (l hx) (hw mem))
  · apply fw t ht
    intro x hx
    rcases mem_union.mp (h hx) with mem | mem
    · exact False.elim (disjoint_left.mp hab (hu mem) (r hx))
    · exact mem

theorem bound_of_free {n : ℕ} (G : SimpleGraph (Fin n)) (s : Finset (Fin n))
    (hs : Free G s) (size : Erdos151.H n ≤ s.card) :
    G.cliqueTransversalNumber ≤ n - Erdos151.H n := by
  classical
  have trans : G.IsCliqueTransversal sᶜ := by
    intro t ht
    by_contra! h
    exact hs t ht (fun x hx => by simpa using h x hx)
  exact (Nat.sInf_le (show ∃ T, G.IsCliqueTransversal T ∧ T.card = sᶜ.card from
    ⟨sᶜ,trans,rfl⟩)).trans (by simp only [card_compl,Fintype.card_fin]; omega)

/-- Sizes a and b are comparison orders. They can exceed the sizes of the two
parts when one has a better local free set than its own Ramsey guarantee. -/
theorem separator_with_witnesses {n a b c : ℕ} (G : SimpleGraph (Fin n))
    {A B U W : Finset (Fin n)} (hab : Disjoint A B) (cut : Split G A B)
    (hu : U ⊆ A) (hw : W ⊆ B) (fu : Free G U) (fw : Free G W)
    (su : Erdos151.H a ≤ U.card) (sw : Erdos151.H b ≤ W.card)
    (ha : c ≤ Erdos151.H a) (hb : c ≤ Erdos151.H b) (hn : n ≤ a+b+c) :
    G.cliqueTransversalNumber ≤ n - Erdos151.H n := by
  apply bound_of_free G (U ∪ W) (free_union G hab cut hu hw fu fw)
  rw [card_union_of_disjoint (hab.mono hu hw)]
  exact (H_glue ha hb hn).trans (Nat.add_le_add su sw)

/-- A separation gives the target for the whole graph from the two smaller
instances. No assumption on clique size is needed in the gluing step. -/
theorem separator {n a b c : ℕ} (G : SimpleGraph (Fin n))
    (e : Fin a ↪ Fin n) (f : Fin b ↪ Fin n)
    (disj : Disjoint (univ.map e) (univ.map f)) (cut : Split G (univ.map e) (univ.map f))
    (l : (G.comap e).cliqueTransversalNumber ≤ a - Erdos151.H a)
    (r : (G.comap f).cliqueTransversalNumber ≤ b - Erdos151.H b)
    (ha : c ≤ Erdos151.H a) (hb : c ≤ Erdos151.H b) (hn : n ≤ a+b+c) :
    G.cliqueTransversalNumber ≤ n - Erdos151.H n := by
  obtain ⟨U,fu,su⟩ := free_of_bound _ l
  obtain ⟨W,fw,sw⟩ := free_of_bound _ r
  exact separator_with_witnesses G disj cut (map_subset_map.mpr (subset_univ U))
    (map_subset_map.mpr (subset_univ W)) (free_map G e fu) (free_map G f fw)
    (by simpa using su) (by simpa using sw) ha hb hn

/-- An ordinary vertex separator always separates the surviving maximal cliques. -/
theorem split_of_no_cross_edge {V : Type} [DecidableEq V] (G : SimpleGraph V)
    {A B : Finset V} (disj : Disjoint A B)
    (noCross : ∀ x ∈ A, ∀ y ∈ B, ¬G.Adj x y) : Split G A B := by
  intro t ht sub
  by_contra! neither
  obtain ⟨y,hy,hya⟩ := not_subset.mp neither.1
  obtain ⟨x,hx,hxb⟩ := not_subset.mp neither.2
  have xa := (mem_union.mp (sub hx)).resolve_right hxb
  have yb := (mem_union.mp (sub hy)).resolve_left hya
  have ne : x ≠ y := fun eq => disjoint_left.mp disj xa (eq ▸ yb)
  exact noCross x xa y yb (ht.1.1 hx hy ne)

/-- A smallest K4-free counterexample cannot have such a separation. -/
theorem smallest_failure {n a b : ℕ} (G : SimpleGraph (Fin n)) (hG : G.CliqueFree 4)
    (failure : n - Erdos151.H n < G.cliqueTransversalNumber)
    (small : ∀ m < n, ∀ F : SimpleGraph (Fin m), F.CliqueFree 4 →
      F.cliqueTransversalNumber ≤ m - Erdos151.H m)
    (e : Fin a ↪ Fin n) (f : Fin b ↪ Fin n) (sa : a < n) (sb : b < n)
    (disj : Disjoint (univ.map e) (univ.map f)) (cut : Split G (univ.map e) (univ.map f)) :
    a + b + min (Erdos151.H a) (Erdos151.H b) < n := by
  have induced {m : ℕ} (u : Fin m ↪ Fin n) : (G.comap u).CliqueFree 4 := by
    let emb : G.comap u ↪g G := ⟨u,by rfl⟩
    exact hG.comap emb.isContained
  exact lt_of_not_ge (fun h => (not_le_of_gt failure)
    (separator G e f disj cut (small a sa _ (induced e)) (small b sb _ (induced f))
      (min_le_left _ _) (min_le_right _ _) h))

theorem H_pos {a : ℕ} (ha : 0 < a) : 1 ≤ Erdos151.H a := by
  apply le_csSup (bounded_sizes a)
  intro F _
  exact ⟨{⟨0,ha⟩}, by simp [isNIndepSet_iff]⟩

theorem H_two_le {a : ℕ} (ha : 3 ≤ a) : 2 ≤ Erdos151.H a := by
  classical
  apply le_csSup (bounded_sizes a)
  intro F tri
  have pair : ∃ x y : Fin a, x ≠ y ∧ ¬F.Adj x y := by
    by_contra! full
    let x : Fin a := ⟨0,by omega⟩
    let y : Fin a := ⟨1,by omega⟩
    let z : Fin a := ⟨2,by omega⟩
    apply (triangleFree_iff F).mpr tri x y z
    all_goals
      apply full
      intro h
      have := congrArg Fin.val h
      simp [x,y,z] at this
  obtain ⟨x,y,ne,noEdge⟩ := pair
  refine ⟨{x,y},?_,by simp [ne]⟩
  intro u hu v hv uv adj
  simp only [Finset.mem_coe,mem_insert,mem_singleton] at hu hv
  grind [SimpleGraph.adj_comm]

/-- At least three discarded vertices are needed if both surviving parts have
at least three vertices. -/
theorem at_least_three_discarded {n a b : ℕ} (G : SimpleGraph (Fin n))
    (hG : G.CliqueFree 4) (failure : n - Erdos151.H n < G.cliqueTransversalNumber)
    (small : ∀ m < n, ∀ F : SimpleGraph (Fin m), F.CliqueFree 4 →
      F.cliqueTransversalNumber ≤ m - Erdos151.H m)
    (e : Fin a ↪ Fin n) (f : Fin b ↪ Fin n) (sa : a < n) (sb : b < n)
    (disj : Disjoint (univ.map e) (univ.map f)) (cut : Split G (univ.map e) (univ.map f))
    (ha : 3 ≤ a) (hb : 3 ≤ b) : a + b + 3 ≤ n := by
  have bound := smallest_failure G hG failure small e f sa sb disj cut
  have lower := le_min (H_two_le ha) (H_two_le hb)
  omega

/- The following edge-coloring implication is from the accepted Left to Solve
reduction Erdos151.erdos_151.variants.cliqueFree_four.R1 (Apache-2.0). -/
theorem transversal_of_edge_coloring {n : ℕ} (G : SimpleGraph (Fin n))
    (c : Fin n → Fin n → Bool) (hs : ∀ x y, c x y = c y x)
    (hc : ∀ x y z, G.Adj x y → G.Adj x z → G.Adj y z →
      ∀ b, ¬ (c x y = b ∧ c x z = b ∧ c y z = b)) :
    cliqueTransversalNumber G ≤ n - Erdos151.H n := by
  let F : SimpleGraph (Fin n) := {
    Adj := fun x y => G.Adj x y ∧ (c x y = true ∨ ¬ ∃ w, G.Adj x w ∧ G.Adj y w)
    symm := ⟨fun _ _ h => ⟨h.1.symm,h.2.elim (fun h => Or.inl ((hs _ _).trans h))
      (fun h => Or.inr (fun ⟨w,hw,hw'⟩ => h ⟨w,hw',hw⟩))⟩⟩
    loopless := ⟨fun _ h => G.irrefl h.1⟩ }
  have hF : F.CliqueFree 3 := by
    intro t h
    obtain ⟨x,y,z,hxy,hxz,hyz,-⟩ := is3Clique_iff.mp h
    exact hc x y z hxy.1 hxz.1 hyz.1 true
      ⟨hxy.2.resolve_right (fun h => h ⟨z,hxz.1,hyz.1⟩),
        hxz.2.resolve_right (fun h => h ⟨y,hxy.1,hyz.1.symm⟩),
        hyz.2.resolve_right (fun h => h ⟨x,hxy.1.symm,hxz.1.symm⟩)⟩
  obtain ⟨I,hI⟩ := attained F hF
  have hhit : G.IsCliqueTransversal Iᶜ := by
    intro t ht
    by_contra! h
    have hIn {x : Fin n} (hx : x ∈ t) : x ∈ I := by simpa using h x hx
    have hNo {x y : Fin n} (hx : x ∈ t) (hy : y ∈ t) (hxy : G.Adj x y) :
        c x y = false := by
      cases hb : c x y
      · rfl
      · exact (hI.isIndepSet (hIn hx) (hIn hy) hxy.ne ⟨hxy,Or.inl hb⟩).elim
    have hNotThree : t.card < 3 := by
      by_contra! hLarge
      obtain ⟨u,hu,huC⟩ := exists_subset_card_eq hLarge
      have hClique : G.IsNClique 3 u :=
        ⟨fun _ hx _ hy hxy => ht.1.1 (hu hx) (hu hy) hxy,huC⟩
      obtain ⟨x,y,z,hxy,hxz,hyz,rfl⟩ := is3Clique_iff.mp hClique
      have hx : x ∈ t := hu (by simp)
      have hy : y ∈ t := hu (by simp)
      have hz : z ∈ t := hu (by simp)
      exact hc x y z hxy hxz hyz false ⟨hNo hx hy hxy,hNo hx hz hxz,hNo hy hz hyz⟩
    have hTwo : t.card = 2 := by have := ht.2; omega
    obtain ⟨x,y,hxy,htxy⟩ := card_eq_two.mp hTwo
    have hx : x ∈ t := by simp [htxy]
    have hy : y ∈ t := by simp [htxy]
    have hAdj := ht.1.1 hx hy hxy
    have hN : ¬ ∃ w, G.Adj x w ∧ G.Adj y w := by
      rintro ⟨w,hwx,hwy⟩
      have hSub : G.IsClique (↑(insert w t) : Set (Fin n)) := by
        rw [coe_insert]
        apply ht.1.1.insert
        intro u hu _
        have : u = x ∨ u = y := by simpa [htxy] using hu
        exact this.elim (fun h => h ▸ hwx.symm) (fun h => h ▸ hwy.symm)
      have hwMem : w ∈ t := ht.1.2 hSub (subset_insert _ _) (mem_insert_self _ _)
      have : w = x ∨ w = y := by simpa [htxy] using hwMem
      exact this.elim hwx.ne.symm hwy.ne.symm
    exact hI.isIndepSet (hIn hx) (hIn hy) hxy ⟨hAdj,Or.inr hN⟩
  apply csInf_le'
  exact ⟨Iᶜ,hhit,by rw [card_compl,Fintype.card_fin,hI.card_eq]⟩

/-- A partition into two triangle-free parts gives the exact bound. -/
theorem vertex_partition {n : ℕ} (G : SimpleGraph (Fin n)) (p : Fin n → Prop)
    (mixed : ∀ x y z, G.Adj x y → G.Adj x z → G.Adj y z →
      ¬((p x ∧ p y ∧ p z) ∨ (¬p x ∧ ¬p y ∧ ¬p z))) :
    G.cliqueTransversalNumber ≤ n - Erdos151.H n := by
  classical
  let c (x y : Fin n) := decide (p x ↔ p y)
  apply transversal_of_edge_coloring G c
  · intro x y
    simp only [c,iff_comm]
  · intro x y z xy xz yz b h
    have forbid := mixed x y z xy xz yz
    rcases h with ⟨h₁,h₂,h₃⟩
    cases b <;> simp only [c,decide_eq_true_eq,decide_eq_false_iff_not] at h₁ h₂ h₃ <;> tauto

/-- If one closed neighborhood meets the graph in a way that every triangle
contains a neighbor of v, color by membership in its open neighborhood. -/
theorem neighborhood_hits_triangles {n : ℕ} (G : SimpleGraph (Fin n)) (hG : G.CliqueFree 4)
    (v : Fin n) (hit : ∀ x y z, G.Adj x y → G.Adj x z → G.Adj y z →
      G.Adj v x ∨ G.Adj v y ∨ G.Adj v z) :
    G.cliqueTransversalNumber ≤ n - Erdos151.H n := by
  classical
  apply vertex_partition G (G.Adj v)
  intro x y z xy xz yz bad
  rcases bad with ⟨vx,vy,vz⟩ | ⟨nx,ny,nz⟩
  · have tri := is3Clique_triple_iff.mpr ⟨xy,xz,yz⟩
    apply hG _ (tri.insert (a := v) ?_)
    intro w hw
    simp only [mem_insert,mem_singleton] at hw
    rcases hw with rfl | rfl | rfl <;> assumption
  · exact (hit x y z xy xz yz).elim nx (fun h => h.elim ny nz)

/-- In particular, starting with ANY triangle-free graph and adjoining up to
three arbitrary vertices cannot yield a K4-free counterexample to Erdős 151. -/
theorem triangle_deletion_three {n : ℕ} (G : SimpleGraph (Fin n)) (hG : G.CliqueFree 4)
    (D : Finset (Fin n)) (size : D.card ≤ 3)
    (hit : ∀ x y z, G.Adj x y → G.Adj x z → G.Adj y z → x ∈ D ∨ y ∈ D ∨ z ∈ D) :
    G.cliqueTransversalNumber ≤ n - Erdos151.H n := by
  classical
  by_cases inside : ∃ a ∈ D, ∃ b ∈ D, ∃ c ∈ D, G.Adj a b ∧ G.Adj a c ∧ G.Adj b c
  · obtain ⟨a,ha,b,hb,c,hc,ab,ac,bc⟩ := inside
    have eq : ({a,b,c} : Finset _) = D := eq_of_subset_of_card_le
      (by
        intro w hw
        simp only [mem_insert,mem_singleton] at hw
        rcases hw with rfl | rfl | rfl <;> assumption)
      (by simpa [ab.ne,ac.ne,bc.ne] using size)
    have dominant (x : Fin n) (hx : x ∈ D) : x = a ∨ G.Adj a x := by
      rw [←eq] at hx
      simp only [mem_insert,mem_singleton] at hx
      rcases hx with rfl | rfl | rfl <;> tauto
    apply neighborhood_hits_triangles G hG a
    intro x y z xy xz yz
    rcases hit x y z xy xz yz with hx | hy | hz
    · rcases dominant x hx with rfl | ax
      · exact Or.inr (Or.inl xy)
      · exact Or.inl ax
    · rcases dominant y hy with rfl | ay
      · exact Or.inr (Or.inr yz)
      · exact Or.inr (Or.inl ay)
    · rcases dominant z hz with rfl | az
      · exact Or.inl xz.symm
      · exact Or.inr (Or.inr az)
  · apply vertex_partition G (· ∈ D)
    intro x y z xy xz yz bad
    rcases bad with ⟨hx,hy,hz⟩ | ⟨nx,ny,nz⟩
    · exact inside ⟨x,hx,y,hy,z,hz,xy,xz,yz⟩
    · exact (hit x y z xy xz yz).elim nx (fun h => h.elim ny nz)

/-- A partition into two triangle-free vertex sets after deleting a single vertex suffices. -/
theorem vertex_partition_after_one {n : ℕ} (G : SimpleGraph (Fin n)) (hG : G.CliqueFree 4)
    (r : Fin n) (p : Fin n → Prop)
    (mixed : ∀ x y z, x ≠ r → y ≠ r → z ≠ r → G.Adj x y → G.Adj x z → G.Adj y z →
      ¬((p x ∧ p y ∧ p z) ∨ (¬p x ∧ ¬p y ∧ ¬p z))) :
    G.cliqueTransversalNumber ≤ n - Erdos151.H n := by
  classical
  let red (x y : Fin n) := x ≠ r ∧ y ≠ r ∧ ((p x ↔ p y) ∨ (G.Adj r x ∧ G.Adj r y))
  apply transversal_of_edge_coloring G (fun x y => decide (red x y))
  · intro x y
    congr 1
    apply propext
    dsimp [red]
    tauto
  · rintro x y z xy xz yz b ⟨cxy,cxz,cyz⟩
    have common : ¬ (G.Adj r x ∧ G.Adj r y ∧ G.Adj r z) := by
      rintro ⟨rx,ry,rz⟩
      apply hG _ ((is3Clique_triple_iff.mpr ⟨xy,xz,yz⟩).insert (a := r) ?_)
      intro w hw
      simp only [mem_insert,mem_singleton] at hw
      rcases hw with rfl | rfl | rfl <;> assumption
    have partition := mixed x y z
    have nyx := xy.symm
    have nzx := xz.symm
    have nzy := yz.symm
    cases b <;> simp only [red, decide_eq_true_eq, decide_eq_false_iff_not] at cxy cxz cyz
    all_goals
      by_cases hx : x = r
      · subst x; grind [SimpleGraph.irrefl]
      by_cases hy : y = r
      · subst y; grind [SimpleGraph.irrefl]
      by_cases hz : z = r
      · subst z; grind [SimpleGraph.irrefl]
      have hp := partition hx hy hz xy xz yz
      by_cases px : p x <;> by_cases py : p y <;> by_cases pz : p z <;>
        simp [hx,hy,hz,px,py,pz] at cxy cxz cyz hp <;> tauto

/-- Adjoining at most four arbitrary vertices to a triangle-free graph preserves
the exact Erdős 151 bound provided the resulting graph is K₄-free. -/
theorem triangle_deletion_four {n : ℕ} (G : SimpleGraph (Fin n)) (hG : G.CliqueFree 4)
    (D : Finset (Fin n)) (size : D.card ≤ 4)
    (hit : ∀ x y z, G.Adj x y → G.Adj x z → G.Adj y z → x ∈ D ∨ y ∈ D ∨ z ∈ D) :
    G.cliqueTransversalNumber ≤ n - Erdos151.H n := by
  classical
  by_cases small : D.card ≤ 3
  · exact triangle_deletion_three G hG D small hit
  by_cases inside : ∃ a ∈ D, ∃ b ∈ D, ∃ c ∈ D, G.Adj a b ∧ G.Adj a c ∧ G.Adj b c
  · obtain ⟨a,ha,b,hb,c,hc,ab,ac,bc⟩ := inside
    let tri : Finset (Fin n) := {a,b,c}
    have sub : tri ⊆ D := by
      intro w hw
      simp only [tri, mem_insert, mem_singleton] at hw
      rcases hw with rfl | rfl | rfl <;> assumption
    have three : tri.card = 3 := by simp [tri,ab.ne,ac.ne,bc.ne]
    have one : (D \ tri).card = 1 := by rw [card_sdiff_of_subset sub,three]; omega
    obtain ⟨r,hr⟩ := card_eq_one.mp one
    have cover (w : Fin n) (hw : w ∈ D) (wr : w ≠ r) : w = a ∨ G.Adj a w := by
      have wt : w ∈ tri := by
        by_contra outside
        have := mem_sdiff.mpr ⟨hw,outside⟩
        rw [hr,mem_singleton] at this
        exact wr this
      simp only [tri,mem_insert,mem_singleton] at wt
      rcases wt with rfl | rfl | rfl <;> tauto
    apply vertex_partition_after_one G hG r (G.Adj a)
    intro x y z xr yr zr xy xz yz failure
    rcases failure with ⟨ax,ay,az⟩ | ⟨nx,ny,nz⟩
    · apply hG _ ((is3Clique_triple_iff.mpr ⟨xy,xz,yz⟩).insert (a := a) ?_)
      intro w hw
      simp only [mem_insert,mem_singleton] at hw
      rcases hw with rfl | rfl | rfl <;> assumption
    · rcases hit x y z xy xz yz with hx | hy | hz
      · rcases cover x hx xr with rfl | ax
        · exact ny xy
        · exact nx ax
      · rcases cover y hy yr with rfl | ay
        · exact nz yz
        · exact ny ay
      · rcases cover z hz zr with rfl | az
        · exact nx xz.symm
        · exact nz az
  · apply vertex_partition G (· ∈ D)
    intro x y z xy xz yz bad
    rcases bad with ⟨hx,hy,hz⟩ | ⟨nx,ny,nz⟩
    · exact inside ⟨x,hx,y,hy,z,hz,xy,xz,yz⟩
    · exact (hit x y z xy xz yz).elim nx (fun h => h.elim ny nz)

end Erdos151Separator
