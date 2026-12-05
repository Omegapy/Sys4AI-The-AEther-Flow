import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace MagneticRate

noncomputable def crossedField (x : ℝ) : ℝ := 2*x*(x^2-1)^2/(1+x^2)
noncomputable def rateSq (x : ℝ) : ℝ := (x^2+1)/(2*x)

theorem strictRate {u v : ℝ} (hu : 1 < u) (huv : u < v) :
    rateSq u < rateSq v := by
  have hposu : 0 < 2*u := by linarith
  have hposv : 0 < 2*v := by linarith
  have hv : 0 < v := by linarith
  have hprod : 0 < u*v-1 := by
    nlinarith [mul_pos (sub_pos.mpr hu) hv]
  unfold rateSq
  apply (div_lt_div_iff₀ hposu hposv).2
  nlinarith [mul_pos (sub_pos.mpr huv) hprod]

theorem sourceBrackets :
    crossedField (1060/1000) < (1/8 : ℝ)^2 ∧
    (1/8 : ℝ)^2 < crossedField (1061/1000) ∧
    crossedField (1226/1000) < (1/2 : ℝ)^2 ∧
    (1/2 : ℝ)^2 < crossedField (1227/1000) := by
  norm_num [crossedField]

theorem twoBiasGap {u v : ℝ} (hu : 1 < u) (hsmall : u < 1061/1000)
    (hlarge : 1226/1000 < v) :
    (1009/1000 : ℝ)^2 * rateSq u < rateSq v := by
  have a := strictRate hu hsmall
  have b := strictRate (by norm_num : (1:ℝ) < 1226/1000) hlarge
  have c : (1009/1000 : ℝ)^2 * rateSq (1061/1000) < rateSq (1226/1000) := by
    norm_num [rateSq]
  exact lt_trans (mul_lt_mul_of_pos_left a (by norm_num : (0:ℝ) < (1009/1000)^2)) (lt_trans c b)

#print axioms strictRate
#print axioms sourceBrackets
#print axioms twoBiasGap
end MagneticRate

