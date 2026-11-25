import Lean
open Lean
initialize IO.eprintln "CANDIDATE_INITIALIZER_EXECUTED"
initialize probeExtension : PersistentEnvExtension Nat Nat (Array Nat) ←
  registerPersistentEnvExtension {
    name := `nativeQualificationExtension
    mkInitial := do
      IO.eprintln "CANDIDATE_EXTENSION_INITIALIZED"
      pure #[]
    addImportedFn := fun _ => do
      IO.eprintln "CANDIDATE_EXTENSION_IMPORTED"
      pure #[]
    addEntryFn := fun s n => s.push n
    exportEntriesFn := id
  }
namespace NativeImportProbe
def value : Nat := 7
theorem reflexive (n : Nat) : n = n := rfl
end NativeImportProbe
