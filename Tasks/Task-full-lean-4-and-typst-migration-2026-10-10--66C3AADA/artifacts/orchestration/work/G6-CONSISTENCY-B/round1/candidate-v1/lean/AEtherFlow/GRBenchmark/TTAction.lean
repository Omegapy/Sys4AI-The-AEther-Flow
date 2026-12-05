import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.MeasureTheory.Integral.Bochner.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace AEtherFlow.GRBenchmark.TTAction

open MeasureTheory

noncomputable section

/-- A single component of the time-space reduced action. The positive norms
in the paper sum over the TT components and spatial derivatives. -/
def componentLagrangian (c A velocity grad : ℝ) : ℝ :=
  A * (velocity ^ 2 - c ^ 2 * grad ^ 2)

/-- With d⁴x = c dt d³x the length-coordinate integrand has the same normalization
as the time-space integrand. The Einstein-Hilbert expansion and gauge reduction
that supply the integrand are separate obligations. -/
theorem length_to_time_space (c pi G kinetic gradient : ℝ) (hc : c ≠ 0)
    (hp : pi ≠ 0) (hG : G ≠ 0) :
    c * (c ^ 3 / (64 * pi * G) * (kinetic / c ^ 2 - gradient)) =
      (c ^ 2 / (64 * pi * G)) * (kinetic - c ^ 2 * gradient) := by
  field_simp [hc, hp, hG] <;> ring

/-- Differentiate the reduced one-component Lagrangian with respect to velocity. -/
theorem momentum_derivative (c A velocity grad : ℝ) :
    HasDerivAt (fun v : ℝ => componentLagrangian c A v grad) (2 * A * velocity) velocity := by
  have hpow := (hasDerivAt_id velocity).pow 2
  have h := (hpow.sub_const (c ^ 2 * grad ^ 2)).const_mul A
  convert h using 1 <;> simp [componentLagrangian] <;> ring

/-- Legendre transform of the reduced quadratic density. This is not a local
stress tensor for nonlinear gravity. -/
theorem component_hamiltonian (c A velocity grad : ℝ) :
    (2 * A * velocity) * velocity - componentLagrangian c A velocity grad =
      A * (velocity ^ 2 + c ^ 2 * grad ^ 2) := by
  unfold componentLagrangian
  ring

theorem physical_prefactor_positive (c pi G : ℝ) (hc : 0 < c) (hp : 0 < pi)
    (hG : 0 < G) : 0 < c ^ 2 / (64 * pi * G) :=
  div_pos (pow_pos hc _) (mul_pos (mul_pos (by norm_num) hp) hG)

theorem component_energy_terms (c A velocity grad : ℝ) (hA : 0 ≤ A) :
    0 ≤ A * velocity ^ 2 ∧ 0 ≤ A * (c ^ 2 * grad ^ 2) :=
  ⟨mul_nonneg hA (sq_nonneg velocity), mul_nonneg hA (mul_nonneg (sq_nonneg c) (sq_nonneg grad))⟩

/-- Integrate the two nonnegative reduced-sector densities over the selected
spatial measure. Integrability of actual tensor fields belongs to the domain. -/
theorem integrated_energy_nonnegative {X : Type*} [MeasurableSpace X] (μ : Measure X)
    (c A : ℝ) (velocity grad : X → ℝ) (hA : 0 ≤ A)
    (_hv : Integrable (fun x => A * velocity x ^ 2) μ)
    (_hg : Integrable (fun x => A * (c ^ 2 * grad x ^ 2)) μ) :
    0 ≤ (∫ x, A * velocity x ^ 2 ∂μ) ∧ 0 ≤ (∫ x, A * (c ^ 2 * grad x ^ 2) ∂μ) := by
  exact ⟨integral_nonneg (fun x => (component_energy_terms c A (velocity x) (grad x) hA).1),
    integral_nonneg (fun x => (component_energy_terms c A (velocity x) (grad x) hA).2)⟩

end

end AEtherFlow.GRBenchmark.TTAction
