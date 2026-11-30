import Separator

/-! Exchanges among a maximum independent set and its private neighbors. -/

namespace Erdos151PrivateExchange
open Finset SimpleGraph
open scoped Classical


variable {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V)
noncomputable def hood (i : V) := univ.filter (G.Adj i)
noncomputable def mask (I : Finset V) (x : V) := I.filter (G.Adj x)
noncomputable def priv (I : Finset V) (i : V) := Iᶜ.filter (fun x => mask G I x = {i})

@[simp] theorem hood_mem (x i : V) : x ∈ hood G i ↔ G.Adj i x := by simp [hood]

private theorem noExtension {K : Finset V} (hK : G.IsBigMaximalClique K)
    (v : V) (ext : ∀ x ∈ K, G.Adj v x) : False := by
  have cl : G.IsClique (↑(insert v K) : Set V) := by
    rw [coe_insert]
    apply hK.1.1.insert
    intro x hx _
    exact ext x hx
  have := hK.1.2 cl (subset_insert _ _) (mem_insert_self _ _)
  exact G.irrefl (ext v this)

theorem hood_free (i : V) : Erdos151Separator.Free G (hood G i) := by
  intro K hK sub
  exact noExtension G hK i fun x hx => (hood_mem G _ _).mp (sub hx)

/-- When all common neighbors are identified with x, the only way for j to
block the open neighborhood of i is a bare edge from j to that common neighbor. -/
theorem singleton_obstruction {i j x : V} (same : ∀ z, G.Adj i z → G.Adj j z → z = x)
    (blocked : ¬ Erdos151Separator.Free G (insert j (hood G i))) :
    G.Adj i x ∧ G.Adj j x ∧ ¬ ∃ t, G.Adj j t ∧ G.Adj x t := by
  classical
  simp only [Erdos151Separator.Free, not_forall, not_not] at blocked
  obtain ⟨K,hK,sub⟩ := blocked
  by_cases hj : j ∈ K
  · have hw : ∃ w ∈ K, w ≠ j := by
      by_contra! h
      have ss : K ⊆ {j} := fun y hy => mem_singleton.mpr (h y hy)
      have := card_le_card ss
      simp at this
      have := hK.2
      omega
    obtain ⟨w,hw,wj⟩ := hw
    have toX (y : V) (hy : y ∈ K) (ny : y ≠ j) : y = x :=
      same y ((hood_mem G _ _).mp ((mem_insert.mp (sub hy)).resolve_left ny))
        (hK.1.1 hj hy ny.symm)
    have eq := toX w hw wj
    subst w
    refine ⟨(hood_mem G _ _).mp ((mem_insert.mp (sub hw)).resolve_left wj),
      hK.1.1 hj hw wj.symm,?_⟩
    rintro ⟨t,jt,xt⟩
    apply noExtension G hK t
    intro u hu
    by_cases uj : u=j
    · exact uj ▸ jt.symm
    · exact toX u hu uj ▸ xt.symm
  · exact (hood_free G i K hK (fun y hy =>
      (mem_insert.mp (sub hy)).resolve_left (fun e => hj (e ▸ hy)))).elim

theorem blocked_of_full {i j : V} (nonadj : ¬G.Adj i j) {k : ℕ}
    (cap : ∀ S, Erdos151Separator.Free G S → S.card ≤ k) (full : (hood G i).card = k) :
    ¬ Erdos151Separator.Free G (insert j (hood G i)) := by
  intro hf
  have hc := cap _ hf
  have hj : j ∉ hood G i := fun h => nonadj ((hood_mem G _ _).mp h)
  simp [hj,full] at hc


theorem private_info {I : Finset V} {u x : V} (h : x ∈ priv G I u) :
    x ∉ I ∧ ∀ v ∈ I, (G.Adj x v ↔ v = u) := by
  have t := mem_filter.mp h
  refine ⟨mem_compl.mp t.1,?_⟩
  intro v hv
  have eq := Finset.ext_iff.mp t.2 v
  simpa [mask,hv] using eq

/-- A group disjoint from a maximum independent set, conflicting with it
only on D, has at most |D| vertices if it is itself independent. -/
theorem replace {I D B : Finset V} (hi : G.IsIndepSet I) (maximum : I.card = G.indepNum)
    (di : D ⊆ I) (hb : G.IsIndepSet B) (disj : Disjoint I B)
    (anti : ∀ b ∈ B, ∀ y ∈ I, y ∉ D → ¬G.Adj b y) : B.card ≤ D.card := by
  let T := I \ D
  have sub : T ⊆ I := sdiff_subset
  have indep : G.IsIndepSet (T ∪ B : Finset V) := by
    intro x hx y hy neq e
    rcases mem_union.mp hx with h | h <;> rcases mem_union.mp hy with l | l
    · exact hi (sub h) (sub l) neq e
    · exact anti y l x (sub h) (mem_sdiff.mp h).2 e.symm
    · exact anti x h y (sub l) (mem_sdiff.mp l).2 e
    · exact hb h l neq e
  have size := indep.card_le_indepNum
  rw [card_union_of_disjoint (disj.mono_left sub),← maximum] at size
  have split : T.card + D.card = I.card := card_sdiff_add_card_eq_card di
  omega

