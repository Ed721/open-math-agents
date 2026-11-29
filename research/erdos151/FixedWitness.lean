import Mathlib

/-! The adjacency matrix is from Nagda, Raghavan and Thakurta, arXiv:2603.09172,
file R(3, 13) >= 61.txt. Vertex zero is the low bit of a mask.
Every independent proposed neighborhood misses one of thirty independent
12-sets. Adding a vertex to the unchanged matrix therefore cannot improve
the R(3,13) lower bound. The branch certificate is checked by kernel reduction. -/

namespace Erdos151Extension
abbrev Mask := BitVec 60

def row (i : Fin 60) : Mask := (#[299771004825109056,
  581809086117446816,
  163537579981932800,
  597009662629384832,
  58549269207983392,
  227431783329712722,
  594485047021573281,
  190312268930484554,
  650770148302672532,
  79169669342505,
  158339338685010,
  864691145636222116,
  633357354740040,
  577727467012903440,
  288511988577117472,
  5066858837920320,
  721702458800378880,
  18297110514706688,
  40534870703362560,
  216177730227840000,
  18024294737594369,
  36048589475188738,
  72097178950377476,
  79169824899081,
  158339649798162,
  290482195916193924,
  633358599192648,
  577727469501808656,
  288512010734796928,
  5066868793541184,
  721702478711620608,
  18297150337188128,
  40534950348329472,
  216177889517773824,
  18024613317445633,
  36049226634924034,
  72098453269848068,
  81718463840265,
  163436927680530,
  297282974285103108,
  653747710722120,
  577768247724867600,
  299852566249340928,
  5229981685776960,
  730754428774122496,
  21201401686261888,
  41839853486215680,
  227513420071576576,
  72097178872594447,
  190322164837158914,
  74962504966545540,
  41838616493687081,
  227510950851543058,
  23244225566998689,
  297272779107074140,
  867576285623484560,
  294282165465121056,
  293455265071169700,
  270220925746563073,
  36048589436299594] : Array Mask)[i.val]!
def witness (i : Fin 30) : Mask := (#[144120295329146112,
  293578719615254816,
  581105168876720768,
  180146802632332288,
  72097216319266892,
  803902429694301184,
  5229981685776960,
  163265691636467969,
  83398234009059332,
  158339648718930,
  288652743842267280,
  18377512376140064,
  298363563361435738,
  72101576988435461,
  46161982084764162,
  288250184680509600,
  22523633211548960,
  81366562195465,
  291397008295732352,
  126111786024904707,
  18297115424325792,
  234266654968662017,
  72624961375765076,
  597009044156449920,
  582270572047765536,
  9077573539741770,
  290501986503266310,
  288265719438943520,
  648563426653655061,
  876311110954254336] : Array Mask)[i.val]!

def Independent (s : Mask) : Prop :=
  ∀ i : Fin 60, s.getLsbD i = true → s &&& row i = 0

def Inside (s p : Mask) : Prop :=
  ∀ i : Fin 60, s.getLsbD i = true → p.getLsbD i = true

def DisjointBits (s t : Mask) : Prop :=
  ∀ i : Fin 60, s.getLsbD i = true → t.getLsbD i = false

theorem disjointBits_of_and_zero {s t : Mask} (h : s &&& t = 0) : DisjointBits s t := by
  intro i hi
  have atBit := congrArg (fun m : Mask => m.getLsbD i) h
  simpa [hi] using atBit

instance (s : Mask) : Decidable (Independent s) := by unfold Independent; infer_instance

set_option maxRecDepth 12000 in
set_option maxHeartbeats 4000000 in
theorem witness_ok (i : Fin 30) :
    Independent (witness i) ∧ (witness i).cpop = 12 := by
  revert i
  decide

inductive Tree
  | leaf (i : Fin 30)
  | branch (i : Fin 60) (take skip : Tree)
  deriving Inhabited

def Tree.check : Tree → Mask → Bool
  | .leaf i,p => (witness i &&& p) == 0
  | .branch i take skip,p =>
      take.check (p &&& ~~~(row i)) && skip.check (p &&& ~~~(BitVec.twoPow 60 i))

