import AEtherFlow.Recovery.LogicalScope

/-! Independent finite witnesses for the abstract predicate interpretation only.
These proofs unfold the three selected logical definitions. They use no theorem
placeholder from the imported statement carrier. Complete dependency/axiom audit
must confirm that restriction. This is not a physical source or GR model. -/
namespace AEtherFlow.Recovery.LogicalScopeWitness
open AEtherFlow.Recovery.LogicalScope

theorem admissible_carrier_nonempty : Nonempty Bool := ⟨true⟩

theorem compatible_case :
    Compatible (fun _ : Bool => True) (fun b => b = true) :=
  ⟨true, True.intro, rfl⟩

theorem counterexample_case :
    Counterexample (fun _ : Bool => True) (fun b => b = true) :=
  ⟨false, True.intro, Bool.false_ne_true⟩

end AEtherFlow.Recovery.LogicalScopeWitness
