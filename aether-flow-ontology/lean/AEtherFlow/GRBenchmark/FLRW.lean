import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace AEtherFlow.GRBenchmark.FLRW

/-- Logarithmic derivative of the comoving volume density a³ times the
time-independent coordinate factor. -/
theorem volume_rate (a : ℝ → ℝ) (aDot t K : ℝ)
    (da : HasDerivAt a aDot t) (ha : a t ≠ 0) (hK : K ≠ 0) :
    deriv (fun s => a s ^ 3 * K) t / (a t ^ 3 * K) = 3 * (aDot / a t) := by
  have powerRule := HasDerivAt.pow da (3 : ℕ)
  have constantRule := HasDerivAt.mul_const powerRule K
  have volumeDerivative := HasDerivAt.deriv constantRule
  change deriv (fun s => a s ^ 3 * K) t = _ at volumeDerivative
  rw [volumeDerivative]
  field_simp [ha, hK]
  <;> ring

/-- This pointwise derivative identity uses the named derivative of the
reciprocal scale factor. -/
theorem expansion_derivative (a aDot : ℝ → ℝ) (aDDot t : ℝ)
    (reciprocal : HasDerivAt (fun s => (a s)⁻¹) (-(aDot t) / (a t) ^ 2) t)
    (dda : HasDerivAt aDot aDDot t) (ha : a t ≠ 0) :
    deriv (fun s => 3 * (aDot s / a s)) t + (3 * (aDot t / a t)) ^ 2 / 3 =
      3 * (aDDot / a t) := by
  have expression : (fun s => 3 * (aDot s / a s)) =
      (fun s => 3 * (aDot s * (a s)⁻¹)) := by
    funext s
    rw [div_eq_mul_inv]
  have productRule := HasDerivAt.mul dda reciprocal
  have scalarRule := HasDerivAt.const_mul (3 : ℝ) productRule
  have expansionDerivative := HasDerivAt.deriv scalarRule
  change deriv (fun s => 3 * (aDot s * (a s)⁻¹)) t = _ at expansionDerivative
  rw [expression, expansionDerivative]
  field_simp [ha]
  <;> ring

/-- Contract the trace-reversed equation in the exact comoving perfect-fluid
model, with g(u,u)=-c². -/
theorem fluid_ricci (c G rho p Lambda ric : ℝ) (hc : c ≠ 0)
    (contraction : ric = (8 * Real.pi * G / c ^ 4) *
      (rho * c ^ 4 - (-rho * c ^ 2 + 3 * p) * (-(c ^ 2)) / 2) + Lambda * (-(c ^ 2))) :
    ric = 4 * Real.pi * G * (rho + 3 * p / c ^ 2) - Lambda * c ^ 2 := by
  rw [contraction]
  field_simp [hc]
  <;> ring

theorem energy_balance (c density densityDot p H : ℝ) (hc : c ≠ 0)
    (projectedConservation : c ^ 2 * densityDot + (3 * H) * (c ^ 2 * density + p) = 0) :
    densityDot + 3 * H * (density + p / c ^ 2) = 0 := by
  have cleared : c ^ 2 * (densityDot + 3 * H * (density + p / c ^ 2)) = 0 := by
    calc
      _ = c ^ 2 * densityDot + (3 * H) * (c ^ 2 * density + p) := by
        field_simp [hc]
        <;> ring
      _ = 0 := projectedConservation
  exact (mul_eq_zero.mp cleared).resolve_left (pow_ne_zero 2 hc)

end AEtherFlow.GRBenchmark.FLRW