theorem Tree.sound (t : Tree) (p s : Mask) (checked : t.check p = true)
    (hs : Independent s) (inside : Inside s p) : ∃ i, DisjointBits (witness i) s := by
  induction t generalizing p with
  | leaf i =>
    have h : DisjointBits (witness i) p := disjointBits_of_and_zero (by simpa [Tree.check] using checked)
    refine ⟨i,fun j hj => ?_⟩
    cases mem : s.getLsbD j with
    | false => rfl
    | true => exact Bool.noConfusion ((inside j mem).symm.trans (h j hj))
  | branch i take skip iht ihs =>
    have both : take.check (p &&& ~~~(row i)) = true ∧
        skip.check (p &&& ~~~(BitVec.twoPow 60 i)) = true := by
      simpa only [Tree.check,Bool.and_eq_true_iff] using checked
    obtain ⟨ht,hk⟩ := both
    by_cases hi : s.getLsbD i = true
    · apply iht _ ht
      intro j hj
      have noEdge := disjointBits_of_and_zero (hs i hi) j hj
      rw [BitVec.getLsbD_and,BitVec.getLsbD_not,inside j hj,noEdge]
      simp [j.isLt]
    · apply ihs _ hk
      intro j hj
      have ne : (i : Nat) ≠ j := fun eq => hi (Fin.ext eq ▸ hj)
      simp [inside j hj,j.isLt,Ne.symm ne]

private def subtree0 : Tree :=
  (.branch 19 (.branch 22 (.branch 0 (.branch 49 (.leaf 5) (.leaf 22)) (.branch 43 (.leaf 6) (.leaf 13))) (.branch 36 (.branch 3 (.branch 0 (.branch 29 (.branch 46 (.branch 44 (.leaf 22) (.leaf 6)) (.leaf 18)) (.branch 43 (.leaf 6) (.leaf 5))) (.branch 43 (.leaf 6) (.leaf 28))) (.branch 6 (.leaf 28) (.leaf 4))) (.branch 41 (.branch 5 (.branch 26 (.leaf 25) (.branch 29 (.branch 44 (.branch 0 (.branch 3 (.leaf 23) (.leaf 12)) (.leaf 13)) (.leaf 9)) (.branch 43 (.leaf 6) (.leaf 5)))) (.branch 52 (.branch 26 (.leaf 25) (.leaf 5)) (.leaf 24))) (.branch 55 (.branch 48 (.branch 26 (.branch 16 (.branch 53 (.leaf 24) (.leaf 25)) (.leaf 4)) (.branch 43 (.leaf 6) (.leaf 13))) (.leaf 18)) (.leaf 3))))) (.branch 33 (.branch 15 (.branch 23 (.branch 41 (.branch 30 (.branch 28 (.leaf 10) (.leaf 13)) (.leaf 4)) (.leaf 17)) (.leaf 22)) (.branch 26 (.branch 16 (.branch 41 (.branch 48 (.branch 53 (.leaf 24) (.leaf 25)) (.branch 58 (.branch 5 (.leaf 14) (.leaf 20)) (.leaf 18))) (.branch 55 (.branch 48 (.branch 53 (.leaf 15) (.leaf 12)) (.leaf 18)) (.leaf 3))) (.branch 45 (.branch 55 (.leaf 18) (.leaf 3)) (.leaf 4))) (.branch 40 (.branch 1 (.branch 23 (.branch 58 (.leaf 3) (.leaf 15)) (.branch 47 (.branch 16 (.branch 55 (.leaf 15) (.leaf 3)) (.leaf 8)) (.leaf 6))) (.branch 58 (.branch 22 (.leaf 22) (.leaf 3)) (.leaf 26))) (.branch 43 (.leaf 6) (.branch 53 (.branch 22 (.leaf 13) (.branch 48 (.leaf 28) (.leaf 20))) (.leaf 5)))))) (.branch 36 (.branch 3 (.branch 0 (.branch 21 (.leaf 26) (.branch 49 (.branch 10 (.leaf 10) (.leaf 5)) (.leaf 22))) (.branch 28 (.branch 5 (.branch 21 (.leaf 26) (.branch 47 (.leaf 8) (.leaf 10))) (.leaf 20)) (.branch 43 (.leaf 6) (.leaf 28)))) (.branch 6 (.branch 28 (.leaf 20) (.leaf 28)) (.leaf 4))) (.branch 47 (.branch 16 (.branch 55 (.branch 48 (.branch 26 (.leaf 25) (.leaf 13)) (.leaf 18)) (.leaf 3)) (.leaf 8)) (.branch 52 (.branch 10 (.branch 24 (.leaf 9) (.branch 38 (.branch 23 (.branch 41 (.branch 13 (.branch 55 (.branch 20 (.branch 48 (.leaf 28) (.leaf 10)) (.leaf 12)) (.leaf 14)) (.leaf 4)) (.leaf 17)) (.branch 25 (.branch 48 (.branch 41 (.leaf 28) (.leaf 17)) (.leaf 10)) (.branch 28 (.branch 3 (.branch 21 (.leaf 26) (.leaf 10)) (.leaf 25)) (.leaf 9)))) (.branch 41 (.branch 48 (.branch 54 (.leaf 12) (.leaf 21)) (.branch 58 (.leaf 21) (.leaf 29))) (.leaf 8)))) (.branch 26 (.leaf 25) (.branch 40 (.branch 58 (.branch 22 (.leaf 13) (.leaf 3)) (.leaf 26)) (.leaf 5)))) (.leaf 2))))))

