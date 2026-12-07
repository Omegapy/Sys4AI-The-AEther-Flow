import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

set_option autoImplicit false

namespace AEtherFlow.Finite.MagneticCompression

noncomputable def z (p : ℝ) : ℝ :=
  2 * (p ^ 2 - 1) / (1 + p ^ 2) ^ 2

noncomputable def f (p η : ℝ) : ℝ :=
  (1 - η) * (4 * p ^ 3 / (1 + p ^ 2) ^ 2) + η * (1 + z p)

noncomputable def fZ (p η : ℝ) : ℝ :=
  (1 - η) * p + η

noncomputable def fZZ (p η : ℝ) : ℝ :=
  (1 - η) * (1 + p ^ 2) ^ 3 / (4 * p * (3 - p ^ 2))

noncomputable def numerator (p η : ℝ) : ℝ :=
  (fZ p η) ^ 2 * (f p η - z p * fZ p η) -
    f p η * fZZ p η * (f p η - 3 * z p * fZ p η)

/-- On the selected interval the coordinate u = p² − 1 is between zero and one half. -/
theorem bounds (p : ℝ) (lo : 1 ≤ p) (hi : p ≤ 7 / 6) :
    0 ≤ p ^ 2 - 1 ∧ p ^ 2 - 1 ≤ 1 / 2 := by
  have h0 : (0:ℝ) ≤ p := zero_le_one.trans lo
  have h₁ := pow_le_pow_left₀ (zero_le_one : (0:ℝ) ≤ 1) lo 2
  have h₂ := pow_le_pow_left₀ h0 hi 2
  exact ⟨sub_nonneg.mpr (by simpa only [one_pow] using h₁),
    (sub_le_sub_right h₂ 1).trans (by norm_num)⟩

noncomputable def angular (p u η : ℝ) : ℝ :=
  (1 - η)^2 * ((4 - 2*u - 3*u^2)/(2*(2-u))) +
  2*η*(1 - η) * ((16 - 12*u^2 - u^3)/(8*p*(2-u))) + η^2

/-- The endpoint square gives the strictly positive term for every positive η. -/
theorem angular_pos (p u η : ℝ) (hp : 0 < p) (h0 : 0 ≤ u) (h1 : u ≤ 1 / 2)
    (he : 0 < η) (hE : η ≤ 1) : 0 < angular p u η := by
  have u2 := pow_le_pow_left₀ h0 h1 2
  have u3 := pow_le_pow_left₀ h0 h1 3
  have a : 0 ≤ 4 - 2*u - 3*u^2 := by
    apply sub_nonneg.mpr
    apply le_sub_iff_add_le.mpr
    exact (add_le_add (mul_le_mul_of_nonneg_left u2 (by norm_num : (0:ℝ) ≤ 3))
      (mul_le_mul_of_nonneg_left h1 (by norm_num : (0:ℝ) ≤ 2))).trans (by norm_num)
  have b : 0 ≤ 16 - 12*u^2 - u^3 := by
    apply sub_nonneg.mpr
    apply le_sub_iff_add_le.mpr
    exact (add_le_add u3 (mul_le_mul_of_nonneg_left u2 (by norm_num : (0:ℝ) ≤ 12))).trans
      (by norm_num)
  have d : 0 < 2-u := sub_pos.mpr (h1.trans_lt (by norm_num))
  have e : 0 ≤ 1-η := sub_nonneg.mpr hE
  unfold angular
  apply add_pos_of_nonneg_of_pos _ (pow_pos he 2)
  exact add_nonneg (mul_nonneg (sq_nonneg _) (div_nonneg a (by positivity)))
    (mul_nonneg (mul_nonneg (by positivity) e) (div_nonneg b (by positivity)))

/-- Incremental endpoint value, displacement endpoint value and incremental curvature. -/
noncomputable def inc (p : ℝ) : ℝ := 4*p^3/(1+p^2)^2
noncomputable def disp (p : ℝ) : ℝ := 1+z p
noncomputable def curv (p : ℝ) : ℝ := (1+p^2)^3/(4*p*(3-p^2))

