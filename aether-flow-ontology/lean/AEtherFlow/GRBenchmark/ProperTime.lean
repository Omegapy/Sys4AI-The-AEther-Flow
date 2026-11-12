import AEtherFlow.GRBenchmark.Spacetime
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Geometry.Manifold.MFDeriv.NormedSpace
import Mathlib.MeasureTheory.Integral.IntervalIntegral.IntegrationByParts
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace AEtherFlow.GRBenchmark.ProperTime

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

/-- The oriented integral of the lapse on a parameter interval. -/
noncomputable def duration (c : ℝ) (q : ℝ → ℝ) (a b : ℝ) : ℝ :=
  ∫ t in a..b, clockLapse c (q t)

section ManifoldClock

open scoped Manifold ContDiff
open Spacetime

variable (M : Type*) [TopologicalSpace M] [ChartedSpace Model4 M]
  [T2Space M] [SecondCountableTopology M] [IsManifold (𝓡 4) ∞ M]

/-- The velocity is the manifold derivative applied to the unit parameter vector. -/
noncomputable def curveTangent (γ : ℝ → M) (t : ℝ) : Tangent4 M (γ t) :=
  mfderiv (𝓘(ℝ)) (𝓡 4) γ t (1 : ℝ)

theorem curveTangent_comp (γ : ℝ → M) (f : ℝ → ℝ) (t rate : ℝ)
    (hγ : MDifferentiableAt (𝓘(ℝ)) (𝓡 4) γ (f t)) (hf : HasDerivAt f rate t) :
    curveTangent M (γ ∘ f) t = rate • curveTangent M γ (f t) := by
  let unit : TangentSpace (𝓘(ℝ)) t := (1 : ℝ)
  let mappedUnit : TangentSpace (𝓘(ℝ)) (f t) := (1 : ℝ)
  let tangentMap := mfderiv (𝓘(ℝ)) (𝓡 4) γ (f t)
  have hmf : MDifferentiableAt (𝓘(ℝ)) (𝓘(ℝ)) f t :=
    hf.differentiableAt.mdifferentiableAt
  have hcomp := mfderiv_comp_apply t hγ hmf unit
  have hline : mfderiv (𝓘(ℝ)) (𝓘(ℝ)) f t = fderiv ℝ f t := mfderiv_eq_fderiv
  have hvalue : mfderiv (𝓘(ℝ)) (𝓘(ℝ)) f t unit = rate • mappedUnit := by
    calc
      _ = (fderiv ℝ f t) 1 := congrArg (fun L : ℝ →L[ℝ] ℝ => L (1 : ℝ)) hline
      _ = deriv f t := fderiv_apply_one_eq_deriv
      _ = rate := hf.deriv
      _ = _ := by change rate = rate * 1; rw [mul_one]
  calc
    curveTangent M (γ ∘ f) t = tangentMap (mfderiv (𝓘(ℝ)) (𝓘(ℝ)) f t unit) := hcomp
    _ = tangentMap (rate • mappedUnit) := congrArg tangentMap hvalue
    _ = rate • curveTangent M γ (f t) := tangentMap.map_smul rate mappedUnit

noncomputable def metricSpeedSquared {k l : ℕ∞ω} (g : LorentzGeometry M k l)
    (γ : ℝ → M) (t : ℝ) : ℝ :=
  g.metric (γ t) (curveTangent M γ t) (curveTangent M γ t)

/-- Positive changes of parameter preserve the oriented duration once the
manifold tangent relation and continuity of the metric speed are supplied. -/
theorem manifold_duration_of_tangent_rescale {k l : ℕ∞ω}
    (g : LorentzGeometry M k l) (γ : ℝ → M) (c a b : ℝ) (f df : ℝ → ℝ)
    (hγ : Continuous (metricSpeedSquared M g γ))
    (hf : ∀ t ∈ Set.uIcc a b, HasDerivAt f (df t) t)
    (hdf : ContinuousOn df (Set.uIcc a b))
    (hpos : ∀ t ∈ Set.uIcc a b, 0 < df t)
    (htangent : ∀ t ∈ Set.uIcc a b,
      curveTangent M (γ ∘ f) t = df t • curveTangent M γ (f t)) :
    duration c (metricSpeedSquared M g (γ ∘ f)) a b =
      duration c (metricSpeedSquared M g γ) (f a) (f b) := by
  unfold duration
  calc
    _ = ∫ t in a..b, clockLapse c ((df t) ^ 2 * metricSpeedSquared M g γ (f t)) := by
      apply intervalIntegral.integral_congr
      intro t ht
      change clockLapse c (g.metric (γ (f t)) (curveTangent M (γ ∘ f) t)
        (curveTangent M (γ ∘ f) t)) = clockLapse c (df t ^ 2 *
        g.metric (γ (f t)) (curveTangent M γ (f t)) (curveTangent M γ (f t)))
      rw [htangent t ht]
      congr 1
      simp only [map_smul, LinearMap.smul_apply, smul_eq_mul]
      ring
    _ = _ := proper_time_reparameterization c a b _ f df hγ hf hdf hpos

theorem manifold_duration_reparameterization {k l : ℕ∞ω}
    (g : LorentzGeometry M k l) (γ : ℝ → M) (c a b : ℝ) (f df : ℝ → ℝ)
    (hγ : Continuous (metricSpeedSquared M g γ))
    (hγdiff : ∀ t ∈ Set.uIcc a b, MDifferentiableAt (𝓘(ℝ)) (𝓡 4) γ (f t))
    (hf : ∀ t ∈ Set.uIcc a b, HasDerivAt f (df t) t)
    (hdf : ContinuousOn df (Set.uIcc a b))
    (hpos : ∀ t ∈ Set.uIcc a b, 0 < df t) :
    duration c (metricSpeedSquared M g (γ ∘ f)) a b =
      duration c (metricSpeedSquared M g γ) (f a) (f b) :=
  manifold_duration_of_tangent_rescale M g γ c a b f df hγ hf hdf hpos
    (fun t ht => curveTangent_comp M γ f t (df t) (hγdiff t ht) (hf t ht))

end ManifoldClock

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

theorem flat_leg_derivatives (c T t : ℝ) :
    HasDerivAt (fun s : ℝ => c * s) c t ∧
      HasDerivAt (fun _ : ℝ => (0 : ℝ)) 0 t ∧
      HasDerivAt (fun s : ℝ => (3 * c / 5) * s) (3 * c / 5) t ∧
      HasDerivAt (fun s : ℝ => (3 * c / 5) * (T - s)) (-(3 * c / 5)) t := by
  refine ⟨?_, hasDerivAt_const t 0, ?_, ?_⟩
  · simpa using (hasDerivAt_id t).const_mul c
  · simpa using (hasDerivAt_id t).const_mul (3 * c / 5)
  · simpa using ((hasDerivAt_id t).const_sub T).const_mul (3 * c / 5)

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

end AEtherFlow.GRBenchmark.ProperTime
