import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace AEtherFlow.GRBenchmark.FLRW

/-- Logarithmic derivative of the local FLRW volume density a³ times a
time-independent coordinate factor. The spatial metric and that factor
are fixed by the adopted FLRW chart. -/
theorem volume_rate (a : ℝ → ℝ) (aDot t K : ℝ)
    (da : HasDerivAt a aDot t) (ha : a t ≠ 0) (hK : K ≠ 0) :
    deriv (fun s => a s ^ 3 * K) t / (a t ^ 3 * K) = 3 * (aDot / a t) := by
  rw [((da.pow 3).mul_const K).deriv]
  field_simp [ha, hK]
  <;> ring

/-- The derivative identity linking the expansion to scale acceleration. -/
theorem expansion_derivative (a aDot : ℝ → ℝ) (aDDot t : ℝ)
    (da : HasDerivAt a (aDot t) t) (dda : HasDerivAt aDot aDDot t)
    (ha : a t ≠ 0) :
    deriv (fun s => 3 * (aDot s / a s)) t + (3 * (aDot t / a t)) ^ 2 / 3 =
      3 * (aDDot / a t) := by
  rw [((dda.div da ha).const_mul 3).deriv]
  field_simp [ha]
  <;> ring

/-- Trace reversal contracted twice with a velocity of norm -c². The
comoving perfect-fluid contractions are specified by the adopted stress tensor. -/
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
  field_simp [hc]
  convert projectedConservation using 1 <;> ring

end AEtherFlow.GRBenchmark.FLRW