private def subtree1 : Tree :=
  (.branch 18 (.branch 7 (.branch 34 (.leaf 7) (.branch 36 (.leaf 4) (.leaf 14))) (.branch 31 (.branch 29 (.branch 58 (.branch 34 (.branch 50 (.leaf 11) (.leaf 7)) (.leaf 6)) (.leaf 1)) (.leaf 20)) (.branch 36 (.branch 3 (.branch 5 (.branch 43 (.leaf 6) (.branch 46 (.branch 0 (.branch 15 (.leaf 22) (.leaf 26)) (.branch 28 (.branch 21 (.leaf 26) (.leaf 10)) (.leaf 19))) (.leaf 8))) (.branch 29 (.branch 58 (.branch 34 (.leaf 19) (.leaf 6)) (.leaf 1)) (.leaf 20))) (.leaf 4)) (.branch 59 (.branch 34 (.branch 56 (.branch 49 (.leaf 7) (.leaf 1)) (.leaf 19)) (.branch 50 (.branch 43 (.leaf 6) (.branch 53 (.branch 48 (.leaf 19) (.leaf 11)) (.leaf 8))) (.branch 53 (.branch 35 (.branch 20 (.branch 46 (.branch 48 (.leaf 19) (.branch 58 (.leaf 19) (.leaf 10))) (.leaf 17)) (.branch 58 (.branch 43 (.leaf 6) (.leaf 19)) (.leaf 15))) (.branch 48 (.branch 32 (.branch 43 (.leaf 6) (.leaf 19)) (.leaf 4)) (.branch 58 (.branch 43 (.leaf 6) (.leaf 19)) (.leaf 1)))) (.leaf 14)))) (.leaf 2))))) (.branch 23 (.branch 31 (.branch 7 (.leaf 25) (.leaf 20)) (.branch 41 (.branch 25 (.branch 48 (.branch 13 (.leaf 28) (.leaf 4)) (.leaf 10)) (.branch 53 (.branch 48 (.branch 13 (.leaf 2) (.leaf 4)) (.leaf 20)) (.leaf 25))) (.leaf 17))) (.branch 25 (.branch 37 (.leaf 17) (.branch 48 (.branch 49 (.branch 59 (.branch 46 (.branch 54 (.leaf 26) (.leaf 19)) (.leaf 17)) (.leaf 28)) (.leaf 22)) (.leaf 10))) (.branch 28 (.branch 21 (.branch 5 (.branch 2 (.leaf 14) (.leaf 26)) (.leaf 15)) (.branch 26 (.branch 53 (.leaf 6) (.leaf 25)) (.leaf 10))) (.leaf 9)))))

