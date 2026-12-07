import AEtherFlow.GRBenchmark.EinsteinEquation
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace AEtherFlow.GRBenchmark.WeakField

open EinsteinEquation

open scoped BigOperators

noncomputable section

/-- Spatial second derivative data of the Newtonian potential at an event.
The static isotropic first-order metric has no mixed covariant components. -/
def staticMetricSecondJet (c : ℝ) (hessian : Fin 3 → Fin 3 → ℝ)
    (a b : Fin 3) (μ ν : Fin 4) : ℝ :=
  if μ = ν then -2 * hessian a b / c ^ 2 else 0

def spatialLaplacian (hessian : Fin 3 → Fin 3 → ℝ) : ℝ :=
  ∑ a, hessian a a

/-- The retained Minkowski trace has a negative time component. -/
def etaTraceSecondJet (c : ℝ) (hessian : Fin 3 → Fin 3 → ℝ) (a b : Fin 3) : ℝ :=
  -staticMetricSecondJet c hessian a b 0 0 +
    ∑ i : Fin 3, staticMetricSecondJet c hessian a b i.succ i.succ

/-- The static 00 component of the linearized Ricci expression. -/
def linearizedRicci00 (c : ℝ) (hessian : Fin 3 → Fin 3 → ℝ) : ℝ :=
  -(∑ a : Fin 3, staticMetricSecondJet c hessian a a 0 0) / 2

/-- The scalar linearized Ricci expression uses the double divergence
of raised spatial components and the Laplacian of the Minkowski trace. -/
def linearizedRicciScalar (c : ℝ) (hessian : Fin 3 → Fin 3 → ℝ) : ℝ :=
  (∑ a : Fin 3, ∑ b : Fin 3, staticMetricSecondJet c hessian a b a.succ b.succ) -
    ∑ a : Fin 3, etaTraceSecondJet c hessian a a

theorem static_isotropic_ricci00 (c : ℝ) (hessian : Fin 3 → Fin 3 → ℝ) :
    linearizedRicci00 c hessian = spatialLaplacian hessian / c ^ 2 := by
  simp [linearizedRicci00, spatialLaplacian, staticMetricSecondJet,
    Fin.sum_univ_succ, Fin.sum_univ_zero]
  <;> ring

theorem static_isotropic_ricci_scalar (c : ℝ) (hessian : Fin 3 → Fin 3 → ℝ) :
    linearizedRicciScalar c hessian = 2 * spatialLaplacian hessian / c ^ 2 := by
  simp [linearizedRicciScalar, etaTraceSecondJet, spatialLaplacian, staticMetricSecondJet,
    Fin.sum_univ_succ, Fin.sum_univ_zero]
  <;> ring

theorem static_isotropic_einstein00 (c : ℝ) (hessian : Fin 3 → Fin 3 → ℝ) :
    linearizedRicci00 c hessian + linearizedRicciScalar c hessian / 2 =
      2 * spatialLaplacian hessian / c ^ 2 := by
  rw [static_isotropic_ricci00, static_isotropic_ricci_scalar]
  ring

/-- Static first-order connection formula with the Minkowski inverse in
the spatial slots. The input is the spatial derivative of the potential. -/
def linearizedConnection00 (c : ℝ) (gradient : Fin 3 → ℝ) (i : Fin 3) : ℝ :=
  -(-2 * gradient i / c ^ 2) / 2

theorem static_connection_00 (c : ℝ) (gradient : Fin 3 → ℝ) (i : Fin 3) :
    linearizedConnection00 c gradient i = gradient i / c ^ 2 := by
  unfold linearizedConnection00
  ring

theorem leading_time_time_acceleration (c : ℝ) (gradient : Fin 3 → ℝ)
    (i : Fin 3) (hc : c ≠ 0) :
    -(c ^ 2 * linearizedConnection00 c gradient i) = -gradient i := by
  rw [static_connection_00]
  field_simp [hc]

end

/-- In the selected chart the supplied leading time-time equation has
Einstein coefficient 2 ΔΦ/c² and stress ρc². This proves the conversion
to the Poisson coefficient, conditional on those geometric inputs. -/
theorem poisson_coefficient (c grav laplacian density : ℝ) (hc : c ≠ 0)
    (timeTime : 2 * laplacian / c ^ 2 = coupling c grav * (density * c ^ 2)) :
    laplacian = 4 * Real.pi * grav * density := by
  calc
    laplacian = (c ^ 2 / 2) * (2 * laplacian / c ^ 2) := by
      field_simp [hc] <;> ring
    _ = (c ^ 2 / 2) * (coupling c grav * (density * c ^ 2)) := by
      rw [timeTime]
    _ = 4 * Real.pi * grav * density := by
      unfold coupling
      field_simp [hc] <;> ring

theorem poisson_from_static_isotropic_jet
    (c grav density : ℝ) (hessian : Fin 3 → Fin 3 → ℝ) (hc : c ≠ 0)
    (leadingFieldEquation : linearizedRicci00 c hessian + linearizedRicciScalar c hessian / 2 =
      coupling c grav * (density * c ^ 2)) :
    spatialLaplacian hessian = 4 * Real.pi * grav * density := by
  rw [static_isotropic_einstein00] at leadingFieldEquation
  exact poisson_coefficient c grav (spatialLaplacian hessian) density hc leadingFieldEquation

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
