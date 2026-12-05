import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Basic.Real.Basic

set_option autoImplicit false

namespace AffineCompressionCandidate

/-- The angular coefficients are written in u = P² - 1.
This checks the sign of the analytic coefficient on a rational enclosure.
The field equations, stationary chart and physical mode are separate arguments. -/
noncomputable def coefficient (P u η : ℝ) : ℝ :=
  (1-η)^2 * ((4-2*u-3*u^2)/(2*(2-u))) +
  2*η*(1-η) * ((16-12*u^2-u^3)/(8*P*(2-u))) + η^2

theorem coefficient_lower (P u η : ℝ)
    (hp : 1 ≤ P) (hP : P ≤ 7/6)
    (hu : 0 ≤ u) (hU : u ≤ 13/36)
    (hη : 0 ≤ η) (hη' : η ≤ 1) :
    (7/10 : ℝ) < coefficient P u η := by
  have Ppos : 0 < P := by linarith
  have Dpos : 0 < 2-u := by linarith
  have hu2 : u^2 ≤ (13/36 : ℝ)^2 := by
    nlinarith only [mul_nonneg (sub_nonneg.mpr hU)
      (show 0 ≤ 13/36+u by linarith)]
  have hu3 : u^3 ≤ (13/36 : ℝ)^3 := by
    nlinarith only [mul_nonneg (sub_nonneg.mpr hU)
      (show 0 ≤ (13/36 : ℝ)^2 + (13/36 : ℝ)*u + u^2 by positivity)]
  have A : (7/10 : ℝ) < (4-2*u-3*u^2)/(2*(2-u)) := by
    apply (lt_div_iff₀ (by positivity)).mpr
    nlinarith only [hu,hU,hu2]
  have B : (7/10 : ℝ) < (16-12*u^2-u^3)/(8*P*(2-u)) := by
    apply (lt_div_iff₀ (by positivity)).mpr
    have pu : 0 ≤ P*u := mul_nonneg (le_of_lt Ppos) hu
    nlinarith only [hP,pu,hu2,hu3]
  have w1 : 0 ≤ (1-η)^2 := sq_nonneg _
  have w2 : 0 ≤ 2*η*(1-η) :=
    mul_nonneg (by positivity) (sub_nonneg.mpr hη')
  have T1 := mul_nonneg w1 (sub_nonneg.mpr A.le)
  have T2 := mul_nonneg w2 (sub_nonneg.mpr B.le)
  unfold coefficient
  by_cases e : η = 0
  · simpa only [e, sub_zero, one_pow, one_mul, mul_zero, zero_mul, zero_pow (by decide : 2 ≠ 0), add_zero] using A
  · have pos : 0 < η := lt_of_le_of_ne hη (Ne.symm e)
    have T3 : 0 < η^2 := by positivity
    nlinarith only [T1,T2,T3]

end AffineCompressionCandidate

#print axioms AffineCompressionCandidate.coefficient_lower
