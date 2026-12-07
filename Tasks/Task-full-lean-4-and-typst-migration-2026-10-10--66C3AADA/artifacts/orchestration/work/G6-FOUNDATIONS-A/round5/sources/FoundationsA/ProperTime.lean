import Mathlib.Analysis.Real.Sqrt
import Mathlib.MeasureTheory.Integral.IntervalIntegral.IntegrationByParts
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! Candidate proper-time integrals for D17 and the flat two-path R03 witness.
The real function q is the metric contraction along a timelike curve.
The integral is applied separately on smooth segments.
-/

open MeasureTheory

namespace FoundationsA.ProperTime

noncomputable def duration (c : ℝ) (q : ℝ → ℝ) (a b : ℝ) : ℝ :=
  (∫ t in a..b, Real.sqrt (-q t)) / c

theorem positive_lapse (q s : ℝ) (hs : 0 < s) :
    Real.sqrt (-(s ^ 2 * q)) = Real.sqrt (-q) * s := by
  rw [show -(s ^ 2 * q) = s ^ 2 * -q by ring,
    Real.sqrt_mul (sq_nonneg s), Real.sqrt_sq hs.le, mul_comm]

/-- The new metric contraction equals the old contraction times the squared
parameter derivative by the chain rule. A positive derivative selects the
orientation-preserving branch of the clock integrand. -/
theorem reparameterized_duration (c a b : ℝ) (q φ φ' : ℝ → ℝ)
    (hq : Continuous q) (hφ : ∀ x ∈ Set.uIcc a b, HasDerivAt φ (φ' x) x)
    (hφ' : ContinuousOn φ' (Set.uIcc a b)) (hp : ∀ x, 0 < φ' x) :
    duration c (fun x => φ' x ^ 2 * q (φ x)) a b =
      duration c q (φ a) (φ b) := by
  unfold duration
  simp_rw [positive_lapse _ _ (hp _)]
  congr 1
  exact intervalIntegral.integral_comp_mul_deriv hφ hφ'
    (Real.continuous_sqrt.comp hq.neg)

theorem normalized_contraction (c q : ℝ) (hc : 0 < c) (hq : q < 0) :
    (c / Real.sqrt (-q)) ^ 2 * q = -(c ^ 2) := by
  have hs : 0 < Real.sqrt (-q) := Real.sqrt_pos.2 (neg_pos.mpr hq)
  rw [div_pow, div_mul_eq_mul_div]
  apply (div_eq_iff (pow_ne_zero 2 (ne_of_gt hs))).2
  rw [Real.sq_sqrt (neg_nonneg.mpr hq.le)]
  ring

def rest (t : ℝ) : ℝ × ℝ := (5 * t, 0)
def outward (t : ℝ) : ℝ × ℝ := (5 * t, 3 * t)
def inward (t : ℝ) : ℝ × ℝ := (5 * t, 3 * (2 - t))

theorem common_events :
    rest 0 = outward 0 ∧ outward 1 = inward 1 ∧ inward 2 = rest 2 := by
  norm_num [rest, outward, inward]

theorem time_components_increase :
    (∀ a b : ℝ, a < b → (rest a).1 < (rest b).1) ∧
    (∀ a b : ℝ, a < b → (outward a).1 < (outward b).1) ∧
    (∀ a b : ℝ, a < b → (inward a).1 < (inward b).1) := by
  simp only [rest, outward, inward]
  have h : ∀ a b : ℝ, a < b → 5 * a < 5 * b :=
    fun _ _ hab => mul_lt_mul_of_pos_left hab (by norm_num)
  exact ⟨h, h, h⟩

theorem tangents_timelike :
    -((5 : ℝ) ^ 2) < 0 ∧
    -((5 : ℝ) ^ 2) + 3 ^ 2 < 0 ∧
    -((5 : ℝ) ^ 2) + (-3) ^ 2 < 0 := by
  norm_num

theorem two_segment_unequal_proper_times :
    duration 5 (fun _ => -25) 0 2 = 2 ∧
    duration 5 (fun _ => -16) 0 1 + duration 5 (fun _ => -16) 1 2 = (8 : ℝ) / 5 ∧
    (8 : ℝ) / 5 < 2 := by
  have hs25 : Real.sqrt 25 = 5 := by
    rw [show (25 : ℝ) = (5 : ℝ) ^ 2 by norm_num, Real.sqrt_sq (by norm_num)]
  have hs16 : Real.sqrt 16 = 4 := by
    rw [show (16 : ℝ) = (4 : ℝ) ^ 2 by norm_num, Real.sqrt_sq (by norm_num)]
  norm_num [duration, intervalIntegral.integral_const, hs25, hs16]

end FoundationsA.ProperTime
