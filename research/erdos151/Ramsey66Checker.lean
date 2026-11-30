import FormalConjectures.ErdosProblems.«151»

/-! A kernel-replayable certificate for independent-set upper bounds in the
66-vertex Ramsey graph. Each command either checks a size bound, branches on
one vertex, or uses a vertex with at most two neighbors in the current set. -/

namespace Ramsey66
open Finset SimpleGraph

abbrev Vertex := Fin 66
abbrev State := Nat × Nat

def rows : Array Nat := #[
  48710969033184576800,
  20752587246704525432,
  20968762450877890624,
  36972301451546071554,
  14051231147707871874,
  612507179227820035,
  46164184818312806406,
  624076209300701200,
  108157996990775297,
  594491647815992344,
  18487294685047947777,
  19816975530650243072,
  458153296676920,
  36900243693250805808,
  1158568615671501572,
  162154063897690368,
  180163924912504833,
  18821106550796485120,
  4630404207467317441,
  41235004369844305936,
  12006719756167290888,
  6070994684472197254,
  13233996832507168,
  20177261044907225088,
  2882303865672296512,
  4979209281735426,
  23500355222288474376,
  18469267367541145888,
  874331663587453964,
  514046184478741506,
  297873239181362232,
  9223443780089889952,
  1226808823567647425,
  576928595574890502,
  216634302396383234,
  1154057987867017276,
  1154118873021551620,
  594479863465980162,
  36028954460588061,
  2305913438324528192,
  20757108405735260992,
  13835058074073270916,
  54547634008660935168,
  9227963640438065792,
  41579493455337473056,
  18448437347421262017,
  59954179457965621504,
  64610892084171509760,
  63716927553845334144,
  48458767181124337664,
  53322654879825545216,
  3909353174980370632,
  4755811102275822600,
  1171076642556215488,
  9342999039532892672,
  5783325883864516064,
  594497163057301788,
  37476704316948580372,
  3663574693707777,
  14051230983718961824,
  47573776495822848,
  4228171982962695,
  618495081902768144,
  596320133472845905,
  528865302809606,
  146318609378451529
]

def row (v : Vertex) : Nat := rows[v.val]?.getD 0
def edge (v w : Vertex) : Bool := (row v).testBit w.val

private theorem edge_symm : ∀ v w : Vertex, edge v w = edge w v := by decide +kernel
private theorem edge_loopless : ∀ v : Vertex, edge v v = false := by decide +kernel
private theorem edge_disjoint : ∀ v w : Vertex, edge v w = true →
    row v &&& row w = 0 := by decide +kernel

def graph : SimpleGraph Vertex where
  Adj v w := edge v w = true
  symm := ⟨fun v w h => (edge_symm w v).trans h⟩
  loopless := ⟨fun v h => by rw [edge_loopless v] at h; cases h⟩

theorem graph_triangleFree : graph.CliqueFree 3 := by
  intro s hs
  obtain ⟨a, b, c, ab, ac, bc, _⟩ := is3Clique_iff.mp hs
  have h := congrArg (fun m : Nat => m.testBit c.val) (edge_disjoint a b ab)
  change edge a c = true at ac
  change edge b c = true at bc
  rw [Nat.testBit_and, Nat.zero_testBit] at h
  change (edge a c && edge b c) = false at h
  simp [ac, bc] at h

def fullMask : Nat := 2^66-1
def maskSet (m : Nat) : Finset Vertex := univ.filter fun v => m.testBit v.val

def vertexMask (v : Vertex) : Nat := 2 ^ v.val
def subtractMask (m exc : Nat) : Nat := m &&& (fullMask ^^^ exc)
def close (m : Nat) (v : Vertex) : Nat := subtractMask m (vertexMask v ||| row v)

@[simp] private theorem mem_maskSet {m : Nat} {v : Vertex} :
    v ∈ maskSet m ↔ m.testBit v.val = true := by simp [maskSet]