theorem regular_sum (p : ℝ) : 1+p^2 ≠ 0 := by positivity

theorem first_diff (p : ℝ) : inc p-z p*p = 2*p/(1+p^2) := by
  unfold inc z
  field_simp [regular_sum p]
  grind only

theorem third_diff (p : ℝ) (hp : p ≠ 0) (ht : 3-p^2 ≠ 0) :
    curv p * (inc p-3*z p*p) = (1+p^2)/2 := by
  unfold curv inc z
  field_simp [regular_sum p,hp,ht]
  grind only

theorem disp_diff (p : ℝ) (hp : p ≠ 0) (ht : 3-p^2 ≠ 0) :
    curv p * (disp p-3*z p) = (1+p^2)*((p^2-1)^2+4)/(4*p*(3-p^2)) := by
  unfold curv disp z
  field_simp [regular_sum p,hp,ht]
  grind only

theorem pure_inc (p : ℝ) (hp : p ≠ 0) (ht : 3-p^2 ≠ 0) :
    p^2*(inc p-z p*p) - inc p*(curv p*(inc p-3*z p*p)) = 0 := by
  rw [first_diff, third_diff p hp ht]
  unfold inc
  field_simp [regular_sum p]
  grind only

noncomputable def aCoeff (u : ℝ) : ℝ := (4-2*u-3*u^2)/(2*(2-u))
noncomputable def bCoeff (p u : ℝ) : ℝ := (16-12*u^2-u^3)/(8*p*(2-u))

/-- Cancel only the denominators in a single product before adding coefficients. -/
theorem reduce_inc_product (p d h k : ℝ) (hp : p ≠ 0) (hd : d ≠ 0) (hh : h ≠ 0) :
    (4*p^3/d^2)*(d*k/(4*p*h)) = p^2*k/(d*h) := by
  field_simp [hp,hd,hh]
  grind only

theorem reduce_disp_half (d u : ℝ) (hd : d ≠ 0) :
    (1+2*u/d^2)*(d/2) = (d^2+2*u)/(2*d) := by
  field_simp [hd]
  grind only

theorem reduce_disp_product (p d h k u : ℝ) (hp : p ≠ 0) (hd : d ≠ 0) (hh : h ≠ 0) :
    (1+2*u/d^2)*(d*k/(4*p*h)) = ((d^2+2*u)*k)/(4*p*h*d) := by
  field_simp [hp,hd,hh]
  grind only

theorem twice_div (p d : ℝ) : 2*p*(2*p/d) = 4*p^2/d := by
  simp only [div_eq_mul_inv]
  ring

/-- Both coefficient checks use an ordinary polynomial identity after multiplication
by a nonzero common denominator. The slots v, x, y, z and q are numerators. -/
theorem clear_first (v x y z q d h : ℝ) (hd : d ≠ 0) (hh : h ≠ 0)
    (cert : v*(2*d*h) + x*(2*h) - (2*y+z*h) = q*d) :
    v + x/d - (y/(d*h)+z/(2*d)) = q/(2*h) := by
  field_simp [hd,hh]
  grind only

theorem clear_second (v x y q d p h : ℝ) (hp : p ≠ 0) (hd : d ≠ 0) (hh : h ≠ 0)
    (cert : v*(4*p*h*d) + x*(4*p*h) - y = q*d) :
    v + x/d - y/(4*p*h*d) = 2*(q/(8*p*h)) := by
  field_simp [hp,hd,hh]
  grind only

