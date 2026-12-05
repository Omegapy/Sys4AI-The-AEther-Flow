import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace AEtherFlow.GRBenchmark.LocalMeasurements

/-- Length of the spatial increment in one local orthonormal frame. -/
noncomputable def spatialLength (dx dy dz : ℝ) : ℝ :=
  Real.sqrt (dx ^ 2 + dy ^ 2 + dz ^ 2)

/-- The adopted tangent metric in signature (-+++), with local time in seconds. -/
def metricSquare (c dt dx dy dz : ℝ) : ℝ :=
  -(c ^ 2) * dt ^ 2 + (dx ^ 2 + dy ^ 2 + dz ^ 2)

theorem spatialLength_nonneg (dx dy dz : ℝ) : 0 ≤ spatialLength dx dy dz :=
  Real.sqrt_nonneg _

theorem spatialLength_sq (dx dy dz : ℝ) :
    spatialLength dx dy dz ^ 2 = dx ^ 2 + dy ^ 2 + dz ^ 2 :=
  Real.sq_sqrt (add_nonneg (add_nonneg (sq_nonneg dx) (sq_nonneg dy)) (sq_nonneg dz))

/-- Positive future time selects the measured positive root of the null relation. -/
theorem null_measured_speed (c dt dx dy dz : ℝ) (hc : 0 < c) (hdt : 0 < dt)
    (hnull : metricSquare c dt dx dy dz = 0) :
    spatialLength dx dy dz / dt = c := by
  apply (div_eq_iff hdt.ne').2
  unfold spatialLength
  apply (Real.sqrt_eq_iff_eq_sq
    (add_nonneg (add_nonneg (sq_nonneg dx) (sq_nonneg dy)) (sq_nonneg dz))
    (mul_pos hc hdt).le).2
  rw [mul_pow]
  unfold metricSquare at hnull
  linarith only [hnull]

/-- The magnitude of the spatial component per unit local orthonormal time. -/
noncomputable def measuredSpeed (dt dx dy dz : ℝ) : ℝ :=
  spatialLength dx dy dz / dt

/-- For a future timelike local increment, the tangent metric fixes the
positive proper-time root and implies the subluminal speed restriction. -/
theorem massive_clock_time (c dt dx dy dz dτ : ℝ) (hc : 0 < c) (hdt : 0 < dt)
    (hτ : 0 < dτ) (hproper : -(c ^ 2) * dτ ^ 2 = metricSquare c dt dx dy dz) :
    measuredSpeed dt dx dy dz < c ∧
      dτ = dt * Real.sqrt (1 - measuredSpeed dt dx dy dz ^ 2 / c ^ 2) := by
  let v := measuredSpeed dt dx dy dz
  have hlength := spatialLength_nonneg dx dy dz
  have hv0 : 0 ≤ v := div_nonneg hlength hdt.le
  have hmetric : c ^ 2 * dτ ^ 2 = c ^ 2 * dt ^ 2 - spatialLength dx dy dz ^ 2 := by
    rw [spatialLength_sq, sub_eq_add_neg]
    unfold metricSquare at hproper
    have h : -(c ^ 2 * dτ ^ 2) =
        -(c ^ 2 * dt ^ 2) + (dx ^ 2 + dy ^ 2 + dz ^ 2) := by
      simpa only [neg_mul] using hproper
    calc
      c ^ 2 * dτ ^ 2 = -(-(c ^ 2 * dτ ^ 2)) := (neg_neg _).symm
      _ = -(-(c ^ 2 * dt ^ 2) + (dx ^ 2 + dy ^ 2 + dz ^ 2)) :=
        congrArg (fun x : ℝ => -x) h
      _ = c ^ 2 * dt ^ 2 + -(dx ^ 2 + dy ^ 2 + dz ^ 2) := by
        rw [neg_add_rev, neg_neg]
        exact add_comm _ _
  have htimelike : spatialLength dx dy dz ^ 2 < (c * dt) ^ 2 := by
    rw [mul_pow]
    have hpositive : 0 < c ^ 2 * dτ ^ 2 := mul_pos (pow_pos hc 2) (pow_pos hτ 2)
    rw [hmetric] at hpositive
    exact sub_pos.mp hpositive
  have hv : v < c :=
    (div_lt_iff₀ hdt).2 ((sq_lt_sq₀ hlength (mul_pos hc hdt).le).1 htimelike)
  have hf : 0 < 1 - v ^ 2 / c ^ 2 := by
    apply sub_pos.mpr
    apply (div_lt_iff₀ (pow_pos hc 2)).2
    simpa only [one_mul] using (sq_lt_sq₀ hv0 hc.le).2 hv
  have hl : v * dt = spatialLength dx dy dz := by
    change spatialLength dx dy dz / dt * dt = spatialLength dx dy dz
    exact div_mul_cancel₀ _ hdt.ne'
  have hscaled : spatialLength dx dy dz ^ 2 = v ^ 2 * dt ^ 2 :=
    (congrArg (fun x : ℝ => x ^ 2) hl.symm).trans (mul_pow _ _ 2)
  have hden : c ^ 2 * (v ^ 2 / c ^ 2) = v ^ 2 := by
    rw [mul_comm]
    exact div_mul_cancel₀ _ (pow_ne_zero 2 hc.ne')
  have hclock : dτ ^ 2 = dt ^ 2 * (1 - v ^ 2 / c ^ 2) := by
    apply mul_left_cancel₀ (pow_ne_zero 2 hc.ne')
    calc
      c ^ 2 * dτ ^ 2 = c ^ 2 * dt ^ 2 - spatialLength dx dy dz ^ 2 := hmetric
      _ = dt ^ 2 * (c ^ 2 - v ^ 2) := by
        rw [hscaled, mul_sub, mul_comm (c ^ 2) (dt ^ 2), mul_comm (v ^ 2) (dt ^ 2)]
      _ = c ^ 2 * (dt ^ 2 * (1 - v ^ 2 / c ^ 2)) := by
        rw [mul_left_comm (c ^ 2) (dt ^ 2), mul_sub (c ^ 2), mul_one, hden]
  refine ⟨hv, ?_⟩
  change dτ = dt * Real.sqrt (1 - v ^ 2 / c ^ 2)
  have heq : dτ ^ 2 = (dt * Real.sqrt (1 - v ^ 2 / c ^ 2)) ^ 2 := by
    rw [mul_pow, Real.sq_sqrt hf.le, hclock]
  calc
    dτ = Real.sqrt (dτ ^ 2) := (Real.sqrt_sq hτ.le).symm
    _ = Real.sqrt ((dt * Real.sqrt (1 - v ^ 2 / c ^ 2)) ^ 2) := congrArg Real.sqrt heq
    _ = _ := Real.sqrt_sq (mul_nonneg hdt.le (Real.sqrt_nonneg _))

theorem unit_null_increment : metricSquare 1 1 1 0 0 = 0 := by
  norm_num [metricSquare]

theorem moving_timelike_increment :
    -(1 : ℝ) ^ 2 * (4 / 5) ^ 2 = metricSquare 1 1 (3 / 5) 0 0 := by
  norm_num [metricSquare]

end AEtherFlow.GRBenchmark.LocalMeasurements
