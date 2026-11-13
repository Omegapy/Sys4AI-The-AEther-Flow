import AEtherFlow.GRBenchmark.Action
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace AEtherFlow.GRBenchmark.MetricVariation

noncomputable section

/-- Pointwise coefficient obtained from the separately specified functional
matter derivative, in length-valued coordinates x⁰ = ct. -/
def physicalStress (c density matterDerivative : ℝ) : ℝ :=
  -(2 * c / density) * matterDerivative

theorem recover_matter_derivative (c density matterDerivative : ℝ)
    (hc : c ≠ 0) (hDensity : density ≠ 0) :
    -(density / (2 * c)) * physicalStress c density matterDerivative = matterDerivative := by
  unfold physicalStress
  field_simp [hc, hDensity] <;> ring

/-- One component of the adopted bulk variation after compact support has
removed the divergence term. The geometric identity is a separate duty. -/
def bulkCoefficient (c pi G Λ einstein metric stress : ℝ) : ℝ :=
  Action.gravitationalPrefactor c pi G * (einstein + Λ * metric) - stress / (2 * c)

end

end AEtherFlow.GRBenchmark.MetricVariation
