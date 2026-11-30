import PrivateExchange
import MaskCounting

/-! Incidence masks of a maximum independent set in a K4-free graph. -/

namespace Erdos151GraphMask

open Finset SimpleGraph
open scoped Classical

variable {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V)

local notation "Free" => Erdos151Separator.Free
local notation "hood" => Erdos151PrivateExchange.hood
local notation "priv" => Erdos151PrivateExchange.priv

abbrev Anchor (I : Finset V) := ↥I
abbrev Outsider (I : Finset V) := ↥(Iᶜ : Finset V)

noncomputable def graphMask (I : Finset V) (x : Outsider I) : Finset (Anchor I) :=
  Finset.univ.filter (fun i => G.Adj x.val i.val)

@[simp] theorem mem_graphMask {I : Finset V} (x : Outsider I) (i : Anchor I) :
    i ∈ graphMask G I x ↔ G.Adj x.val i.val := by
  simp [graphMask]

private theorem mask_map {I : Finset V} (x : Outsider I) :
    (graphMask G I x).map ⟨Subtype.val, Subtype.val_injective⟩ =
      Erdos151PrivateExchange.mask G I x.val := by
  ext v
  constructor
  · intro h
    obtain ⟨i, hi, rfl⟩ := Finset.mem_map.mp h
    exact Finset.mem_filter.mpr ⟨i.property, (mem_graphMask G x i).mp hi⟩
  · intro h
    obtain ⟨hI, ha⟩ := Finset.mem_filter.mp h
    exact Finset.mem_map.mpr ⟨⟨v, hI⟩, (mem_graphMask G x ⟨v,hI⟩).mpr ha, rfl⟩

private theorem sum_indicator_card {T : Type*} [Fintype T] (p : T → Prop)
    [DecidablePred p] :
    (∑ x : T, if p x then 1 else 0) = (Finset.univ.filter p).card := by
  rw [← Finset.sum_filter]
  simp

private theorem mask_degree {I : Finset V} (hi : G.IsIndepSet I) (i : Anchor I) :
    Erdos151MaskCounting.degree (graphMask G I) i = (hood G i.val).card := by
  classical
  unfold Erdos151MaskCounting.degree
  rw [sum_indicator_card]
  have he : (Finset.univ.filter fun x : Outsider I => i ∈ graphMask G I x).map
      ⟨Subtype.val, Subtype.val_injective⟩ = hood G i.val := by
    ext v
    constructor
    · intro hv
      obtain ⟨x, hx, rfl⟩ := Finset.mem_map.mp hv
      exact (Erdos151PrivateExchange.hood_mem G _ _).mpr
        ((mem_graphMask G x i).mp (Finset.mem_filter.mp hx).2).symm
    · intro hv
      have had := (Erdos151PrivateExchange.hood_mem G _ _).mp hv
      have hI : v ∉ I := fun h => hi i.property h (G.ne_of_adj had) had
      let x : Outsider I := ⟨v, Finset.mem_compl.mpr hI⟩
      exact Finset.mem_map.mpr ⟨x, Finset.mem_filter.mpr
        ⟨Finset.mem_univ _, (mem_graphMask G x i).mpr had.symm⟩, rfl⟩
  rw [← he, Finset.card_map]

private theorem mask_private {I : Finset V} (i : Anchor I) :
    Erdos151MaskCounting.privateCount (graphMask G I) i = (priv G I i.val).card := by
  classical
  unfold Erdos151MaskCounting.privateCount
  rw [sum_indicator_card]
  let f : Outsider I ↪ V := ⟨Subtype.val, Subtype.val_injective⟩
  let g : Anchor I ↪ V := ⟨Subtype.val, Subtype.val_injective⟩
  have he : (Finset.univ.filter fun x : Outsider I => graphMask G I x = {i}).map f =
      priv G I i.val := by
    ext v
    constructor
    · intro hv
      obtain ⟨x, hx, hxv⟩ := Finset.mem_map.mp hv
      change x.val = v at hxv
      subst v
      refine Finset.mem_filter.mpr ⟨x.property, ?_⟩
      rw [← mask_map G x, (Finset.mem_filter.mp hx).2, Finset.map_singleton]
      rfl
    · intro hv
      obtain ⟨hout, hm⟩ := Finset.mem_filter.mp hv
      let x : Outsider I := ⟨v, hout⟩
      refine Finset.mem_map.mpr ⟨x, Finset.mem_filter.mpr ⟨Finset.mem_univ _, ?_⟩, rfl⟩
      apply Finset.map_injective (f := g)
      rw [Finset.map_singleton, mask_map G x]
      exact hm
  rw [← he, Finset.card_map]

noncomputable def commonHood (i j : V) : Finset V := (hood G i).filter (G.Adj j)

