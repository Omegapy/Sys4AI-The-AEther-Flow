import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace MagneticInterpolation

/-- Bernstein form of the numerator controlling the axial material derivative. -/
noncomputable def numerator (P η : ℝ) : ℝ :=
  let y := P^2
  let b₀ := (3 + 4*y - 3*y^2) / (2*(3-y))
  let b₁ := (5 + 21*y - 9*y^2 - y^3) / (8*P*(3-y))
  η * ((1-η)^2*b₀ + 2*η*(1-η)*b₁ + η^2)

/-- Positive on the whole weak-field parameter rectangle after excluding η=0. -/
theorem positive_numerator (P η : ℝ) (hP : 1 ≤ P) (hP' : P ≤ 5/4)
    (hη : 0 < η) (hη' : η ≤ 1) : 0 < numerator P η := by
  have hP0 : 0 < P := by linarith
  let y := P^2
  have hy : 1 ≤ y := by
    dsimp [y]
    nlinarith [mul_nonneg (sub_nonneg.mpr hP) (show 0 ≤ P+1 by linarith)]
  have hy' : y ≤ 25/16 := by
    dsimp [y]
    nlinarith [mul_nonneg (sub_nonneg.mpr hP') (show 0 ≤ 5/4+P by linarith)]
  have hdelta : 0 ≤ 25/16 - y := by linarith
  have hleft : 0 < 3*(25/16+y)-4 := by linarith
  have hright : 0 < (25/16)^2 + (25/16)*y + y^2 + 9*(25/16+y) - 21 := by
    nlinarith [sq_nonneg y]
  have hf₀ : 0 < 3+4*y-3*y^2 := by
    nlinarith [mul_nonneg hdelta (le_of_lt hleft)]
  have hf₁ : 0 < 5+21*y-9*y^2-y^3 := by
    nlinarith [mul_nonneg hdelta (le_of_lt hright)]
  have hden : 0 < 3-y := by linarith
  have hb₀ : 0 < (3+4*y-3*y^2)/(2*(3-y)) := div_pos hf₀ (by positivity)
  have hb₁ : 0 < (5+21*y-9*y^2-y^3)/(8*P*(3-y)) := div_pos hf₁ (by positivity)
  have hrem : 0 ≤ 1-η := by linarith
  change 0 < η*((1-η)^2*((3+4*y-3*y^2)/(2*(3-y))) +
    2*η*(1-η)*((5+21*y-9*y^2-y^3)/(8*P*(3-y)))+η^2)
  exact mul_pos hη (add_pos_of_nonneg_of_pos
    (add_nonneg (mul_nonneg (sq_nonneg _) (le_of_lt hb₀))
      (mul_nonneg (mul_nonneg (by positivity) hrem) (le_of_lt hb₁)))
    (sq_pos_of_pos hη))

/-- Given the positive common chart factors, its exact speed quotient is negative. -/
theorem negative_axial_quotient (P η z M f D f₁ f₂ : ℝ)
    (hP : 1 ≤ P) (hP' : P ≤ 5/4) (hη : 0 < η) (hη' : η ≤ 1)
    (hz : 0 < z) (hM : 0 < M) (hf : 0 < f) (hD : 0 < D)
    (h₁ : 0 < f₁) (h₂ : 0 ≤ f₂) :
    -(2*z^2*numerator P η)/(M*(4*f*D + z*D*f₁ + 3*z*f*(f₁+2*z*f₂))) < 0 := by
  have hn := positive_numerator P η hP hP' hη hη'
  exact div_neg_of_neg_of_pos (neg_neg_of_pos (by positivity)) (by positivity)

end MagneticInterpolation