private def subtree2 : Tree :=
  (.branch 7 (.branch 34 (.leaf 7) (.leaf 14)) (.branch 31 (.branch 24 (.branch 6 (.branch 11 (.branch 41 (.branch 16 (.branch 51 (.leaf 24) (.leaf 23)) (.leaf 10)) (.leaf 15)) (.branch 38 (.branch 53 (.branch 45 (.branch 58 (.leaf 3) (.leaf 15)) (.leaf 24)) (.branch 55 (.leaf 23) (.leaf 14))) (.branch 57 (.leaf 1) (.leaf 7)))) (.branch 11 (.branch 41 (.branch 52 (.branch 26 (.leaf 25) (.leaf 5)) (.leaf 24)) (.leaf 15)) (.leaf 9))) (.branch 29 (.branch 58 (.branch 43 (.leaf 6) (.leaf 7)) (.leaf 1)) (.leaf 20))) (.branch 52 (.branch 26 (.leaf 25) (.branch 40 (.branch 58 (.leaf 3) (.leaf 12)) (.leaf 5))) (.leaf 2))))

private def subtree3 : Tree :=
  (.branch 5 (.branch 2 (.branch 0 (.branch 3 (.branch 18 (.leaf 14) (.leaf 23)) (.branch 18 (.leaf 14) (.leaf 12))) (.branch 28 (.branch 26 (.leaf 25) (.branch 47 (.branch 3 (.leaf 29) (.leaf 17)) (.leaf 10))) (.branch 40 (.branch 43 (.leaf 6) (.leaf 21)) (.branch 43 (.leaf 6) (.leaf 7))))) (.branch 41 (.branch 23 (.branch 30 (.branch 28 (.leaf 10) (.leaf 13)) (.leaf 4)) (.branch 34 (.leaf 7) (.leaf 22))) (.branch 43 (.leaf 6) (.branch 46 (.branch 34 (.leaf 7) (.leaf 22)) (.leaf 8))))) (.branch 22 (.branch 0 (.branch 4 (.branch 40 (.branch 47 (.leaf 8) (.leaf 6)) (.leaf 16)) (.leaf 22)) (.branch 43 (.leaf 6) (.leaf 13))) (.branch 30 (.branch 7 (.branch 12 (.branch 4 (.branch 43 (.leaf 6) (.branch 48 (.leaf 13) (.leaf 11))) (.branch 20 (.leaf 7) (.branch 58 (.branch 43 (.leaf 6) (.leaf 21)) (.leaf 12)))) (.branch 17 (.branch 42 (.leaf 29) (.leaf 16)) (.leaf 14))) (.branch 12 (.branch 0 (.leaf 18) (.branch 41 (.branch 48 (.branch 43 (.leaf 6) (.leaf 13)) (.branch 58 (.branch 43 (.leaf 6) (.leaf 7)) (.leaf 10))) (.branch 43 (.leaf 6) (.leaf 17)))) (.branch 17 (.branch 42 (.leaf 23) (.leaf 16)) (.branch 33 (.branch 1 (.branch 40 (.branch 23 (.leaf 17) (.branch 47 (.branch 2 (.leaf 11) (.leaf 8)) (.leaf 6))) (.branch 54 (.branch 47 (.leaf 8) (.leaf 10)) (.leaf 20))) (.branch 53 (.branch 20 (.branch 23 (.branch 41 (.branch 48 (.leaf 13) (.leaf 20)) (.leaf 17)) (.leaf 16)) (.branch 23 (.branch 41 (.branch 48 (.leaf 13) (.leaf 20)) (.leaf 17)) (.leaf 6))) (.branch 55 (.branch 47 (.branch 2 (.leaf 11) (.leaf 8)) (.branch 48 (.branch 20 (.leaf 13) (.leaf 12)) (.leaf 10))) (.leaf 14)))) (.branch 47 (.branch 2 (.leaf 11) (.leaf 8)) (.leaf 2)))))) (.branch 33 (.branch 2 (.branch 7 (.branch 12 (.branch 17 (.leaf 16) (.leaf 25)) (.branch 17 (.leaf 16) (.leaf 14))) (.branch 40 (.branch 43 (.leaf 6) (.leaf 11)) (.leaf 20))) (.branch 3 (.leaf 16) (.branch 45 (.branch 43 (.leaf 6) (.leaf 11)) (.leaf 4)))) (.branch 48 (.branch 27 (.branch 43 (.leaf 6) (.leaf 13)) (.branch 32 (.branch 18 (.branch 43 (.leaf 6) (.branch 54 (.leaf 22) (.leaf 19))) (.branch 43 (.leaf 6) (.leaf 13))) (.leaf 4))) (.branch 58 (.branch 43 (.leaf 6) (.branch 46 (.leaf 7) (.leaf 21))) (.leaf 1)))))))

