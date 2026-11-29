import FixedWitness
import FormalConjectures.ErdosProblems.«151»

/-! The 60-vertex Nagda–Raghavan–Thakurta matrix, also used in the accepted
R313 witness for the R2 branch of Erdős 151, excludes an ambient counterexample
at H(n)=13 even when the additional vertices can make triangles. -/
namespace Erdos151Extension
open SimpleGraph Finset
open scoped Classical

private theorem Tree.misses (t : Tree) (p : Mask) (B : Finset (Fin 60))
    (chk : t.check p = true)
    (stable : ∀ i ∈ B, ∀ j ∈ B, (row i).getLsbD j = false)
    (inside : ∀ i ∈ B, p.getLsbD i = true) :
    ∃ k : Fin 30, ∀ j ∈ B, (witness k).getLsbD j = false := by
  induction t generalizing p with
  | leaf k =>
    have hd := disjointBits_of_and_zero (s := witness k) (t := p)
      (by simpa [Tree.check] using chk)
    refine ⟨k, fun j hj => ?_⟩
    cases h : (witness k).getLsbD j with
    | false => rfl
    | true => exact Bool.noConfusion ((inside j hj).symm.trans (hd j h))
  | branch i take skip iht ihs =>
    have both : take.check (p &&& ~~~(row i)) = true ∧
        skip.check (p &&& ~~~(BitVec.twoPow 60 i)) = true := by
      simpa only [Tree.check, Bool.and_eq_true_iff] using chk
    by_cases hi : i ∈ B
    · apply iht _ both.1
      intro j hj
      rw [BitVec.getLsbD_and, BitVec.getLsbD_not, inside j hj, stable i hi j hj]
      simp [j.isLt]
    · apply ihs _ both.2
      intro j hj
      have ne : (i : Nat) ≠ j := fun h => hi (Fin.ext h ▸ hj)
      simp [inside j hj, j.isLt, Ne.symm ne]

private def vertices (k : Fin 30) := Finset.univ.filter fun j : Fin 60 => (witness k).getLsbD j = true
private theorem vertices_card : ∀ k : Fin 30, (vertices k).card = 12 := by decide

