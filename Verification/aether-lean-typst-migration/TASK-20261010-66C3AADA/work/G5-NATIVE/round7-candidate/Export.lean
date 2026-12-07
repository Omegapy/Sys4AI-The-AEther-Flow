/- Trusted structural export. Run only through the admitted native producer.
   The frontend loads this frozen tool with candidate-free search paths. Candidate
   object files are imported afterwards with initializers and extensions disabled.
   This exports evidence; it does not grant scientific or Task acceptance. -/
import Lean
import Lean.Replay
import Lean.Util.FoldConsts

open Lean
set_option maxRecDepth 20000
set_option maxHeartbeats 0

namespace AEtherFlowExport

def arr (xs : List Json) : Json := Json.arr xs.toArray
def str := Json.str
def nat (n : Nat) : Json := toJson n
partial def name : Name → Json
  | .anonymous => arr [str "anonymous"]
  | .str p s => arr [str "str", name p, str s]
  | .num p n => arr [str "num", name p, nat n]
-- A compact, injective key for Name identity; display/toName is not a codec.
-- Plain string components retain their spelling. Reserved delimiters are escaped;
-- #N denotes a numeric component, % the empty string, and @ the anonymous Name.
def namePart (s : String) : String :=
  if s.isEmpty then "%" else
    s.replace "%" "%25" |>.replace "." "%2E" |>.replace "#" "%23" |>.replace "@" "%40" |>.replace "?" "%3F"
def nameParts : Name → List String
  | .anonymous => []
  | .str p s => nameParts p ++ [namePart s]
  | .num p n => nameParts p ++ ["#" ++ toString n]
def nameKey (n : Name) : String :=
  if n.isAnonymous then "@" else String.intercalate "." (nameParts n)
def decodeName (key : String) : Except String Name := do
  if key == "@" then return .anonymous
  let mut n := Name.anonymous
  for part in key.splitOn "." do
    if part.isEmpty then throw "empty name component"
    if part.startsWith "#" then
      let some value := (part.drop 1).toString.toNat? | throw "invalid numeric name component"
      n := .num n value
    else
      let value := if part == "%" then "" else
        part.replace "%2E" "." |>.replace "%23" "#" |>.replace "%40" "@" |>.replace "%3F" "?" |>.replace "%25" "%"
      n := .str n value
  unless nameKey n == key do throw "noncanonical name key"
  return n

partial def level : Level → Except String Json
  | .zero => pure <| arr [str "zero"]
  | .succ x => return arr [str "succ", ← level x]
  | .max a b => return arr [str "max", ← level a, ← level b]
  | .imax a b => return arr [str "imax", ← level a, ← level b]
  | .param n => pure <| arr [str "param", name n]
  | .mvar _ => throw "unresolved universe metavariable"
def binder : BinderInfo → String
  | .default => "default"
  | .implicit => "implicit"
  | .strictImplicit => "strictImplicit"
  | .instImplicit => "instImplicit"
partial def expr : Expr → Except String Json
  | .bvar n => pure <| arr [str "bvar", nat n]
  | .fvar _ => throw "free variable in exported closed expression"
  | .mvar _ => throw "metavariable in exported expression"
  | .sort u => return arr [str "sort", ← level u]
  | .const n us => return arr [str "const", name n, arr (← us.mapM level)]
  | .app f a => return arr [str "app", ← expr f, ← expr a]
  | .lam n t b bi => return arr [str "lam", name n, ← expr t, ← expr b, str (binder bi)]
  | .forallE n t b bi => return arr [str "forallE", name n, ← expr t, ← expr b, str (binder bi)]
  | .letE n t v b nondep => return arr [str "letE", name n, ← expr t, ← expr v, ← expr b, toJson nondep]
  | .lit (.natVal n) => pure <| arr [str "nat", nat n]
  | .lit (.strVal s) => pure <| arr [str "string", str s]
  | .mdata _ e => expr e -- Kernel-irrelevant annotations; never notation/pretty print.
  | .proj n i e => return arr [str "proj", name n, nat i, ← expr e]

