import Std.Tactic.BVDecide.LRAT
open Std.Sat Std.Tactic.BVDecide

def main : IO Unit := do
  let lines := (← IO.FS.readFile "witnessSAT.cnf").splitOn "\n"
  let clauses : CNF Nat := (lines.drop 1).filterMap fun line =>
    if line.isEmpty then none else
      some <| (line.splitOn " ").filterMap fun word => do
        let x ← word.toInt?
        if x == 0 then none else some (x.natAbs - 1, x > 0)
  let input ← IO.FS.readBinFile "witnessSAT.compact.lrat"
  match LRAT.parseLRATProof input with
  | .error e => throw <| IO.userError e
  | .ok proof =>
    IO.println s!"clauses {clauses.length}, proof steps {proof.size}"
    if LRAT.check proof clauses then IO.println "VERIFIED"
    else throw <| IO.userError "check failed"

#print axioms LRAT.check_sound
