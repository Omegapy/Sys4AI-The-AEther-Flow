import Lean
open Lean
partial def structure : Name → Json
  | .anonymous => toJson (["anonymous"] : List String)
  | .str p s => Json.arr #[toJson "str", structure p, toJson s]
  | .num p n => Json.arr #[toJson "num", structure p, toJson n]
def main : IO Unit := do
  let names : List Name := [.anonymous, .str .anonymous "NameProbe", .num (.str .anonymous "NameProbe") 7,
    .str (.str .anonymous "NameProbe") "7", .str (.str .anonymous "NameProbe") "right»edge",
    .str (.str .anonymous "NameProbe") "a.b", .str (.str .anonymous "NameProbe") ""]
  for n in names do
    IO.println <| (Json.mkObj [("structure",structure n),("display",toJson n.toString),
      ("parsed",structure n.toString.toName),("equal",toJson (n == n.toString.toName))]).compress