def kind : ConstantInfo → String
  | .axiomInfo _ => "axiom"
  | .defnInfo _ => "definition"
  | .thmInfo _ => "theorem"
  | .opaqueInfo _ => "opaque"
  | .quotInfo _ => "quotient"
  | .inductInfo _ => "inductive"
  | .ctorInfo _ => "constructor"
  | .recInfo _ => "recursor"

def hints : ReducibilityHints → Json
  | .opaque => arr [str "opaque"]
  | .abbrev => arr [str "abbrev"]
  | .regular h => arr [str "regular",nat h.toNat]

def extra : ConstantInfo → Except String Json
  | .defnInfo v => pure <| Json.mkObj [("all", toJson (v.all.map nameKey)), ("safety",str (reprStr v.safety)),
      ("hints",hints v.hints)]
  | .thmInfo v => pure <| Json.mkObj [("all", toJson (v.all.map nameKey))]
  | .opaqueInfo v => pure <| Json.mkObj [("all", toJson (v.all.map nameKey))]
  | .inductInfo v => pure <| Json.mkObj [("all",toJson (v.all.map nameKey)),("ctors",toJson (v.ctors.map nameKey)),
      ("numParams",nat v.numParams),("numIndices",nat v.numIndices),("numNested",nat v.numNested),
      ("isRec",toJson v.isRec),("isReflexive",toJson v.isReflexive)]
  | .ctorInfo v => pure <| Json.mkObj [("induct",str (nameKey v.induct)),("cidx",nat v.cidx),
      ("numParams",nat v.numParams),("numFields",nat v.numFields)]
  | .recInfo v => do
      let rules ← v.rules.mapM fun r => return Json.mkObj [("ctor",str (nameKey r.ctor)),("nfields",nat r.nfields),("rhs",← expr r.rhs)]
      return Json.mkObj [("all",toJson (v.all.map nameKey)),("numParams",nat v.numParams),
        ("numIndices",nat v.numIndices),("numMotives",nat v.numMotives),("numMinors",nat v.numMinors),
        ("rules",arr rules),("k",toJson v.k)]
  | .quotInfo v => pure <| str <| match v.kind with
      | .type => "type" | .ctor => "ctor" | .lift => "lift" | .ind => "ind"
  | .axiomInfo _ => pure Json.null

def deps (ci : ConstantInfo) : NameSet := Id.run do
  let mut ds := ci.getUsedConstantsAsSet
  match ci with
  | .ctorInfo v => ds := ds.insert v.induct
  | .inductInfo v => for n in v.all ++ v.ctors do ds := ds.insert n
  | .recInfo v =>
    for n in v.all do ds := ds.insert n
    for r in v.rules do
      ds := ds.insert r.ctor
      ds := ds ++ r.rhs.getUsedConstantsAsSet
  | _ => pure ()
  return ds

def declaration (env : Environment) (ci : ConstantInfo) : Except String Json := do
  let some idx := env.getModuleIdxFor? ci.name | throw "missing declaration module origin"
  let some mod := env.header.moduleNames[idx.toNat]? | throw "missing module origin entry"
  let value ← match ci.value? (allowOpaque := true) with
    | some e => expr e
    | none => pure Json.null
  return Json.mkObj [("name",str (nameKey ci.name)),("name_structure", name ci.name),
    ("kind",str (kind ci)),("universes",arr (ci.levelParams.map name)),("universe_names",toJson (ci.levelParams.map nameKey)),
    ("type",← expr ci.type),("body",value),("origin",str mod.toString),
    ("unsafe",toJson ci.isUnsafe),("partial",toJson ci.isPartial),("extra",← extra ci),
    ("dependencies",toJson ((deps ci).toList.map nameKey |>.mergeSort))]

partial def closure (env : Environment) (todo : List Name) (seen : NameSet := {}) : Except String NameSet := do
  match todo with
  | [] => return seen
  | n :: rest =>
    if seen.contains n then closure env rest seen else
    let some ci := env.find? n | throw s!"missing declaration {n}"
    if seen.size > 50000 then throw "dependency declaration bound"
    closure env ((deps ci).toList ++ rest) (seen.insert n)

