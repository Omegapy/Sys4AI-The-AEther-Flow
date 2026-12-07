import AEtherFlow.GRBenchmark.MetricVariation
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace AEtherFlow.GRBenchmark.EinsteinEquation

noncomputable section

def coupling (c grav : ℝ) : ℝ := 8 * Real.pi * grav / c ^ 4

theorem coupling_ne_zero (c grav : ℝ) (hc : c ≠ 0) (hG : grav ≠ 0) :
    coupling c grav ≠ 0 := by
  unfold coupling
  exact div_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num) Real.pi_ne_zero) hG)
    (pow_ne_zero _ hc)

theorem coefficient_ratio (c grav : ℝ) (hc : c ≠ 0) (hG : grav ≠ 0) :
    (1 / (2 * c)) / Action.gravityPrefactor c grav = coupling c grav := by
  unfold Action.gravityPrefactor coupling
  field_simp [hc, hG, Real.pi_ne_zero]
  <;> ring

/-- Apply the coefficient identity after stationarity and the variational
fundamental lemma have made the actual bulk coefficient vanish. -/
theorem einstein_from_bulk_zero (c grav Λ einstein metric stress : ℝ)
    (hc : c ≠ 0) (hG : grav ≠ 0)
    (stationary : MetricVariation.bulkCoefficient c grav Λ einstein metric stress = 0) :
    einstein + Λ * metric = coupling c grav * stress := by
  have hp : Action.gravityPrefactor c grav ≠ 0 := by
    unfold Action.gravityPrefactor
    exact div_ne_zero (pow_ne_zero _ hc)
      (mul_ne_zero (mul_ne_zero (by norm_num) Real.pi_ne_zero) hG)
  have balanced :
      Action.gravityPrefactor c grav * (einstein + Λ * metric) = stress / (2 * c) :=
    sub_eq_zero.mp stationary
  calc
    einstein + Λ * metric =
        (Action.gravityPrefactor c grav * (einstein + Λ * metric)) /
          Action.gravityPrefactor c grav := by field_simp [hp]
    _ = ((1 / (2 * c)) / Action.gravityPrefactor c grav) * stress := by
      rw [balanced]
      ring
    _ = coupling c grav * stress := by rw [coefficient_ratio c grav hc hG]

theorem lambda_zero (c grav einstein metric stress : ℝ)
    (hc : c ≠ 0) (hG : grav ≠ 0)
    (stationary : MetricVariation.bulkCoefficient c grav 0 einstein metric stress = 0) :
    einstein = coupling c grav * stress := by
  simpa using einstein_from_bulk_zero c grav 0 einstein metric stress hc hG stationary

end

end AEtherFlow.GRBenchmark.EinsteinEquation