theorem mixed_inc (p : ℝ) (hp : p ≠ 0) (ht : 3-p^2 ≠ 0) :
    p^2 + 2*p*(inc p-z p*p) -
      (inc p*(curv p*(disp p-3*z p)) + disp p*(curv p*(inc p-3*z p*p))) =
      aCoeff (p^2-1) := by
  rw [first_diff, disp_diff p hp ht, third_diff p hp ht]
  unfold inc disp z aCoeff
  rw [show 2-(p^2-1)=3-p^2 by ring, twice_div,
      reduce_inc_product _ _ _ _ hp (regular_sum p) ht, reduce_disp_half _ _ (regular_sum p)]
  apply clear_first _ _ _ _ _ _ _ (regular_sum p) ht
  grind only

theorem mixed_disp (p : ℝ) (hp : p ≠ 0) (ht : 3-p^2 ≠ 0) :
    2*p + (inc p-z p*p) - disp p*(curv p*(disp p-3*z p)) =
      2*bCoeff p (p^2-1) := by
  rw [first_diff, disp_diff p hp ht]
  unfold disp z bCoeff
  rw [show 2-(p^2-1)=3-p^2 by ring,
      reduce_disp_product _ _ _ _ _ hp (regular_sum p) ht]
  apply clear_second _ _ _ _ _ _ _ hp (regular_sum p) ht
  grind only

/-- Group the homogeneous cubic in the two independent endpoint weights x and y.
The cubic displacement coefficient equals one because G = 1+Z. -/
theorem cubic_coefficients (x y p F G S Z : ℝ) (hG : G = 1+Z) :
    (x*p+y)^2 * (x*F+y*G - Z*(x*p+y)) -
      (x*F+y*G)*(x*S)*(x*F+y*G - 3*Z*(x*p+y)) =
      x^3*(p^2*(F-Z*p) - F*(S*(F-3*Z*p))) +
      x^2*y*(p^2+2*p*(F-Z*p) - (F*(S*(G-3*Z))+G*(S*(F-3*Z*p)))) +
      x*y^2*(2*p+(F-Z*p)-G*(S*(G-3*Z))) + y^3 := by
  subst G
  grind only

theorem factor_numerator (p η : ℝ) (hp : p ≠ 0) (ht : 3-p^2 ≠ 0) :
    numerator p η = η * angular p (p^2-1) η := by
  have curvature : fZZ p η = (1-η)*curv p := by unfold fZZ curv; rw [mul_div_assoc]
  unfold numerator
  rw [curvature]
  change ((1-η)*p+η)^2 * ((1-η)*inc p+η*disp p - z p*((1-η)*p+η)) -
    ((1-η)*inc p+η*disp p)*((1-η)*curv p)*((1-η)*inc p+η*disp p-3*z p*((1-η)*p+η)) = _
  rw [cubic_coefficients (1-η) η p (inc p) (disp p) (curv p) (z p) rfl,
    pure_inc p hp ht, mixed_inc p hp ht, mixed_disp p hp ht]
  change (1-η)^3*0 + (1-η)^2*η*aCoeff (p^2-1) +
    (1-η)*η^2*(2*bCoeff p (p^2-1)) + η^3 =
    η*((1-η)^2*aCoeff (p^2-1) + 2*η*(1-η)*bCoeff p (p^2-1) + η^2)
  generalize aCoeff (p^2-1) = a
  generalize bCoeff p (p^2-1) = b
  grind only

/-- The four independent interval bounds are the full list of hypotheses. -/
theorem numerator_pos (p η : ℝ)
    (hpLo : 1 ≤ p) (hpHi : p ≤ 7 / 6) (hηLo : 0 < η) (hηHi : η ≤ 1) :
    0 < numerator p η := by
  have h := bounds p hpLo hpHi
  have hp : 0 < p := zero_lt_one.trans_le hpLo
  have ht : 0 < 3-p^2 := sub_pos.mpr
    ((pow_le_pow_left₀ hp.le hpHi 2).trans_lt (by norm_num))
  rw [factor_numerator p η hp.ne' ht.ne']
  exact mul_pos hηLo (angular_pos p (p^2-1) η hp h.1 h.2 hηLo hηHi)

end AEtherFlow.Finite.MagneticCompression