/-- An induced copy of the fixed matrix and any one vertex outside it give an
ambient free 13-set, regardless of the other vertices and edges. -/
theorem ambient_free_thirteen {V : Type*} [DecidableEq V] (G : SimpleGraph V)
    (f : Fin 60 ↪ V) (x : V) (outside : ∀ i, x ≠ f i)
    (matrix : ∀ i j, G.Adj (f i) (f j) ↔ (row i).getLsbD j = true) :
    ∃ S : Finset V, S.card = 13 ∧
      ∀ t : Finset V, G.IsBigMaximalClique t → ¬ t ⊆ S := by
  classical
  let B := Finset.univ.filter fun i : Fin 60 =>
    G.Adj x (f i) ∧ ¬ ∃ z, G.Adj x z ∧ G.Adj (f i) z
  have stable : ∀ i ∈ B, ∀ j ∈ B, (row i).getLsbD j = false := by
    intro i hi j hj
    cases h : (row i).getLsbD j with
    | false => rfl
    | true => exact False.elim ((Finset.mem_filter.mp hi).2.2
        ⟨f j, (Finset.mem_filter.mp hj).2.1, (matrix i j).2 h⟩)
  obtain ⟨k,hk⟩ := certificate.misses _ B verified stable
    (fun j _ => by rw [BitVec.getLsbD_allOnes]; exact decide_eq_true j.isLt)
  let I := (vertices k).map f
  have hx : x ∉ I := by
    intro h
    obtain ⟨i,_,hi⟩ := Finset.mem_map.mp h
    exact outside i hi.symm
  have ind : ∀ u ∈ I, ∀ v ∈ I, ¬ G.Adj u v := by
    rintro u hu v hv huv
    obtain ⟨i,hi,rfl⟩ := Finset.mem_map.mp hu
    obtain ⟨j,hj,rfl⟩ := Finset.mem_map.mp hv
    have dis := disjointBits_of_and_zero ((witness_ok k).1 i (Finset.mem_filter.mp hi).2)
    exact Bool.noConfusion (((matrix i j).1 huv).symm.trans (dis j (Finset.mem_filter.mp hj).2))
  refine ⟨insert x I, by simp [hx,I,vertices_card], ?_⟩
  intro t ht hs
  have two : 1 < t.card := by have := ht.2; omega
  obtain ⟨a,ha,b,hb,hab⟩ := Finset.one_lt_card.mp two
  have hadj := ht.1.1 ha hb hab
  have oneX : a = x ∨ b = x := by
    by_contra! h
    exact ind a ((Finset.mem_insert.mp (hs ha)).resolve_left h.1)
      b ((Finset.mem_insert.mp (hs hb)).resolve_left h.2) hadj
  have pair : ∃ y ∈ I, t = {x,y} ∧ G.Adj x y := by
    have reduce (u v : V) (hu : u ∈ t) (hv : v ∈ t) (hn : u ≠ v)
        (eq : u = x) : ∃ y ∈ I, t = {x,y} ∧ G.Adj x y := by
      subst u
      have hI := (Finset.mem_insert.mp (hs hv)).resolve_left hn.symm
      refine ⟨v,hI,?_,ht.1.1 hu hv hn⟩
      ext w
      constructor
      · intro hw
        by_cases e : w = x
        · simp [e]
        · have hwi := (Finset.mem_insert.mp (hs hw)).resolve_left e
          have ew : w = v := by
            by_contra bad
            exact ind w hwi v hI (ht.1.1 hw hv bad)
          simp [ew]
      · intro hw
        simp only [Finset.mem_insert,Finset.mem_singleton] at hw
        rcases hw with rfl | rfl <;> assumption
    exact oneX.elim (reduce a b ha hb hab) (reduce b a hb ha hab.symm)
  obtain ⟨y,hy,rfl,hxy⟩ := pair
  obtain ⟨i,hi,rfl⟩ := Finset.mem_map.mp hy
  have hnB : i ∉ B := fun h => Bool.noConfusion (((Finset.mem_filter.mp hi).2).symm.trans (hk i h))
  have common : ∃ z, G.Adj x z ∧ G.Adj (f i) z := by
    by_contra h
    exact hnB (Finset.mem_filter.mpr ⟨Finset.mem_univ _,hxy,h⟩)
  obtain ⟨z,hxz,hiz⟩ := common
  have clique : G.IsClique (↑(insert z ({x,f i} : Finset V)) : Set V) := by
    rw [Finset.coe_insert]
    apply ht.1.1.insert
    intro w hw _
    have : w = x ∨ w = f i := by simpa using hw
    exact this.elim (fun h => h ▸ hxz.symm) (fun h => h ▸ hiz.symm)
  have hz := ht.1.2 clique (Finset.subset_insert _ _) (Finset.mem_insert_self _ _)
  have : z = x ∨ z = f i := by simpa using hz
  exact this.elim hxz.ne.symm hiz.ne.symm

/-- The exact Erdős 151 inequality for hosts containing this induced graph and
an outside vertex, throughout the range H(n) ≤ 13. -/
theorem fixed_core_bound {n : ℕ} (G : SimpleGraph (Fin n)) (h : Erdos151.H n ≤ 13)
    (f : Fin 60 ↪ Fin n) (x : Fin n) (outside : ∀ i, x ≠ f i)
    (matrix : ∀ i j, G.Adj (f i) (f j) ↔ (row i).getLsbD j = true) :
    G.cliqueTransversalNumber ≤ n - Erdos151.H n := by
  classical
  obtain ⟨S,card,free⟩ := ambient_free_thirteen G f x outside matrix
  have hit : G.IsCliqueTransversal (Finset.univ \ S) := by
    intro t ht
    by_contra bad
    apply free t ht
    intro u hu
    by_contra absent
    exact bad ⟨u, hu, Finset.mem_sdiff.mpr ⟨Finset.mem_univ _, absent⟩⟩
  have m : (Finset.univ \ S).card ∈
      {k : ℕ | ∃ T : Finset (Fin n), G.IsCliqueTransversal T ∧ T.card = k} :=
    ⟨_,hit,rfl⟩
  have bound : G.cliqueTransversalNumber ≤ (Finset.univ \ S).card := Nat.sInf_le m
  rw [Finset.card_sdiff_of_subset (Finset.subset_univ S), Finset.card_univ, Fintype.card_fin, card] at bound
  omega

#print axioms fixed_core_bound
end Erdos151Extension
