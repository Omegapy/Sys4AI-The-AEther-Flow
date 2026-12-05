import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace AEtherFlow.GRBenchmark.LocalMeasurements

/-- Squared interval for temporal and spatial increments in the adopted local orthonormal frame. -/
def tangentIntervalSquared (c dt distance : ℝ) : ℝ :=
  -(c * dt) ^ 2 + distance ^ 2

/-- R02. Positive local time and nonnegative measured distance fix the null-speed branch. -/
theorem measuredNullSpeed (c dt distance : ℝ) (hc : 0 < c) (ht : 0 < dt)
    (hDistance : 0 ≤ distance) (hNull : tangentIntervalSquared c dt distance = 0) :
    distance / dt = c := by
  change -(c * dt) ^ 2 + distance ^ 2 = 0 at hNull
  have hSquare : distance * distance = (c * dt) * (c * dt) := by
    nlinarith only [hNull]
  have hLength : distance = c * dt :=
    (mul_self_inj_of_nonneg hDistance (mul_nonneg hc.le ht.le)).mp hSquare
  exact (div_eq_iff ht.ne').mpr hLength

/-- R08. A future-directed massive clock uses the nonnegative root of the tangent-space interval.
The speed is the spatial distance per unit local time in this frame. -/
theorem clockFromTangent (c dt distance duration : ℝ) (hc : 0 < c) (ht : 0 < dt)
    (hDistance : 0 ≤ distance) (hSubLuminal : distance / dt < c) (hDuration : 0 ≤ duration)
    (hMetric : tangentIntervalSquared c dt distance = -(c * duration) ^ 2) :
    duration = dt * Real.sqrt (1 - (distance / dt) ^ 2 / c ^ 2) := by
  let speed := distance / dt
  have hSpeed : 0 ≤ speed := div_nonneg hDistance ht.le
  have hRadicand : 0 ≤ 1 - speed ^ 2 / c ^ 2 :=
    sub_nonneg.mpr ((div_lt_iff₀ (pow_pos hc 2)).mpr
      ((one_mul (c ^ 2)).symm ▸ (sq_lt_sq₀ hSpeed hc.le).mpr hSubLuminal)).le
  change -(c * dt) ^ 2 + distance ^ 2 = -(c * duration) ^ 2 at hMetric
  have hMetricSquares : (c * duration) ^ 2 = (c * dt) ^ 2 - distance ^ 2 := by
    have hNegated := (congrArg (fun x : ℝ => -x) hMetric).symm
    change -(-(c * duration) ^ 2) = -(-(c * dt) ^ 2 + distance ^ 2) at hNegated
    rw [neg_neg, neg_add_rev, neg_neg, add_comm, ← sub_eq_add_neg] at hNegated
    exact hNegated
  rw [mul_pow, mul_pow] at hMetricSquares
  have hDuration : duration ^ 2 = dt ^ 2 - distance ^ 2 / c ^ 2 := by
    have hDivided := congrArg (fun x : ℝ => x / c ^ 2) hMetricSquares
    change c ^ 2 * duration ^ 2 / c ^ 2 = (c ^ 2 * dt ^ 2 - distance ^ 2) / c ^ 2 at hDivided
    rw [sub_div, mul_div_cancel_left₀ _ (pow_ne_zero 2 hc.ne'),
      mul_div_cancel_left₀ _ (pow_ne_zero 2 hc.ne')] at hDivided
    exact hDivided
  have hScaled : dt ^ 2 * (speed ^ 2 / c ^ 2) = distance ^ 2 / c ^ 2 := by
    change dt ^ 2 * ((distance / dt) ^ 2 / c ^ 2) = distance ^ 2 / c ^ 2
    rw [mul_div, div_pow, mul_div_cancel₀ _ (pow_ne_zero 2 ht.ne')]
  change duration = dt * Real.sqrt (1 - speed ^ 2 / c ^ 2)
  apply (sq_eq_sq₀ hDuration (mul_nonneg ht.le (Real.sqrt_nonneg _))).mp
  rw [mul_pow, Real.sq_sqrt hRadicand, mul_sub, mul_one, hScaled]
  exact hDuration

theorem nullExample : tangentIntervalSquared 2 1 2 = 0 ∧ (2 : ℝ) / 1 = 2 := by
  constructor
  · unfold tangentIntervalSquared
    ring
  · exact div_one 2

theorem restClockExample :
    tangentIntervalSquared 2 1 0 = -(2 * 1 : ℝ) ^ 2 ∧
    (1 : ℝ) = 1 * Real.sqrt (1 - (0 / 1 : ℝ) ^ 2 / 2 ^ 2) := by
  constructor
  · unfold tangentIntervalSquared
    ring
  · simp

end AEtherFlow.GRBenchmark.LocalMeasurements
