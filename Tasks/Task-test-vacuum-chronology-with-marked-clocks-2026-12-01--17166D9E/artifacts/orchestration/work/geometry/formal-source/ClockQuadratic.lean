import Mathlib.Data.Real.Basic
import Mathlib.Tactic.LinearCombination

namespace ClockQuadratic

/-- Three ordered real samples at one value fix all three quadratic coefficients. -/
theorem three_readings (a b c x y z : ℝ) (hxy : x < y) (hyz : y < z)
    (px : a * x ^ 2 + b * x + c = 1) (py : a * y ^ 2 + b * y + c = 1)
    (pz : a * z ^ 2 + b * z + c = 1) : a = 0 ∧ b = 0 ∧ c = 1 := by
  have factor (s t : ℝ) (ps : a * s ^ 2 + b * s + c = 1)
      (pt : a * t ^ 2 + b * t + c = 1) :
      (s - t) * (a * (s + t) + b) = 0 := by
    linear_combination ps - pt
  have left : a * (x + y) + b = 0 :=
    (mul_eq_zero.mp (factor x y px py)).resolve_left (sub_ne_zero.mpr (ne_of_lt hxy))
  have right : a * (y + z) + b = 0 :=
    (mul_eq_zero.mp (factor y z py pz)).resolve_left (sub_ne_zero.mpr (ne_of_lt hyz))
  have product : a * (x - z) = 0 := by linear_combination left - right
  have ha : a = 0 :=
    (mul_eq_zero.mp product).resolve_right (sub_ne_zero.mpr (ne_of_lt (lt_trans hxy hyz)))
  have hb : b = 0 := by simpa [ha] using left
  have hc : c = 1 := by simpa [ha, hb] using px
  exact ⟨ha, hb, hc⟩

#print axioms three_readings

end ClockQuadratic
