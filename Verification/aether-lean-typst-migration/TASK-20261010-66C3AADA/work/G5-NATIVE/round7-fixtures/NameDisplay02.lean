import Lean
open Lean
partial def nameTree : Name → Json
  | .anonymous => toJson (["anonymous"] : List String)
  | .str p s => Json.arr #[toJson "str", nameTree p, toJson s]
  | .num p n => Json.arr #[toJson "num", nameTree p, toJson n]
def main : IO Unit := do
  let names : List Name := [.anonymous, .str .anonymous "NameProbe", .num (.str .anonymous "NameProbe") 7,
    .str (.str .anonymous "NameProbe") "7", .str (.str .anonymous "NameProbe") "right»edge",
    .str (.str .anonymous "NameProbe") "a.b", .str (.str .anonymous "NameProbe") ""]
  for n in names do
    IO.println <| (Json.mkObj [("nameTree",nameTree n),("display",toJson n.toString),
      ("parsed",nameTree n.toString.toName),("equal",toJson (n == n.toString.toName))]).compress
