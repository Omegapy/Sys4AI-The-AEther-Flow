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
  have hs : 0 ≤ speed := div_nonneg hDistance ht.le
  have hlt : speed < c := hSubLuminal
  have hsSquare : speed ^ 2 < c ^ 2 := by
    nlinarith only [mul_pos (sub_pos.mpr hlt) (add_pos_of_nonneg_of_pos hs hc)]
  have hRatio : speed ^ 2 / c ^ 2 < 1 :=
    (div_lt_iff₀ (pow_pos hc 2)).mpr (by simpa using hsSquare)
  have hRoot : 0 ≤ 1 - speed ^ 2 / c ^ 2 := sub_nonneg.mpr hRatio.le
  have hDistanceEq : distance = speed * dt :=
    (div_eq_iff ht.ne').mp (show distance / dt = speed from rfl)
  have hDurationSq : duration ^ 2 = dt ^ 2 * (1 - speed ^ 2 / c ^ 2) := by
    unfold tangentIntervalSquared at hMetric
    rw [hDistanceEq] at hMetric
    have hCleared : duration ^ 2 * c ^ 2 = dt ^ 2 * (c ^ 2 - speed ^ 2) := by
      nlinarith only [hMetric]
    calc
      duration ^ 2 = (duration ^ 2 * c ^ 2) / c ^ 2 := by
        field_simp [hc.ne']
      _ = dt ^ 2 * (1 - speed ^ 2 / c ^ 2) := by
        rw [hCleared]
        field_simp [hc.ne'] <;> ring
  change duration = dt * Real.sqrt (1 - speed ^ 2 / c ^ 2)
  apply (mul_self_inj_of_nonneg hDuration (mul_nonneg ht.le (Real.sqrt_nonneg _))).mp
  calc
    duration * duration = duration ^ 2 := by ring
    _ = dt ^ 2 * (1 - speed ^ 2 / c ^ 2) := hDurationSq
    _ = (dt * Real.sqrt (1 - speed ^ 2 / c ^ 2)) *
        (dt * Real.sqrt (1 - speed ^ 2 / c ^ 2)) := by
      rw [show (dt * Real.sqrt (1 - speed ^ 2 / c ^ 2)) *
          (dt * Real.sqrt (1 - speed ^ 2 / c ^ 2)) =
          dt ^ 2 * (Real.sqrt (1 - speed ^ 2 / c ^ 2)) ^ 2 by ring, Real.sq_sqrt hRoot]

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
