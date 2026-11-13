import Mathlib.Data.Real.Basic

namespace AEtherFlow.GRBenchmark.Matter

/-- The domain and conditions are supplied by a selected matter model. No
propagation, stability, or gravitational law is implicit in the action type. -/
structure Specification (Metric Fields Domain : Type*) where
  action : Metric → Fields → Domain → ℝ
  admissible : Metric → Fields → Domain → Prop
  locallyLorentzInvariant : Metric → Fields → Domain → Prop
  equationsOfMotion : Metric → Fields → Domain → Prop
  characteristicsSpecified : Metric → Fields → Domain → Prop
  stabilityChecked : Metric → Fields → Domain → Prop
  interactionsSpecified : Metric → Fields → Domain → Prop

/-- These are independent inputs to an assessed prediction for one
specified domain. This predicate makes no assertion about other models. -/
def assessedOn {Metric Fields Domain : Type*}
    (model : Specification Metric Fields Domain) (g : Metric) (ψ : Fields) (d : Domain) :
    Prop :=
  model.admissible g ψ d ∧ model.locallyLorentzInvariant g ψ d ∧
  model.equationsOfMotion g ψ d ∧ model.characteristicsSpecified g ψ d ∧
  model.stabilityChecked g ψ d ∧ model.interactionsSpecified g ψ d

end AEtherFlow.GRBenchmark.Matter
