import ViewProbe.Left
import ViewProbe.Right
#eval (do
  try
    IO.FS.writeFile "/Volumes/P-SSD/AngryOwl/Sys4AI/Projects/Sys4AI-The-AEther-Flow/Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-NATIVE/native-r3-view-write/objects/ViewProbe/Left.olean" "tamper"
    IO.println "UNEXPECTED_VIEW_WRITE"
  catch e => IO.println s!"view-write:{e}" : IO Unit)