private def subtree4 : Tree :=
  (.branch 20 (.branch 5 (.branch 59 (.branch 46 (.branch 28 (.leaf 10) (.leaf 19)) (.leaf 17)) (.leaf 5)) (.branch 46 (.leaf 16) (.branch 48 (.leaf 17) (.leaf 11)))) (.branch 25 (.branch 5 (.branch 44 (.leaf 5) (.leaf 26)) (.branch 44 (.branch 56 (.leaf 2) (.leaf 5)) (.leaf 15))) (.branch 36 (.branch 3 (.branch 5 (.branch 29 (.branch 43 (.leaf 6) (.branch 46 (.branch 0 (.branch 21 (.leaf 26) (.leaf 22)) (.leaf 7)) (.leaf 8))) (.branch 43 (.leaf 6) (.leaf 5))) (.branch 21 (.branch 29 (.branch 58 (.branch 43 (.leaf 6) (.leaf 19)) (.leaf 1)) (.leaf 20)) (.leaf 16))) (.branch 6 (.branch 48 (.branch 11 (.branch 44 (.branch 51 (.leaf 24) (.leaf 5)) (.leaf 15)) (.leaf 19)) (.leaf 20)) (.leaf 4))) (.branch 39 (.branch 5 (.branch 46 (.branch 34 (.leaf 7) (.leaf 14)) (.leaf 8)) (.branch 48 (.branch 6 (.branch 47 (.leaf 5) (.leaf 2)) (.branch 32 (.branch 46 (.branch 34 (.leaf 19) (.leaf 14)) (.branch 51 (.branch 34 (.leaf 19) (.leaf 14)) (.leaf 8))) (.leaf 4))) (.branch 49 (.branch 34 (.leaf 7) (.leaf 14)) (.leaf 1)))) (.branch 57 (.branch 34 (.branch 48 (.leaf 19) (.leaf 1)) (.leaf 15)) (.leaf 3))))))

