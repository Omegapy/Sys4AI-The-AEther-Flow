import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Comp
import Mathlib.Analysis.Real.Sqrt
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

open Filter MeasureTheory
open scoped Topology

namespace AEtherFlow.GRBenchmark.CosmologicalRedshift

/-- Null tangent in an oriented comoving radial distance chart:
the radial FLRW line element is (-c² dt² + a(t)² dχ²). -/
theorem outgoing_radial_null_rate (a c radialRate : ℝ) (ha : 0 < a) (hc : 0 < c)
    (hout : 0 ≤ radialRate) (hnull : -(c ^ 2) + a ^ 2 * radialRate ^ 2 = 0) :
    radialRate = c / a := by
  apply (eq_div_iff ha.ne').2
  have hs : (radialRate * a) ^ 2 = c ^ 2 := by
    rw [mul_pow, mul_comm (radialRate ^ 2)]
    linarith only [hnull]
  calc
    radialRate * a = Real.sqrt ((radialRate * a) ^ 2) :=
      (Real.sqrt_sq (mul_nonneg hout ha.le)).symm
    _ = Real.sqrt (c ^ 2) := congrArg Real.sqrt hs
    _ = c := Real.sqrt_sq hc.le

/-- The comoving radial distance is the null integral along the selected ray. -/
theorem radial_null_path_integral (a χ radialRate : ℝ → ℝ) (c tE tR : ℝ)
    (hc : 0 < c) (ha : ∀ t, 0 < a t) (hac : Continuous a)
    (hχ : ∀ t ∈ Set.uIcc tE tR, HasDerivAt χ (radialRate t) t)
    (hout : ∀ t ∈ Set.uIcc tE tR, 0 ≤ radialRate t)
    (hnull : ∀ t ∈ Set.uIcc tE tR, -(c ^ 2) + a t ^ 2 * radialRate t ^ 2 = 0) :
    (∫ s in tE..tR, c / a s) = χ tR - χ tE := by
  have hcont : Continuous (fun t => c / a t) := continuous_const.div hac (fun t => (ha t).ne')
  apply intervalIntegral.integral_eq_sub_of_hasDerivAt _ (hcont.intervalIntegrable _ _)
  intro t ht
  have rate := outgoing_radial_null_rate (a t) c (radialRate t) (ha t) hc (hout t ht) (hnull t ht)
  simpa only [rate] using hχ t ht

/-- Compare a differentiable family of neighboring crests between the same two
comoving worldlines. The travel integral fixes their shared radial separation. -/
theorem wavecrest_arrival_rate (a arrival : ℝ → ℝ) (c tE arrivalRate separation : ℝ)
    (hc : 0 < c) (ha : ∀ t, 0 < a t) (hac : Continuous a)
    (hArrival : HasDerivAt arrival arrivalRate tE)
    (hFixed : ∀ᶠ t in 𝓝 tE, (∫ s in t..arrival t, c / a s) = separation) :
    arrivalRate = a (arrival tE) / a tE := by
  let integrand : ℝ → ℝ := fun t => c / a t
  have hcont : Continuous integrand := continuous_const.div hac (fun t => (ha t).ne')
  let primitive : ℝ → ℝ := fun t => ∫ s in tE..t, integrand s
  have hFTC (t : ℝ) : HasDerivAt primitive (integrand t) t :=
    intervalIntegral.integral_hasDerivAt_right (hcont.intervalIntegrable _ _)
      hcont.aestronglyMeasurable.stronglyMeasurableAtFilter hcont.continuousAt
  have hd : HasDerivAt (fun t => primitive (arrival t) - primitive t)
      (integrand (arrival tE) * arrivalRate - integrand tE) tE :=
    ((hFTC (arrival tE)).comp tE hArrival).sub (hFTC tE)
  have hconst : (fun _ : ℝ => separation) =ᶠ[𝓝 tE]
      (fun t => primitive (arrival t) - primitive t) := by
    filter_upwards [hFixed] with t ht
    change separation = (∫ s in tE..arrival t, integrand s) - ∫ s in tE..t, integrand s
    rw [intervalIntegral.integral_interval_sub_left
      (hcont.intervalIntegrable tE (arrival t)) (hcont.intervalIntegrable tE t)]
    exact ht.symm
  have hz := (hd.congr_of_eventuallyEq hconst).unique (hasDerivAt_const tE separation)
  have hrate : (c / a (arrival tE)) * arrivalRate = c / a tE := sub_eq_zero.mp hz
  have hne : c / a (arrival tE) ≠ 0 := (div_pos hc (ha _)).ne'
  calc
    arrivalRate = (c / a tE) / (c / a (arrival tE)) :=
      (eq_div_iff hne).2 (by rw [mul_comm]; exact hrate)
    _ = a (arrival tE) / a tE := by
      field_simp [(ha tE).ne', (ha (arrival tE)).ne', hc.ne'] <;> ring

/-- Frequencies are derivatives of the phase measured in the proper times of
the comoving endpoints. Preservation of the same crest gives the redshift ratio. -/
theorem comoving_frequency_ratio (a arrival emitted received : ℝ → ℝ)
    (c tE arrivalRate separation nuE nuR : ℝ)
    (hc : 0 < c) (ha : ∀ t, 0 < a t) (hac : Continuous a)
    (hArrival : HasDerivAt arrival arrivalRate tE)
    (hFixed : ∀ᶠ t in 𝓝 tE, (∫ s in t..arrival t, c / a s) = separation)
    (hEmit : HasDerivAt emitted nuE tE) (hReceive : HasDerivAt received nuR (arrival tE))
    (hSameCrest : emitted =ᶠ[𝓝 tE] received ∘ arrival) (hνR : 0 < nuR) :
    nuE / nuR = a (arrival tE) / a tE := by
  have hphase := ((hReceive.comp tE hArrival).congr_of_eventuallyEq hSameCrest).unique hEmit
  calc
    nuE / nuR = arrivalRate := (div_eq_iff hνR.ne').2 (hphase.symm.trans (mul_comm _ _))
    _ = _ := wavecrest_arrival_rate a arrival c tE arrivalRate separation hc ha hac hArrival hFixed

theorem unit_scale_crest_example (t : ℝ) :
    (∫ s in t..(t + 1), (1 : ℝ) / (fun _ : ℝ => (1 : ℝ)) s) = 1 := by
  simp [sub_eq_add_neg]
  <;> ring

end AEtherFlow.GRBenchmark.CosmologicalRedshift