end AEtherFlowExport

unsafe def main (args : List String) : IO UInt32 := do
  let (qualificationOnly, args) := match args with
    | "--qualification-only" :: rest => (true, rest)
    | _ => (false, args)
  let [moduleName, output, searchRoots, queryFile] := args | throw <| IO.userError "expected MODULE OUTPUT SEARCH_ROOTS QUERY_JSON"
  let query ← match Json.parse (← IO.FS.readFile queryFile) with
    | .ok x => pure x | .error e => throw <| IO.userError e
  let selected : List String ← match fromJson? query with
    | .ok x => pure x | .error e => throw <| IO.userError e
  unless !selected.isEmpty do throw <| IO.userError "no selected declarations"
  -- Frontend import initialization must have ended before untrusted object import.
  Lean.withImporting (pure ())
  if ← Lean.isInitializerExecutionEnabled then throw <| IO.userError "initializers enabled"
  let root ← findSysroot
  initSearchPath root
  let systemPath ← searchPathRef.get
  let candidatePath := searchRoots.splitOn ":" |>.filter (· != "") |>.map System.FilePath.mk
  searchPathRef.set (systemPath ++ candidatePath)
  let env ← importModules #[{module := moduleName.toName}] {} 0 (plugins := #[]) (loadExts := false)
  try
    let mut requested : List Name := []
    let mut missing : List String := []
    let mut seen : NameSet := {}
    for request in selected do
      let optional := request.startsWith "?"
      let key := if optional then (request.drop 1).toString else request
      let n ← match AEtherFlowExport.decodeName key with
        | .ok n => pure n | .error e => throw <| IO.userError e
      if seen.contains n then throw <| IO.userError "duplicate requested name"
      seen := seen.insert n
      if (env.find? n).isSome then requested := n :: requested
      else if optional then missing := AEtherFlowExport.nameKey n :: missing
      else throw <| IO.userError s!"missing selected declaration {n}"
    -- Audit the whole candidate module, so an unselected incomplete theorem
    -- cannot enter accepted imports. Imported metaprogramming remains outside
    -- the relevant proof closure unless a declaration actually depends on it.
    let owned := env.constants.map₁.toList.filterMap fun (n, _) => do
      let idx ← env.getModuleIdxFor? n
      let origin ← env.header.moduleNames[idx.toNat]?
      if origin == moduleName.toName then some n else none
    -- Import startup is identical. Only this bounded nonexecution probe may
    -- omit module-wide enumeration; proof consumers reject its explicit scope.
    let names ← match AEtherFlowExport.closure env (requested ++ (if qualificationOnly then [] else owned)) with
      | .ok x => pure (x.toList.mergeSort (fun a b => AEtherFlowExport.nameKey a ≤ AEtherFlowExport.nameKey b))
      | .error e => throw <| IO.userError e
    let stream ← IO.FS.Handle.mk output .write
    stream.putStrLn <| (Json.mkObj [("kind",toJson "lean_structural_export"),("version",toJson (1 : Nat)),
      ("name_encoding",toJson "lean-name-key-v1"),("module",toJson moduleName),("selected",toJson selected),("initializers",toJson false),("extensions",toJson false),
      ("scope",toJson (if qualificationOnly then "qualification-selected" else "complete-module")),
      ("plugins",Json.arr #[]),("trustLevel",toJson (0 : Nat)),("modules",toJson (env.header.moduleNames.map toString)),
      ("owned_declarations",toJson ((owned.map AEtherFlowExport.nameKey).mergeSort)),("missing",toJson (missing.mergeSort))]).compress
    for n in names do
      let some ci := env.find? n | throw <| IO.userError s!"missing {n}"
      let row ← match AEtherFlowExport.declaration env ci with
        | .ok x => pure x
        | .error e => throw <| IO.userError e
      stream.putStrLn row.compress
    stream.flush
  finally env.freeRegions
  return 0
