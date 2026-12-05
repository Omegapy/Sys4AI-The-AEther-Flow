import AEtherFlow.GRBenchmark.Action
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace AEtherFlow.GRBenchmark.MetricVariation

noncomputable section

/-- Pointwise physical stress convention for a supplied inverse-metric
variation component and a nonzero metric volume density. -/
def physicalStress (c volume variation : ℝ) : ℝ := -(2 * c / volume) * variation

theorem matter_density_from_stress (c volume variation : ℝ)
    (hc : c ≠ 0) (hv : volume ≠ 0) :
    variation = -(volume * physicalStress c volume variation) / (2 * c) := by
  unfold physicalStress
  field_simp [hc, hv]
  <;> ring

/-- The coefficient after the compact-support metric variation has been
established. Constructing the variation is a separate geometric step. -/
def bulkCoefficient (c grav Λ einstein metric stress : ℝ) : ℝ :=
  Action.gravityPrefactor c grav * (einstein + Λ * metric) - stress / (2 * c)

end

end AEtherFlow.GRBenchmark.MetricVariation
