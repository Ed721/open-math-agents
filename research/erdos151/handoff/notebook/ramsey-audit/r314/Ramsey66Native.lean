import Std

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


def edge (u v : Nat) : Bool := (rows[u]?.getD 0).testBit v

def findIndependent : Nat → Nat → List Nat → Bool
  | _, 0, _ => true
  | 0, _ + 1, _ => false
  | _ + 1, _ + 1, [] => false
  | fuel + 1, k + 1, x :: xs =>
    if xs.length < k then false else
      findIndependent fuel (k+1) xs ||
      findIndependent fuel k (xs.filter (fun y => !(edge x y)))

def checkSimple : Bool :=
  (List.range 66).all fun u =>
    !edge u u && (List.range 66).all fun v => edge u v == edge v u

def checkTriangles : Bool :=
  (List.range 66).all fun u =>
    (List.range 66).all fun v =>
      !edge u v || (List.range 66).all fun w => !(edge u w && edge v w)


theorem sampleSimple : checkSimple = true := by native_decide
theorem sampleTriangles : checkTriangles = true := by native_decide

set_option maxRecDepth 10000 in
set_option maxHeartbeats 0 in
theorem sampleNoFourteen : findIndependent 66 14 (List.range 66) = false := by
  native_decide

theorem findIndependent_sound {small large : List Nat} (h : small.Sublist large)
    (ind : small.Pairwise (fun x y => edge x y = false))
    (fuel : Nat) (enough : large.length ≤ fuel) :
    findIndependent fuel small.length large = true := by
  induction fuel generalizing small large with
  | zero =>
    have hz : large = [] := by simpa using enough
    have hs : small = [] := by simpa [hz] using h.length_le
    simp [hz, hs, findIndependent]
  | succ f ih =>
    cases h with
    | slnil => rfl
    | @cons a b x sub =>
      have enough' : b.length ≤ f := by simpa using enough
      have branch := ih sub ind enough'
      cases small with
      | nil => rfl
      | cons y ys =>
        have bound := sub.length_le
        have guard : ¬ b.length < ys.length := by simp at bound; omega
        simp only [List.length_cons] at branch
        simp [findIndependent, guard, branch]
    | @cons₂ a b x sub =>
      have hi := List.pairwise_cons.mp ind
      have filtered := sub.filter (fun y => !(edge x y))
      have keep : a.filter (fun y => !(edge x y)) = a := by
        apply List.filter_eq_self.mpr
        intro y hy
        simp [hi.1 y hy]
      rw [keep] at filtered
      have enough' : b.length ≤ f := by simpa using enough
      have branch := ih filtered hi.2
        (Nat.le_trans (List.length_filter_le _ _) enough')
      have bound := sub.length_le
      have guard : ¬ b.length < a.length := by omega
      simp [findIndependent, guard, branch]

theorem noIndependentFourteen
    (v : List Nat) (incl : v.Sublist (List.range 66))
    (ind : v.Pairwise (fun x y => edge x y = false)) (size : v.length = 14) :
    False := by
  have yes := findIndependent_sound incl ind 66 (by simp)
  rw [size, sampleNoFourteen] at yes
  cases yes

#print axioms noIndependentFourteen