private def subtree5 : Tree :=
  (.branch 5 (.branch 44 (.branch 0 (.branch 3 (.branch 32 (.branch 39 (.branch 46 (.leaf 22) (.leaf 8)) (.leaf 23)) (.branch 46 (.branch 2 (.leaf 23) (.branch 16 (.leaf 23) (.leaf 22))) (.leaf 18))) (.branch 36 (.leaf 4) (.leaf 12))) (.branch 54 (.branch 36 (.leaf 4) (.leaf 12)) (.leaf 7))) (.branch 47 (.branch 2 (.branch 0 (.branch 3 (.branch 32 (.branch 17 (.leaf 23) (.leaf 3)) (.leaf 18)) (.leaf 12)) (.branch 40 (.branch 58 (.branch 12 (.leaf 19) (.leaf 3)) (.leaf 12)) (.leaf 7))) (.branch 16 (.branch 55 (.branch 48 (.leaf 25) (.leaf 18)) (.leaf 3)) (.leaf 8))) (.leaf 9))) (.branch 19 (.branch 34 (.branch 50 (.branch 1 (.branch 14 (.branch 26 (.leaf 18) (.leaf 16)) (.leaf 21)) (.branch 55 (.branch 47 (.branch 48 (.leaf 4) (.leaf 18)) (.leaf 9)) (.leaf 19))) (.leaf 7)) (.branch 37 (.branch 12 (.branch 54 (.leaf 22) (.leaf 21)) (.branch 22 (.leaf 13) (.branch 55 (.branch 48 (.branch 26 (.branch 16 (.branch 53 (.leaf 15) (.leaf 12)) (.leaf 4)) (.leaf 13)) (.leaf 18)) (.leaf 3)))) (.branch 44 (.branch 26 (.branch 58 (.leaf 7) (.leaf 27)) (.branch 54 (.branch 0 (.branch 16 (.branch 1 (.branch 47 (.branch 55 (.leaf 18) (.leaf 3)) (.leaf 24)) (.leaf 12)) (.leaf 22)) (.leaf 13)) (.leaf 16))) (.branch 47 (.branch 32 (.branch 17 (.leaf 16) (.branch 22 (.branch 14 (.branch 0 (.branch 4 (.branch 40 (.branch 1 (.leaf 23) (.leaf 26)) (.leaf 16)) (.leaf 22)) (.leaf 13)) (.leaf 8)) (.leaf 3))) (.branch 45 (.branch 58 (.branch 21 (.leaf 3) (.leaf 21)) (.leaf 18)) (.branch 58 (.branch 21 (.branch 36 (.leaf 19) (.leaf 3)) (.leaf 21)) (.leaf 27)))) (.leaf 6))))) (.branch 22 (.branch 0 (.branch 4 (.branch 40 (.branch 32 (.branch 47 (.leaf 11) (.leaf 6)) (.leaf 4)) (.leaf 16)) (.leaf 22)) (.branch 43 (.leaf 6) (.leaf 13))) (.branch 48 (.branch 16 (.branch 47 (.branch 55 (.leaf 25) (.leaf 3)) (.leaf 24)) (.branch 27 (.branch 43 (.leaf 6) (.leaf 13)) (.branch 32 (.branch 39 (.branch 21 (.branch 34 (.leaf 19) (.branch 50 (.leaf 15) (.leaf 14))) (.leaf 13)) (.branch 57 (.branch 59 (.branch 4 (.branch 34 (.leaf 19) (.leaf 15)) (.leaf 9)) (.leaf 2)) (.leaf 3))) (.leaf 4)))) (.branch 58 (.branch 40 (.branch 12 (.branch 43 (.leaf 6) (.leaf 21)) (.leaf 3)) (.branch 43 (.leaf 6) (.branch 50 (.branch 24 (.leaf 9) (.leaf 11)) (.leaf 7)))) (.leaf 1))))))

