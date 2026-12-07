import Lean
open Lean Elab Command
run_elab do
  let root := Name.str .anonymous "NameProbe"
  let helper := Name.str root "right»edge"
  for n in [helper, Name.num root 7, Name.str root "7", Name.str root "#7", Name.str root "@", Name.str root "a.b", Name.str root "", Name.str root "%"] do
    addDecl <| .thmDecl { name := n, levelParams := [], type := mkConst ``True, value := mkConst ``True.intro }
  addDecl <| .thmDecl { name := Name.str root "target", levelParams := [], type := mkConst ``True, value := mkConst helper }