@[simp] theorem mem_commonHood {i j x : V} :
    x ∈ commonHood G i j ↔ G.Adj i x ∧ G.Adj j x := by simp [commonHood]

private theorem mask_common {I : Finset V} (hi : G.IsIndepSet I) (i j : Anchor I) :
    Erdos151MaskCounting.common (graphMask G I) i j = (commonHood G i.val j.val).card := by
  classical
  unfold Erdos151MaskCounting.common
  rw [sum_indicator_card]
  have he : (Finset.univ.filter fun x : Outsider I =>
      i ∈ graphMask G I x ∧ j ∈ graphMask G I x).map
      ⟨Subtype.val, Subtype.val_injective⟩ = commonHood G i.val j.val := by
    ext v
    constructor
    · intro hv
      obtain ⟨x, hx, rfl⟩ := Finset.mem_map.mp hv
      obtain ⟨hix,hjx⟩ := (Finset.mem_filter.mp hx).2
      exact (mem_commonHood G).mpr
        ⟨((mem_graphMask G x i).mp hix).symm, ((mem_graphMask G x j).mp hjx).symm⟩
    · intro hv
      obtain ⟨hix,hjx⟩ := (mem_commonHood G).mp hv
      have hI : v ∉ I := fun h => hi i.property h (G.ne_of_adj hix) hix
      let x : Outsider I := ⟨v, Finset.mem_compl.mpr hI⟩
      exact Finset.mem_map.mpr ⟨x, Finset.mem_filter.mpr ⟨Finset.mem_univ _,
        (mem_graphMask G x i).mpr hix.symm, (mem_graphMask G x j).mpr hjx.symm⟩, rfl⟩
  rw [← he, Finset.card_map]

private theorem mask_nonempty {I : Finset V} (hi : G.IsIndepSet I)
    (maximum : I.card = G.indepNum) (x : Outsider I) : (graphMask G I x).Nonempty := by
  classical
  by_contra hn
  have nx (i : V) (h : i ∈ I) : ¬ G.Adj x.val i := by
    intro hA
    exact hn ⟨⟨i,h⟩, (mem_graphMask G x ⟨i,h⟩).mpr hA⟩
  have new : G.IsIndepSet (insert x.val I : Finset V) := by
    intro v hv w hw ne e
    simp only [Finset.mem_coe, Finset.mem_insert] at hv hw
    rcases hv with rfl | hv <;> rcases hw with rfl | hw
    · exact ne rfl
    · exact nx w hw e
    · exact nx v hv e.symm
    · exact hi hv hw ne e
  have hf := new.card_le_indepNum
  have hout := Finset.mem_compl.mp x.property
  rw [Finset.card_insert_of_notMem hout, ← maximum] at hf
  omega

private theorem common_positive {I : Finset V} (hi : G.IsIndepSet I)
    (cap : ∀ S, Free G S → S.card ≤ k) {i j : Anchor I} (ne : i ≠ j)
    (full : Erdos151MaskCounting.degree (graphMask G I) i = k) :
    1 ≤ Erdos151MaskCounting.common (graphMask G I) i j := by
  rw [mask_common G hi]
  by_contra! h
  have hzero : (commonHood G i.val j.val).card = 0 := by omega
  have hnone : commonHood G i.val j.val = ∅ := Finset.card_eq_zero.mp hzero
  have hne : i.val ≠ j.val := fun h => ne (Subtype.ext h)
  have nb : ¬ Free G (insert j.val (hood G i.val)) :=
    Erdos151PrivateExchange.blocked_of_full G (hi i.property j.property hne) cap
      ((mask_degree G hi i).symm.trans full)
  obtain ⟨hix,hjx,_⟩ := Erdos151PrivateExchange.singleton_obstruction G
    (x := i.val) (fun z hz hzz => by
      have hm : z ∈ commonHood G i.val j.val := (mem_commonHood G).mpr ⟨hz,hzz⟩
      simp [hnone] at hm) nb
  exact G.irrefl hix