private theorem fullMask_bit (v : Vertex) : fullMask.testBit v.val = true := by
  unfold fullMask
  rw [Nat.testBit_two_pow_sub_one]
  exact decide_eq_true v.isLt

private theorem mem_subtractMask {m u : Nat} {v : Vertex} :
    v ∈ maskSet (subtractMask m u) ↔ v ∈ maskSet m ∧ u.testBit v.val = false := by
  simp only [mem_maskSet, subtractMask, Nat.testBit_and, Nat.testBit_xor, fullMask_bit]
  cases m.testBit v.val <;> cases u.testBit v.val <;> decide

@[simp] private theorem vertexMask_test {v w : Vertex} :
    (vertexMask v).testBit w.val = decide (v = w) := by
  simp [vertexMask, Nat.testBit_two_pow, Fin.ext_iff]

private theorem mem_close {m : Nat} {v w : Vertex} :
    w ∈ maskSet (close m v) ↔ w ∈ maskSet m ∧ w ≠ v ∧ ¬graph.Adj v w := by
  rw [close, mem_subtractMask, Nat.testBit_or, vertexMask_test, Bool.or_eq_false_iff]
  change (_ ∧ (decide (v = w) = false ∧ edge v w = false)) ↔ _
  simp only [decide_eq_false_iff_not]
  change (_ ∧ (v ≠ w ∧ edge v w = false)) ↔ _ ∧ (w ≠ v ∧ ¬edge v w = true)
  rw [ne_comm (a := v) (b := w)]
  cases edge v w <;> simp

private theorem mem_openBranch {m : Nat} {v w : Vertex} :
    w ∈ maskSet (subtractMask m (vertexMask v)) ↔ w ∈ maskSet m ∧ w ≠ v := by
  rw [mem_subtractMask, vertexMask_test, decide_eq_false_iff_not]
  exact and_congr_right (fun _ => ⟨fun h e => h e.symm, fun h e => h e.symm⟩)

def Refuted (p : State) : Prop :=
  ∀ s : Finset Vertex, s ⊆ maskSet p.1 → graph.IsIndepSet s → s.card < p.2

def RefutedList (ps : List State) : Prop := ∀ p ∈ ps, Refuted p

private theorem independent_erase {s : Finset Vertex} (ind : graph.IsIndepSet s)
    (v : Vertex) : graph.IsIndepSet (s.erase v) := ind.mono (by
  intro x hx
  exact mem_of_mem_erase hx)

private theorem branch_in {m k : Nat} {s : Finset Vertex} (sub : s ⊆ maskSet m)
    (ind : graph.IsIndepSet s) {v : Vertex} (vin : v ∈ s)
    (stop : Refuted (close m v, k - 1)) (size : k ≤ s.card) : False := by
  have included : s.erase v ⊆ maskSet (close m v) := by
    intro w hw
    obtain ⟨ne, h⟩ := mem_erase.mp hw
    exact mem_close.mpr ⟨sub h, ne, ind vin h ne.symm⟩
  have card := stop _ included (independent_erase ind v)
  rw [card_erase_of_mem vin] at card
  exact (Nat.not_lt_of_ge (Nat.sub_le_sub_right size 1)) card

private theorem split_sound {m k : Nat} (v : Vertex)
    (inBranch : Refuted (close m v, k - 1))
    (outBranch : Refuted (subtractMask m (vertexMask v), k)) :
    Refuted (m,k) := by
  intro s sub ind
  by_contra! size
  by_cases vin : v ∈ s
  · exact branch_in sub ind vin inBranch size
  · exact (Nat.not_lt_of_ge size) (outBranch s (fun w hw =>
      mem_openBranch.mpr ⟨sub hw, fun e => vin (e ▸ hw)⟩) ind)

def neighbors (m : Nat) (v : Vertex) : Nat := m &&& row v

