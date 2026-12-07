import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Real.Sqrt
import Mathlib.MeasureTheory.Integral.IntervalIntegral.IntegrationByParts
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace FoundationsB

/-- Proper-time lapse for the squared length-coordinate metric speed (q). -/
noncomputable def clockLapse (c q : ℝ) : ℝ :=
  Real.sqrt (-q) / c

theorem lapse_positive (c q : ℝ) (hc : 0 < c) (hq : q < 0) :
    0 < clockLapse c q :=
  div_pos (Real.sqrt_pos.2 (neg_pos.mpr hq)) hc

theorem lapse_sq (c q : ℝ) (hq : q ≤ 0) :
    (clockLapse c q) ^ 2 = -q / c ^ 2 := by
  rw [clockLapse, div_pow, Real.sq_sqrt (neg_nonneg.mpr hq)]

theorem lapse_rescale (c a q : ℝ) (ha : 0 < a) :
    clockLapse c (a ^ 2 * q) = a * clockLapse c q := by
  unfold clockLapse
  rw [show -(a ^ 2 * q) = a ^ 2 * (-q) by ring,
    Real.sqrt_mul (sq_nonneg a), Real.sqrt_sq_eq_abs, abs_of_pos ha]
  ring

/-- For an increasing change of parameter, the squared metric speed
transforms by the square of the positive derivative. Continuity gives
interval integrability on the compact parameter interval. -/
theorem proper_time_reparameterization (c a b : ℝ) (q f df : ℝ → ℝ)
    (hq : Continuous q) (hf : ∀ t ∈ Set.uIcc a b, HasDerivAt f (df t) t)
    (hdf : ContinuousOn df (Set.uIcc a b))
    (hpos : ∀ t ∈ Set.uIcc a b, 0 < df t) :
    (∫ t in a..b, clockLapse c ((df t) ^ 2 * q (f t))) =
      ∫ t in f a..f b, clockLapse c (q t) := by
  have hcontinuous : Continuous (fun t => clockLapse c (q t)) :=
    (Real.continuous_sqrt.comp hq.neg).div_const c
  calc
    _ = ∫ t in a..b, ((fun s => clockLapse c (q s)) ∘ f) t * df t := by
      apply intervalIntegral.integral_congr
      intro t ht
      change clockLapse c ((df t) ^ 2 * q (f t)) = clockLapse c (q (f t)) * df t
      rw [lapse_rescale c (df t) (q (f t)) (hpos t ht), mul_comm]
    _ = _ := intervalIntegral.integral_comp_mul_deriv hf hdf hcontinuous

/-- Rescaling a future timelike tangent by the positive proper-time lapse
gives a normalized four-velocity. This is a scalar identity for the metric
norm after the bilinear chain-rule relation has been applied. -/
theorem proper_time_normalizes (c q : ℝ) (hc : 0 < c) (hq : q < 0) :
    ((clockLapse c q)⁻¹) ^ 2 * q = -(c ^ 2) := by
  have hL := lapse_positive c q hc hq
  have hc2 : c ^ 2 ≠ 0 := pow_ne_zero _ (ne_of_gt hc)
  have hl2 : clockLapse c q ^ 2 ≠ 0 := pow_ne_zero _ (ne_of_gt hL)
  have hsq := (eq_div_iff hc2).mp (lapse_sq c q hq.le)
  have hnorm : q = -(c ^ 2) * clockLapse c q ^ 2 := calc
    q = -(clockLapse c q ^ 2 * c ^ 2) := by rw [hsq, neg_neg]
    _ = _ := by ring
  calc
    _ = q / clockLapse c q ^ 2 := by ring
    _ = -(c ^ 2) := (div_eq_iff hl2).2 hnorm

theorem seconds_to_length_component (c : ℝ) (t : ℝ → ℝ) (τ ut : ℝ)
    (h : HasDerivAt t ut τ) :
    HasDerivAt (fun s => c * t s) (c * ut) τ :=
  h.const_mul c

/-- One constant-velocity leg in length coordinates with coordinate time
in seconds and spatial speed (v). -/
noncomputable def flatLegTime (c v a b : ℝ) : ℝ :=
  ∫ _ in a..b, clockLapse c (-(c ^ 2) + v ^ 2)

theorem rest_clock_lapse (c : ℝ) (hc : 0 < c) :
    clockLapse c (-(c ^ 2) + 0 ^ 2) = 1 := by
  unfold clockLapse
  rw [show -(-(c ^ 2) + 0 ^ 2) = c ^ 2 by ring,
    Real.sqrt_sq_eq_abs, abs_of_pos hc, div_self (ne_of_gt hc)]

theorem moving_clock_lapse (c : ℝ) (hc : 0 < c) :
    clockLapse c (-(c ^ 2) + (3 * c / 5) ^ 2) = 4 / 5 := by
  unfold clockLapse
  have h : 0 < 4 * c / 5 := by linarith
  rw [show -(-(c ^ 2) + (3 * c / 5) ^ 2) = (4 * c / 5) ^ 2 by ring,
    Real.sqrt_sq_eq_abs, abs_of_pos h]
  field_simp [ne_of_gt hc]

theorem turnaround_is_timelike (c : ℝ) (hc : 0 < c) :
    -(c ^ 2) + (3 * c / 5) ^ 2 < 0 ∧
      -(c ^ 2) + (-(3 * c / 5)) ^ 2 < 0 := by
  constructor <;> nlinarith [pow_pos hc 2]

/-- The piecewise-linear worldlines meet at the departure and return events.
Their affine legs agree at the turn, where the tangent can have a jump. -/
theorem out_back_endpoints (c T : ℝ) :
    (3 * c / 5) * (0 : ℝ) = 0 ∧
      (3 * c / 5) * (T / 2) = (3 * c / 5) * (T - T / 2) ∧
      (3 * c / 5) * (T - T) = 0 := by
  constructor
  · ring
  · constructor <;> ring

/-- The rest clock measures (T); the out-and-back clock measures (4T/5).
The latter integrates the two differentiable legs separately. -/
theorem unequal_proper_times (c T : ℝ) (hc : 0 < c) (hT : 0 < T) :
    flatLegTime c 0 0 T = T ∧
    flatLegTime c (3 * c / 5) 0 (T / 2) +
        flatLegTime c (-(3 * c / 5)) (T / 2) T = (4 / 5) * T ∧
    flatLegTime c (3 * c / 5) 0 (T / 2) +
        flatLegTime c (-(3 * c / 5)) (T / 2) T < flatLegTime c 0 0 T := by
  have hrest : flatLegTime c 0 0 T = T := by
    have unitLapse : clockLapse c (-(c ^ 2)) = 1 := by simpa using rest_clock_lapse c hc
    simp [flatLegTime, unitLapse]
  have hmove : flatLegTime c (3 * c / 5) 0 (T / 2) +
        flatLegTime c (-(3 * c / 5)) (T / 2) T = (4 / 5) * T := by
    simp only [flatLegTime, neg_sq, moving_clock_lapse c hc,
      intervalIntegral.integral_const, smul_eq_mul]
    ring
  exact ⟨hrest, hmove, by rw [hmove, hrest]; linarith⟩

end FoundationsB
