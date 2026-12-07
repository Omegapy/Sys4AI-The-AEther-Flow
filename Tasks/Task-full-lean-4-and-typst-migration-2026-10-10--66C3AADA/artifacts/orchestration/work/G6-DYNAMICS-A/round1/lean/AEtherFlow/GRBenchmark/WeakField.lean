import AEtherFlow.GRBenchmark.EinsteinEquation
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace AEtherFlow.GRBenchmark.WeakField

open EinsteinEquation

/-- In the selected chart the supplied leading time-time equation has
Einstein coefficient 2 ΔΦ/c² and stress ρc². This proves the conversion
to the Poisson coefficient, conditional on those geometric inputs. -/
theorem poisson_coefficient (c grav laplacian density : ℝ) (hc : c ≠ 0)
    (timeTime : 2 * laplacian / c ^ 2 = coupling c grav * (density * c ^ 2)) :
    laplacian = 4 * Real.pi * grav * density := by
  have scaled := congrArg (fun x : ℝ => (c ^ 2 / 2) * x) timeTime
  dsimp at scaled
  unfold coupling at scaled
  convert scaled using 1 <;> field_simp [hc] <;> ring

theorem time_coordinate_conversion (c potential dt : ℝ) :
    -(1 + 2 * potential / c ^ 2) * (c * dt) ^ 2 =
      -(1 + 2 * potential / c ^ 2) * c ^ 2 * dt ^ 2 := by
  ring

/-- The comparison is informative where the potential coefficient is
nonzero. Equality on the zero-potential configuration alone is insufficient. -/
theorem ppn_gamma (c potential gamma : ℝ) (hc : c ≠ 0) (hΦ : potential ≠ 0)
    (coefficient : 1 - 2 * gamma * potential / c ^ 2 = 1 - 2 * potential / c ^ 2) :
    gamma = 1 := by
  field_simp [hc] at coefficient
  have identity : gamma * potential = 1 * potential := by linarith
  exact mul_right_cancel₀ hΦ identity

/-- Per-component error propagation under explicit connection and
coordinate-time motion bounds. The geometric estimates supply the two
budgets; the source scale is c² ε²/L for their sum. -/
theorem acceleration_remainder (c connection gradient correction acceleration : ℝ)
    (connectionBudget motionBudget : ℝ)
    (coordinateEquation : acceleration = -(c ^ 2 * connection) + correction)
    (connectionError : |c ^ 2 * connection - gradient| ≤ connectionBudget)
    (motionError : |correction| ≤ motionBudget) :
    |acceleration + gradient| ≤ connectionBudget + motionBudget := by
  have identity : acceleration + gradient = -(c ^ 2 * connection - gradient) + correction := by
    rw [coordinateEquation]
    ring
  rw [identity]
  calc
    |-(c ^ 2 * connection - gradient) + correction| ≤
        |-(c ^ 2 * connection - gradient)| + |correction| := abs_add_le _ _
    _ ≤ connectionBudget + motionBudget := by
      rw [abs_neg]
      exact add_le_add connectionError motionError

end AEtherFlow.GRBenchmark.WeakField
