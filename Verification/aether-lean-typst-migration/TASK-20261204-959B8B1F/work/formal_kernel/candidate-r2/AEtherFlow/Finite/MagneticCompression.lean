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

/-- The cubic in the affine weights has a factor η. All divisions are on the regular chart. -/
theorem factor_numerator (p η : ℝ) (hp : p ≠ 0) (ht : 3-p^2 ≠ 0) :
    numerator p η = η * angular p (p^2-1) η := by
  have hs : 1 + p^2 ≠ 0 := by positivity
  have hd : 2-(p^2-1) = 3-p^2 := by ring
  unfold numerator f fZ fZZ z angular
  rw [hd]
  field_simp [hs, ht, hp]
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