private theorem neighbors_two {m : Nat} {v x y w : Vertex}
    (h : neighbors m v = vertexMask x ||| vertexMask y)
    (wm : w ∈ maskSet m) (vw : graph.Adj v w) : w = x ∨ w = y := by
  have hb := congrArg (fun z : Nat => z.testBit w.val) h
  simp only [neighbors, Nat.testBit_and, Nat.testBit_or, vertexMask_test] at hb
  rw [mem_maskSet.mp wm] at hb
  change (row v).testBit w.val = true at vw
  rw [vw] at hb
  have both : (decide (x = w) || decide (y = w)) = true := hb.symm
  simp only [Bool.or_eq_true, decide_eq_true_eq] at both
  exact both.imp Eq.symm Eq.symm

private theorem neighbors_le_one {m : Nat} {v x w : Vertex}
    (h : subtractMask (neighbors m v) (vertexMask x) = 0)
    (wm : w ∈ maskSet m) (vw : graph.Adj v w) : w = x := by
  by_contra ne
  have wmn : w ∈ maskSet (neighbors m v) := by
    simp only [neighbors, mem_maskSet, Nat.testBit_and, Bool.and_eq_true]
    exact ⟨mem_maskSet.mp wm, vw⟩
  have keep : w ∈ maskSet (subtractMask (neighbors m v) (vertexMask x)) :=
    mem_subtractMask.mpr ⟨wmn, by simp only [vertexMask_test, decide_eq_false_iff_not]; exact fun e => ne e.symm⟩
  rw [h, mem_maskSet, Nat.zero_testBit] at keep
  contradiction

private theorem remove_exception {m k : Nat} {s : Finset Vertex} {v j : Vertex}
    (sub : s ⊆ maskSet m) (ind : graph.IsIndepSet s) (vin : v ∉ s)
    (exception : ∀ w ∈ s, graph.Adj v w → w = j)
    (stop : Refuted (close m v, k - 1)) (size : k ≤ s.card) : False := by
  have hsub : s.erase j ⊆ maskSet (close m v) := by
    intro w hw
    obtain ⟨ne, h⟩ := mem_erase.mp hw
    exact mem_close.mpr ⟨sub h, fun e => vin (e ▸ h), fun a => ne (exception w h a)⟩
  have card := stop _ hsub (independent_erase ind j)
  by_cases hj : j ∈ s
  · rw [card_erase_of_mem hj] at card
    exact (Nat.not_lt_of_ge (Nat.sub_le_sub_right size 1)) card
  · rw [erase_eq_of_notMem hj] at card
    exact (Nat.not_lt_of_ge ((Nat.sub_le k 1).trans size)) card

private theorem single_sound {m k : Nat} (v x : Vertex)
    (h : subtractMask (neighbors m v) (vertexMask x) = 0)
    (inBranch : Refuted (close m v, k - 1)) : Refuted (m,k) := by
  intro s sub ind
  by_contra! size
  by_cases vin : v ∈ s
  · exact branch_in sub ind vin inBranch size
  · exact remove_exception sub ind vin (fun w hw vw => neighbors_le_one h (sub hw) vw)
      inBranch size

private theorem fold_sound {m k : Nat} (v x y : Vertex) (xy : x ≠ y)
    (h : neighbors m v = vertexMask x ||| vertexMask y)
    (inBranch : Refuted (close m v, k - 1))
    (pairBranch : Refuted (close (close m x) y, k - 2)) : Refuted (m,k) := by
  intro s sub ind
  by_contra! size
  by_cases vin : v ∈ s
  · exact branch_in sub ind vin inBranch size
  by_cases xin : x ∈ s
  · by_cases yin : y ∈ s
    · have hsub : (s.erase x).erase y ⊆ maskSet (close (close m x) y) := by
        intro w hw
        obtain ⟨nwy, nwx, ws⟩ := mem_erase.mp hw |>.imp_right mem_erase.mp
        exact mem_close.mpr ⟨mem_close.mpr ⟨sub ws, nwx, ind xin ws nwx.symm⟩,
          nwy, ind yin ws nwy.symm⟩
      have card := pairBranch _ hsub (independent_erase (independent_erase ind x) y)
      rw [card_erase_of_mem (mem_erase.mpr ⟨xy.symm, yin⟩), card_erase_of_mem xin] at card
      omega
    · exact remove_exception sub ind vin (fun w ws vw =>
        (neighbors_two h (sub ws) vw).resolve_right (fun e => yin (e ▸ ws))) inBranch size
  · exact remove_exception sub ind vin (fun w ws vw =>
      (neighbors_two h (sub ws) vw).resolve_left (fun e => xin (e ▸ ws))) inBranch size

