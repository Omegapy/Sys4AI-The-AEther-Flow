import Cache.Hashing

open Lean System Cache.IO Cache.Hashing

def textArray (xs : Array String) : Json := .arr (xs.map Json.str)

def writeResult (output : String) (value : Json) : IO Unit :=
  IO.FS.writeFile output (value.compress ++ "\n")

def capture (mode output : String) : CacheM UInt32 := do
  let requested : List Name := if mode == "positive" then
    [`Mathlib.Geometry.Manifold.VectorBundle.CovariantDerivative.Torsion,
     `Mathlib.Geometry.Manifold.VectorField.LieBracket,
     `Mathlib.LinearAlgebra.Trace,
     `Mathlib.MeasureTheory.Integral.IntervalIntegral.IntegrationByParts]
    else [`Mathlib.Sys4AIIntentionallyAbsentCoverageRoot]
  let ctx ← read
  let mut roots : Std.HashMap Name FilePath := ∅
  let mut rootRows : Array Json := #[]
  let mut missing := false
  for mod in requested do
    let source ← Lean.findLean ctx.srcSearchPath mod
    let sourceExists ← source.pathExists
    rootRows := rootRows.push (Json.mkObj [
      ("module", .str mod.toString), ("source", .str source.toString),
      ("source_exists", .bool sourceExists)])
    if sourceExists then roots := roots.insert mod source else missing := true
  if missing then
    writeResult output (Json.mkObj [
      ("status", .str "refused_missing_root"), ("roots", .arr rootRows),
      ("hash_memo_invoked", .bool false)])
    return 78
  let memo ← getHashMemo roots
  let filtered ← memo.filterByRootModules requested
  let mut failures : Array Json := #[]
  let mut states : Array Json := #[]
  for mod in requested do
    let state := match memo.cache[mod]? with
      | none => "absent"
      | some none => "none"
      | some (some _) => "present"
    states := states.push (Json.mkObj [("module", .str mod.toString), ("state", .str state)])
    if state != "present" || !filtered.contains mod then
      failures := failures.push (.str s!"requested_root_not_covered:{mod}")
  let mut noneModules : Array String := #[]
  for (mod, value) in memo.cache.toArray do
    if value.isNone then noneModules := noneModules.push mod.toString
  let mut rows : Array Json := #[]
  for (mod, key) in filtered.toArray do
    let source ← Lean.findLean ctx.srcSearchPath mod
    let some deps := memo.depsMap[mod]? | do
      failures := failures.push (.str s!"dependency_record_absent:{mod}")
      continue
    for dep in deps do
      if !filtered.contains dep then
        failures := failures.push (.str s!"dependency_not_covered:{mod}:{dep}")
    let artifacts ← mkBuildPaths mod
    rows := rows.push (Json.mkObj [
      ("module", .str mod.toString), ("source", .str source.toString),
      ("cache_key_u64_hex", .str (Nat.toHexDigits key.toNat 8)),
      ("archive", .str key.asLTar),
      ("dependencies", textArray (deps.map Name.toString)),
      ("artifacts", .arr (artifacts.toArray.map fun (path, required) =>
        Json.mkObj [("path", .str path.toString), ("required", .bool required)]))])
  writeResult output (Json.mkObj [
    ("status", .str (if failures.isEmpty then "complete_filtered_map" else "refused_incomplete_map")),
    ("roots", .arr rootRows), ("root_cache_states", .arr states),
    ("root_hash_u64_hex", .str (Nat.toHexDigits memo.rootHash.toNat 8)),
    ("mathlib_source_root", .str ctx.mathlibDepPath.toString),
    ("source_search_path", textArray (ctx.srcSearchPath.toArray.map FilePath.toString)),
    ("all_memo_none_modules", textArray noneModules),
    ("filtered_modules", .arr rows), ("failures", .arr failures),
    ("cache_key_is_sha256", .bool false), ("hash_memo_invoked", .bool true)])
  return if failures.isEmpty then 0 else 78

def main (args : List String) : IO UInt32 := do
  let [mode, output] := args | throw (IO.userError "expected MODE OUTPUT")
  unless mode == "positive" || mode == "missing" do
    throw (IO.userError "unsupported mode")
  try CacheM.run (capture mode output)
  catch error =>
    writeResult output (Json.mkObj [
      ("status", .str "refused_exception"), ("error", .str error.toString)])
    return 78