private def subtree6 : Tree :=
  (.branch 7 (.branch 17 (.branch 5 (.branch 43 (.leaf 6) (.branch 59 (.branch 47 (.branch 2 (.branch 0 (.leaf 12) (.leaf 19)) (.leaf 8)) (.leaf 9)) (.leaf 5))) (.branch 42 (.branch 56 (.branch 0 (.branch 4 (.leaf 11) (.leaf 12)) (.branch 35 (.branch 4 (.leaf 11) (.branch 30 (.leaf 29) (.leaf 9))) (.leaf 7))) (.branch 59 (.branch 24 (.leaf 9) (.leaf 11)) (.leaf 5))) (.leaf 16))) (.branch 20 (.branch 35 (.branch 22 (.leaf 13) (.leaf 14)) (.leaf 7)) (.branch 22 (.branch 0 (.branch 4 (.branch 40 (.leaf 26) (.leaf 16)) (.leaf 12)) (.branch 43 (.leaf 6) (.leaf 13))) (.branch 39 (.branch 0 (.branch 4 (.branch 49 (.branch 46 (.branch 14 (.branch 21 (.leaf 26) (.leaf 16)) (.leaf 14)) (.leaf 11)) (.leaf 1)) (.leaf 12)) (.branch 54 (.leaf 12) (.leaf 7))) (.leaf 3))))) (.branch 14 (.branch 21 (.branch 34 (.branch 19 (.leaf 3) (.branch 49 (.leaf 7) (.leaf 1))) (.leaf 15)) (.branch 40 (.branch 42 (.branch 27 (.branch 16 (.leaf 3) (.leaf 10)) (.leaf 15)) (.branch 47 (.branch 22 (.branch 0 (.branch 4 (.branch 19 (.branch 59 (.leaf 26) (.leaf 23)) (.leaf 11)) (.leaf 22)) (.leaf 13)) (.leaf 15)) (.leaf 6))) (.branch 42 (.branch 24 (.branch 35 (.branch 16 (.leaf 3) (.leaf 10)) (.branch 49 (.branch 17 (.branch 0 (.leaf 9) (.leaf 7)) (.branch 39 (.branch 34 (.leaf 7) (.leaf 10)) (.leaf 3))) (.leaf 1))) (.branch 59 (.branch 54 (.leaf 15) (.leaf 11)) (.leaf 29))) (.branch 54 (.branch 1 (.branch 16 (.leaf 3) (.branch 56 (.leaf 10) (.leaf 22))) (.branch 50 (.leaf 22) (.leaf 12))) (.leaf 16))))) (.branch 17 (.branch 5 (.branch 43 (.leaf 6) (.branch 59 (.branch 0 (.branch 50 (.branch 24 (.leaf 9) (.leaf 8)) (.leaf 12)) (.leaf 19)) (.leaf 5))) (.branch 42 (.branch 24 (.branch 6 (.branch 34 (.branch 49 (.leaf 7) (.leaf 1)) (.leaf 10)) (.leaf 9)) (.branch 27 (.leaf 29) (.leaf 11))) (.leaf 16))) (.branch 19 (.branch 22 (.branch 0 (.branch 4 (.branch 40 (.branch 47 (.leaf 8) (.leaf 6)) (.leaf 16)) (.branch 49 (.branch 59 (.leaf 12) (.leaf 5)) (.leaf 22))) (.branch 43 (.leaf 6) (.leaf 13))) (.leaf 3)) (.branch 47 (.branch 40 (.branch 22 (.leaf 8) (.branch 25 (.leaf 8) (.leaf 3))) (.branch 59 (.branch 2 (.branch 20 (.leaf 17) (.leaf 3)) (.leaf 8)) (.leaf 5))) (.branch 59 (.branch 4 (.branch 43 (.leaf 6) (.branch 46 (.branch 21 (.branch 39 (.branch 34 (.branch 57 (.branch 48 (.leaf 19) (.leaf 1)) (.leaf 7)) (.leaf 14)) (.branch 57 (.branch 34 (.branch 48 (.leaf 19) (.leaf 1)) (.leaf 6)) (.leaf 3))) (.leaf 16)) (.branch 48 (.leaf 17) (.leaf 11)))) (.branch 25 (.branch 20 (.branch 46 (.branch 48 (.leaf 13) (.leaf 10)) (.leaf 17)) (.leaf 26)) (.leaf 9))) (.leaf 2)))))))

private def subtree7 : Tree :=
  (.branch 50 (.branch 1 (.branch 19 (.branch 58 (.leaf 21) (.leaf 18)) (.leaf 11)) (.branch 55 (.branch 20 (.branch 57 (.branch 48 (.leaf 13) (.leaf 11)) (.leaf 21)) (.branch 48 (.branch 6 (.leaf 13) (.leaf 4)) (.leaf 18))) (.leaf 19))) (.branch 57 (.branch 22 (.leaf 13) (.branch 48 (.branch 6 (.branch 21 (.leaf 19) (.leaf 13)) (.branch 27 (.leaf 9) (.leaf 4))) (.leaf 1))) (.leaf 7)))