/-- Compact instruction format. Zero is a cardinality leaf. Otherwise the
low two bits encode the branch type and the remaining base-66 digits encode
the pivot and up to two neighbors. -/
def step (ps : List State) (op : Nat) : Option (List State) :=
  match ps with
  | [] => none
  | (m,k) :: tail =>
    if op = 0 then
      if (maskSet m).card < k then some tail else none
    else
      let v : Vertex := ⟨op / 4 % 66, Nat.mod_lt _ (by decide)⟩
      let x : Vertex := ⟨op / (4 * 66) % 66, Nat.mod_lt _ (by decide)⟩
      let y : Vertex := ⟨op / (4 * 66 * 66) % 66, Nat.mod_lt _ (by decide)⟩
      let inc := (close m v, k-1)
      match op % 4 with
      | 1 => some (inc :: (subtractMask m (vertexMask v), k) :: tail)
      | 2 => if subtractMask (neighbors m v) (vertexMask x) = 0 then
               some (inc :: tail)
             else none
      | 3 => if x ≠ y ∧ neighbors m v = vertexMask x ||| vertexMask y then
               some (inc :: (close (close m x) y, k-2) :: tail)
             else none
      | _ => none

private theorem cons_sound {p : State} {ps : List State}
    (first : Refuted p) (rest : RefutedList ps) : RefutedList (p :: ps) := by
  intro q hq
  rcases List.mem_cons.mp hq with rfl | hq
  · exact first
  · exact rest q hq

theorem step_sound {ps qs : List State} {op : Nat} (ok : step ps op = some qs)
    (h : RefutedList qs) : RefutedList ps := by
  cases ps with
  | nil => simp [step] at ok
  | cons p tail =>
    rcases p with ⟨m,k⟩
    simp only [step] at ok
    split at ok
    · split at ok
      · rename_i cap
        cases ok
        exact cons_sound (fun s sub _ => (card_le_card sub).trans_lt cap) h
      · contradiction
    · split at ok
      · cases ok
        exact cons_sound (split_sound ⟨op / 4 % 66, Nat.mod_lt _ (by decide)⟩ (h _ (by simp)) (h _ (by simp)))
          (fun q hq => h q (by simp [hq]))
      · split at ok
        · rename_i eq
          cases ok
          exact cons_sound (single_sound _ _ eq (h _ (by simp)))
            (fun q hq => h q (by simp [hq]))
        · contradiction
      · split at ok
        · rename_i eq
          cases ok
          exact cons_sound (fold_sound _ _ _ eq.1 eq.2 (h _ (by simp)) (h _ (by simp)))
            (fun q hq => h q (by simp [hq]))
        · contradiction
      · contradiction

def run (ps : List State) : List Nat → Option (List State)
  | [] => some ps
  | op :: ops =>
    match step ps op with
    | none => none
    | some qs => run qs ops

theorem run_sound {ps qs : List State} {ops : List Nat} (check : run ps ops = some qs)
    (sound : RefutedList qs) : RefutedList ps := by
  induction ops generalizing ps with
  | nil => cases check; exact sound
  | cons op ops ih =>
    unfold run at check
    split at check
    · contradiction
    · rename_i result eq
      exact step_sound eq (ih check)

theorem fullSet : maskSet fullMask = univ := by
  ext v
  simp only [mem_maskSet, fullMask_bit, mem_univ]

end Ramsey66
