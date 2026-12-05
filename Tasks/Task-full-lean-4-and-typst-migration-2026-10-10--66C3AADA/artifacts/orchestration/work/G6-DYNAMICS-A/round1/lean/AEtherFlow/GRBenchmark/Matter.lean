import Mathlib.Data.Real.Basic

namespace AEtherFlow.GRBenchmark.Matter

/-- The metric-coupled matter sector is a parameter of the benchmark.
A frame action, a matter equation and its physical conditions are inputs. -/
structure Specification (Metric Field Solution FrameChange : Type*) where
  action : Metric → Field → ℝ
  transformMetric : FrameChange → Metric → Metric
  transformField : FrameChange → Field → Field
  localLorentz : FrameChange → Prop
  actionInvariant :
    ∀ (change : FrameChange), localLorentz change → ∀ g ψ,
      action (transformMetric change g) (transformField change ψ) = action g ψ
  equations : Metric → Field → Solution → Prop
  characteristicsSpecified : Metric → Field → Solution → Prop
  stabilityCondition : Metric → Field → Solution → Prop
  interactions : Metric → Field → Solution → Prop
  domainCondition : Metric → Field → Solution → Prop

/-- A selected prediction carries the supplied equation, domain and matter
conditions as evidence. These fields specify the model-dependent questions. -/
structure PredictionContext {Metric Field Solution FrameChange : Type*}
    (model : Specification Metric Field Solution FrameChange)
    (g : Metric) (ψ : Field) (solution : Solution) : Prop where
  onShell : model.equations g ψ solution
  domain : model.domainCondition g ψ solution
  characteristics : model.characteristicsSpecified g ψ solution
  stability : model.stabilityCondition g ψ solution
  interaction : model.interactions g ψ solution

end AEtherFlow.GRBenchmark.Matter
