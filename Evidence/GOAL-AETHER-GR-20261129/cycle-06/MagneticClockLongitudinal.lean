import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith

namespace MagneticClockLongitudinal

noncomputable def speedSquared (x : ℝ) : ℝ :=
  -((x ^ 2 - 1) ^ 2) / (3 * x ^ 4 + 6 * x ^ 2 - 1)

noncomputable def clockRateSquared (x : ℝ) : ℝ := (x ^ 2 + 1) / (2 * x)

theorem speedSquared_negative {x : ℝ} (hx : 1 < x) : speedSquared x < 0 := by
  have hsum : 0 < x + 1 := by linarith
  have hsquare : 1 < x ^ 2 := by
    nlinarith [mul_pos (sub_pos.mpr hx) hsum]
  have hden : 0 < 3 * x ^ 4 + 6 * x ^ 2 - 1 := by
    nlinarith [sq_nonneg (x ^ 2)]
  exact div_neg_of_neg_of_pos (neg_lt_zero.mpr (sq_pos_of_pos (sub_pos.mpr hsquare))) hden

theorem clockRateSquared_gt_one {x : ℝ} (hx : 1 < x) : 1 < clockRateSquared x := by
  have hden : 0 < 2 * x := by linarith
  apply (lt_div_iff₀ hden).2
  nlinarith [sq_pos_of_pos (sub_pos.mpr hx)]

theorem no_real_frequency {x k : ℝ} (hx : 1 < x) (hk : 0 < k) (frequency : ℝ) :
    frequency ^ 2 ≠ k ^ 2 * speedSquared x := by
  have h := mul_neg_of_pos_of_neg (sq_pos_of_pos hk) (speedSquared_negative hx)
  exact ne_of_gt (lt_of_lt_of_le h (sq_nonneg frequency))

end MagneticClockLongitudinal

#print axioms MagneticClockLongitudinal.speedSquared_negative
#print axioms MagneticClockLongitudinal.clockRateSquared_gt_one
#print axioms MagneticClockLongitudinal.no_real_frequency
