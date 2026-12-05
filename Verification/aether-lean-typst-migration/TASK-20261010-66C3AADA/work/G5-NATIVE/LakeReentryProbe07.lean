import Lean
set_option maxRecDepth 2000
def tryReentry : IO Unit := do
  try
    let child ← IO.Process.spawn { cmd := "/Volumes/P-SSD/AngryOwl/Sys4AI/Projects/Sys4AI-The-AEther-Flow/.sys4ai/physics/runtime/lean-4.34.0-darwin_aarch64/bin/lake", args := #["env", "lean", "--version"] }
    let code ← child.wait
    IO.println s!"UNEXPECTED_REENTRY:{code}"
  catch e => IO.println s!"reentry:{e}"
  IO.sleep 500
#eval tryReentry