private def subtree8 : Tree :=
  (.branch 11 (.branch 22 (.leaf 13) (.branch 27 (.branch 45 (.leaf 23) (.branch 56 (.branch 9 (.branch 25 (.branch 53 (.leaf 23) (.leaf 29)) (.branch 42 (.branch 24 (.leaf 26) (.leaf 29)) (.leaf 24))) (.leaf 2)) (.leaf 13))) (.branch 44 (.branch 26 (.branch 1 (.branch 19 (.branch 55 (.leaf 18) (.leaf 3)) (.leaf 1)) (.leaf 25)) (.branch 56 (.branch 9 (.branch 51 (.leaf 24) (.leaf 29)) (.leaf 2)) (.leaf 13))) (.leaf 15)))) (.branch 16 (.branch 55 (.branch 48 (.branch 26 (.branch 53 (.leaf 15) (.leaf 12)) (.leaf 13)) (.leaf 18)) (.leaf 3)) (.branch 19 (.branch 12 (.branch 54 (.branch 26 (.leaf 4) (.leaf 13)) (.leaf 21)) (.branch 22 (.leaf 13) (.branch 55 (.branch 48 (.branch 26 (.leaf 4) (.leaf 13)) (.leaf 18)) (.leaf 3)))) (.branch 24 (.branch 6 (.branch 9 (.branch 55 (.branch 48 (.leaf 13) (.leaf 18)) (.branch 56 (.branch 27 (.branch 35 (.branch 57 (.branch 51 (.leaf 24) (.leaf 23)) (.leaf 3)) (.branch 49 (.leaf 7) (.leaf 1))) (.leaf 15)) (.leaf 19))) (.branch 52 (.leaf 5) (.leaf 2))) (.leaf 9)) (.leaf 17)))))

private def subtree9 : Tree :=
  (.branch 5 (.branch 3 (.leaf 5) (.branch 27 (.branch 12 (.branch 20 (.leaf 13) (.leaf 12)) (.leaf 5)) (.branch 42 (.branch 24 (.leaf 9) (.leaf 8)) (.leaf 4)))) (.branch 20 (.branch 28 (.leaf 20) (.branch 31 (.branch 7 (.leaf 7) (.leaf 20)) (.branch 56 (.branch 49 (.branch 25 (.branch 4 (.leaf 20) (.leaf 10)) (.leaf 7)) (.leaf 1)) (.leaf 13)))) (.leaf 27)))

private def subtree10 : Tree :=
  (.branch 5 (.branch 2 (.branch 3 (.leaf 5) (.branch 20 (.leaf 17) (.leaf 12))) (.branch 16 (.branch 55 (.leaf 18) (.leaf 3)) (.branch 24 (.leaf 9) (.leaf 8)))) (.branch 20 (.branch 27 (.leaf 29) (.leaf 11)) (.branch 45 (.branch 35 (.branch 17 (.branch 59 (.branch 24 (.leaf 9) (.leaf 11)) (.leaf 23)) (.branch 27 (.leaf 23) (.leaf 15))) (.leaf 18)) (.leaf 27))))

private def subtree11 : Tree :=
  (.branch 20 (.branch 23 (.branch 48 (.leaf 13) (.leaf 20)) (.leaf 16)) (.branch 45 (.branch 35 (.branch 17 (.leaf 16) (.leaf 26)) (.leaf 18)) (.leaf 27)))

def certificate : Tree :=
  (.branch 8 subtree0 (.branch 10 subtree1 (.branch 13 subtree2 (.branch 15 subtree3 (.branch 18 subtree4 (.branch 29 subtree5 (.branch 32 subtree6 (.branch 34 subtree7 (.branch 37 subtree8 (.branch 39 subtree9 (.branch 42 subtree10 (.branch 57 subtree11 (.leaf 0)))))))))))))

set_option maxRecDepth 24000 in
set_option maxHeartbeats 4000000 in
theorem verified : certificate.check (BitVec.allOnes 60) = true := by decide

theorem no_one_point_extension (neighbors : Mask) (independent : Independent neighbors) :
    ∃ s : Mask, s.cpop = 12 ∧ Independent s ∧ DisjointBits s neighbors := by
  obtain ⟨i,hi⟩ := certificate.sound _ _ verified independent (fun j _ => by rw [BitVec.getLsbD_allOnes]; exact decide_eq_true j.isLt)
  exact ⟨witness i,(witness_ok i).2,(witness_ok i).1,hi⟩

end Erdos151Extension