private theorem common_two {I : Finset V} (hi : G.IsIndepSet I)
    (maximum : I.card = G.indepNum) (hG : G.CliqueFree 4)
    (cap : ∀ S, Free G S → S.card ≤ k) {i j : Anchor I} (ne : i ≠ j)
    (gi : Erdos151MaskCounting.Good (graphMask G I) k i)
    (gj : Erdos151MaskCounting.Good (graphMask G I) k j)
    (hu : Erdos151MaskCounting.Untouched (graphMask G I) i) :
    2 ≤ Erdos151MaskCounting.common (graphMask G I) i j := by
  classical
  rw [mask_common G hi]
  by_contra! h
  have hp := common_positive G hi cap ne gi.2
  rw [mask_common G hi] at hp
  have hone : (commonHood G i.val j.val).card = 1 := by omega
  obtain ⟨x, hx⟩ := Finset.card_eq_one.mp hone
  have hxmem : x ∈ commonHood G i.val j.val := by simp [hx]
  have hix := ((mem_commonHood G).mp hxmem).1
  have hjx := ((mem_commonHood G).mp hxmem).2
  have hne : i.val ≠ j.val := fun h => ne (Subtype.ext h)
  have hnon : ¬ G.Adj i.val j.val := hi i.property j.property hne
  have ubi : ∀ z, G.Adj i.val z → G.Adj j.val z → z = x := by
    intro z iz jz
    have hm : z ∈ commonHood G i.val j.val := (mem_commonHood G).mpr ⟨iz,jz⟩
    simpa [hx] using hm
  have blocki := Erdos151PrivateExchange.blocked_of_full G hnon cap
    ((mask_degree G hi i).symm.trans gi.2)
  have blockj := Erdos151PrivateExchange.blocked_of_full G
    (fun a => hnon a.symm) cap ((mask_degree G hi j).symm.trans gj.2)
  have barej := (Erdos151PrivateExchange.singleton_obstruction G ubi blocki).2.2
  have barei := (Erdos151PrivateExchange.singleton_obstruction G
    (fun z jz iz => ubi z iz jz) blockj).2.2
  have xout : x ∉ I := fun h => hi i.property h (G.ne_of_adj hix) hix
  let xx : Outsider I := ⟨x, Finset.mem_compl.mpr xout⟩
  have mass : (graphMask G I xx).card ≤ 2 := hu xx ((mem_graphMask G xx i).mpr hix.symm)
  have pm : Erdos151PrivateExchange.mask G I x = {i.val,j.val} := by
    symm
    apply Finset.eq_of_subset_of_card_le
    · intro y hy
      simp only [Finset.mem_insert, Finset.mem_singleton] at hy
      rcases hy with rfl | rfl
      · exact Finset.mem_filter.mpr ⟨i.property,hix.symm⟩
      · exact Finset.mem_filter.mpr ⟨j.property,hjx.symm⟩
    · have hm := congrArg Finset.card (mask_map G xx)
      rw [Finset.card_map] at hm
      change (graphMask G I xx).card =
        (Erdos151PrivateExchange.mask G I x).card at hm
      rw [← hm]
      simpa [hne] using mass
  exact Erdos151PrivateExchange.two_private_pairs G hi maximum hG i.property j.property hne
    ((mask_private G i).symm.trans gi.1) ((mask_private G j).symm.trans gj.1)
    pm barei barej

/-- A bound from a maximum independent set and an upper cap on ambient free sets. -/
theorem graph_bound (k : ℕ) (hG : G.CliqueFree 4)
    (cap : ∀ S, Free G S → S.card ≤ k) :
    2 * Fintype.card V +
      min (2 * G.indepNum - k) ((G.indepNum + 2) / 3) ≤ G.indepNum * (k + 4) := by
  classical
  obtain ⟨I, hI⟩ := G.exists_isNIndepSet_indepNum
  have hi := hI.1
  have maximum := hI.2
  have b := Erdos151MaskCounting.bound (graphMask G I) k
    (mask_nonempty G hi maximum)
    (fun i => by
      rw [mask_private G i]
      exact Erdos151PrivateExchange.private_cap G hi maximum hG i.property)
    (fun i => by
      rw [mask_degree G hi i]
      exact cap _ (Erdos151PrivateExchange.hood_free G i.val))
    (fun i j gi _ hne => common_positive G hi cap hne gi.2)
    (fun i j gi hu gj hne => common_two G hi maximum hG cap hne gi gj hu)
  have ic : Fintype.card (Anchor I) = I.card := by simp
  have xc : Fintype.card (Outsider I) = Fintype.card V - I.card := by
    simp [Finset.card_compl]
  rw [ic, xc, maximum] at b
  have sum : G.indepNum + (Fintype.card V - G.indepNum) = Fintype.card V := by
    rw [← maximum]
    exact Nat.add_sub_of_le (Finset.card_le_univ _)
  rwa [sum] at b

/-- At order at least 67 under free cap 13, the ordinary independence number is at least nine. -/
theorem indep_ge_nine (horder : 67 ≤ Fintype.card V) (hG : G.CliqueFree 4)
    (cap : ∀ S, Free G S → S.card ≤ 13) : 9 ≤ G.indepNum := by
  have b := graph_bound G 13 hG cap
  norm_num at b
  by_contra! h
  have he : G.indepNum = 8 := by omega
  rw [he] at b
  norm_num at b
  omega

end Erdos151GraphMask

#print axioms Erdos151GraphMask.graph_bound
#print axioms Erdos151GraphMask.indep_ge_nine
