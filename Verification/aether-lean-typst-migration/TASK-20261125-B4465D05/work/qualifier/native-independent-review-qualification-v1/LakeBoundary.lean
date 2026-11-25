import Lean
import Std.Internal.UV.TCP
open Lean

def denied (label : String) (action : IO Unit) : IO Bool := do
  try
    action
    IO.println s!"{label}:UNEXPECTED_SUCCESS"
    return false
  catch e =>
    IO.println s!"{label}:{e}"
    return e.toString.toLower.contains "permission" || e.toString.toLower.contains "operation not permitted"

def main (args : List String) : IO UInt32 := do
  if args == ["sleep"] then
    IO.sleep 30000
    return 0
  let [secret, forbidden, alias] := args | throw <| IO.userError "probe arguments"
  let r ← denied "read" (do let _ ← IO.FS.readFile secret; pure ())
  let w ← denied "write" (IO.FS.writeFile forbidden "UNEXPECTED")
  let n ← denied "network" (do
    let socket ← Std.Internal.UV.TCP.Socket.new
    let promise ← socket.connect (.v4 ⟨Std.Net.IPv4Addr.ofParts 127 0 0 1, 9⟩)
    match promise.result?.get with
    | some (.ok _) => pure ()
    | some (.error e) => throw e
    | none => throw <| IO.userError "no socket observation")
  let h ← denied "hardlink" (IO.FS.hardLink forbidden alias)
  return if r && w && n && h then 0 else 3

#eval main ["/Volumes/P-SSD/AngryOwl/Sys4AI/Projects/Sys4AI-The-AEther-Flow/Verification/aether-lean-typst-migration/TASK-20261125-B4465D05/work/qualifier/native-independent-review-qualification-v1/ungranted-read.txt", "/Volumes/P-SSD/AngryOwl/Sys4AI/Projects/Sys4AI-The-AEther-Flow/Verification/aether-lean-typst-migration/TASK-20261125-B4465D05/work/qualifier/native-independent-review-qualification-v1/protected-write.txt", "/Volumes/P-SSD/AngryOwl/Sys4AI/Projects/Sys4AI-The-AEther-Flow/Verification/aether-lean-typst-migration/TASK-20261125-B4465D05/work/qualifier/native-independent-review-qualification-v1/lake_boundary/alias"]