theorem private_clique {I : Finset V} (hi : G.IsIndepSet I) (maximum : I.card = G.indepNum)
    {u : V} (hu : u ∈ I) : G.IsClique (priv G I u : Finset V) := by
  intro x hx y hy ne
  by_contra no
  have px := private_info G hx
  have py := private_info G hy
  have ii : G.IsIndepSet ({x,y} : Finset V) := by
    intro b hb c hc n a
    simp only [Finset.mem_coe,mem_insert,mem_singleton] at hb hc
    grind [SimpleGraph.adj_comm]
  have sz := replace G (D:={u}) hi maximum (singleton_subset_iff.mpr hu) ii
    (disjoint_left.mpr (by intro b hb h; simp only [mem_insert,mem_singleton] at h; grind))
    (by intro b hb c hc n; simp only [mem_insert,mem_singleton] at hb n
        rcases hb with rfl|rfl
        · exact fun a => n ((px.2 c hc).mp a)
        · exact fun a => n ((py.2 c hc).mp a))
  simp [ne] at sz

theorem private_cap {I : Finset V} (hi : G.IsIndepSet I) (maximum : I.card = G.indepNum)
    (hG : G.CliqueFree 4) {u : V} (hu : u ∈ I) : (priv G I u).card ≤ 2 := by
  by_contra! many
  obtain ⟨T,sub,card⟩ := exists_subset_card_eq (show 3 ≤ (priv G I u).card by omega)
  have un : u ∉ T := fun h => (private_info G (sub h)).1 hu
  apply hG (insert u T)
  constructor
  · rw [coe_insert]
    apply (private_clique G hi maximum hu |>.subset (Finset.coe_subset.mpr sub)).insert
    intro v hv _
    exact ((private_info G (sub hv)).2 u hu |>.mpr rfl).symm
  · simp [un,card]

theorem two_private_pairs {I : Finset V} (hi : G.IsIndepSet I) (maximum : I.card = G.indepNum)
    (hG : G.CliqueFree 4) {i j x : V} (ii : i ∈ I) (jj : j ∈ I) (ij : i ≠ j)
    (pi : (priv G I i).card = 2) (pj : (priv G I j).card = 2)
    (xm : mask G I x = {i,j})
    (bareI : ¬∃ t, G.Adj i t ∧ G.Adj x t)
    (bareJ : ¬∃ t, G.Adj j t ∧ G.Adj x t) : False := by
  classical
  have xs (u : V) (uI : u ∈ I) : G.Adj x u ↔ u=i ∨ u=j := by
    have eq := Finset.ext_iff.mp xm u
    simpa [mask,uI] using eq
  have xout : x ∉ I := fun hx => hi hx ii ((xs i ii).2 (Or.inl rfl)).ne ((xs i ii).2 (Or.inl rfl))
  let P := priv G I i ∪ priv G I j
  have dis : Disjoint (priv G I i) (priv G I j) := by
    refine disjoint_left.mpr ?_
    intro t ht ht'
    exact ij ((private_info G ht').2 i ii |>.mp ((private_info G ht).2 i ii |>.mpr rfl))
  have size : P.card = 4 := by simp [P,card_union_of_disjoint dis,pi,pj]
  have missing : ∃ y ∈ P, ∃ z ∈ P, y ≠ z ∧ ¬G.Adj y z := by
    by_contra! e
    exact hG P ⟨fun a ha b hb ne => e a ha b hb ne,size⟩
  obtain ⟨y,hy,z,hz,yz,no⟩ := missing
  have info (t : V) (ht : t ∈ P) :
      t ∉ I ∧ t ≠ x ∧ ¬G.Adj x t ∧ ∀ u ∈ I, u ≠ i → u ≠ j → ¬G.Adj t u := by
    rcases mem_union.mp ht with h|h
    · have ep := private_info G h
      have edge := (ep.2 i ii).2 rfl
      refine ⟨ep.1,?_,fun a => bareI ⟨t,edge.symm,a⟩,?_⟩
      · rintro rfl
        exact ij.symm ((ep.2 j jj).1 ((xs j jj).2 (Or.inr rfl)))
      · intro u hu ui _ e
        exact ui ((ep.2 u hu).mp e)
    · have ep := private_info G h
      have edge := (ep.2 j jj).2 rfl
      refine ⟨ep.1,?_,fun a => bareJ ⟨t,edge.symm,a⟩,?_⟩
      · rintro rfl
        exact ij ((ep.2 i ii).1 ((xs i ii).2 (Or.inl rfl)))
      · intro u hu _ uj e
        exact uj ((ep.2 u hu).mp e)
  have ey := info y hy
  have ez := info z hz
  have ib : G.IsIndepSet ({x,y,z} : Finset V) := by
    intro b hb c hc n e
    simp only [Finset.mem_coe,mem_insert,mem_singleton] at hb hc
    grind [SimpleGraph.adj_comm]
  have D : ({i,j} : Finset V) ⊆ I := by
    intro b hb
    rcases mem_insert.mp hb with e|e
    · exact e ▸ ii
    · exact mem_singleton.mp e ▸ jj
  have disI : Disjoint I ({x,y,z} : Finset V) := by
    refine disjoint_left.mpr ?_
    intro b hb h
    simp only [mem_insert,mem_singleton] at h
    grind
  have ant : ∀ b ∈ ({x,y,z} : Finset V), ∀ u ∈ I, u ∉ ({i,j} : Finset V) → ¬G.Adj b u := by
    intro b hb u iu un e
    simp only [mem_insert,mem_singleton,not_or] at hb un
    rcases hb with rfl|rfl|rfl
    · exact ((xs u iu).mp e).elim un.1 un.2
    · exact ey.2.2.2 u iu un.1 un.2 e
    · exact ez.2.2.2 u iu un.1 un.2 e
  have sz := replace G hi maximum D ib disI ant
  simp [ey.2.1.symm,ez.2.1.symm,yz,ij] at sz

end Erdos151PrivateExchange

#print axioms Erdos151PrivateExchange.two_private_pairs
