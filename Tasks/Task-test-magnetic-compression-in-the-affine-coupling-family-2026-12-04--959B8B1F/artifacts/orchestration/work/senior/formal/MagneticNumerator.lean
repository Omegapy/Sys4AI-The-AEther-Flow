/- The following coefficient declaration and proof are retained from the affine investigator, Coefficient.lean, SHA-256 a7d90997869d90cf67b2ec38312505f569fac951e7458e5364795ace7e181fbc. The subsequent namespace is the senior synthesis. -/
import Mathlib.Tactic.FieldSimp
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


namespace MagneticCompressionSynthesis

noncomputable def z (P : ℝ) : ℝ := 2*(P^2-1)/(P^2+1)^2
noncomputable def f (P η : ℝ) : ℝ :=
  (1-η)*(4*P^3/(P^2+1)^2)+η*(1+z P)
noncomputable def f₁ (P η : ℝ) : ℝ := (1-η)*P+η
noncomputable def f₂ (P η : ℝ) : ℝ :=
  (1-η)*(P^2+1)^3/(4*P*(3-P^2))

/-- The unfactored numerator in the negative of the axial squared speed.
The physical speed is -z² N / (M E), with M, E positive on the regular chart.
The definitions f₁ and f₂ give the physical z-derivatives on that chart;
Lean here treats them as explicit real functions. -/
noncomputable def numerator (P η : ℝ) : ℝ :=
  (f₁ P η)^2*(f P η-z P*f₁ P η) -
    f P η*f₂ P η*(f P η-3*z P*f₁ P η)

/-- The selected target includes the end points of the P enclosure.
Physical weak nonzero bias gives P>1. The theorem uses no field, gauge,
hyperbolicity, or positivity hypothesis about the numerator itself. -/
theorem weakNumerator_pos (P η : ℝ)
    (hp : 1 ≤ P) (hP : P ≤ 7/6) (he : 0 < η) (hE : η ≤ 1) :
    0 < numerator P η := by
  have ppos : 0 < P := by linarith
  have ps : P^2 ≤ (7/6 : ℝ)^2 := by
    nlinarith only [mul_nonneg (sub_nonneg.mpr hP)
      (show 0 ≤ 7/6+P by linarith)]
  have hu : 0 ≤ P^2 - 1 := by
    nlinarith only [mul_nonneg (sub_nonneg.mpr hp)
      (show 0 ≤ P+1 by linarith)]
  have hU : P^2 - 1 ≤ 13/36 := by nlinarith only [ps]
  have dplus : P^2+1 ≠ 0 := by positivity
  have dminus : 3-P^2 ≠ 0 := by nlinarith only [ps]
  have daux : 2 - (P^2-1) = 3-P^2 := by ring
  have identity : numerator P η =
      η * AffineCompressionCandidate.coefficient P (P^2-1) η := by
    unfold numerator f f₁ f₂ z AffineCompressionCandidate.coefficient
    rw [daux]
    field_simp [dplus,dminus,ne_of_gt ppos]
    ring
  have lower := AffineCompressionCandidate.coefficient_lower
    P (P^2-1) η hp hP hu hU he.le hE
  rw [identity]
  exact mul_pos he (by linarith)

end MagneticCompressionSynthesis

#print axioms MagneticCompressionSynthesis.weakNumerator_pos
