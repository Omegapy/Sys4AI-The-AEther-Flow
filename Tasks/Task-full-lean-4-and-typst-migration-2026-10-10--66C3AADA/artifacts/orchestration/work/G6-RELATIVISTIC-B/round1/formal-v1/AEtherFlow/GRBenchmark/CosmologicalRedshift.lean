import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Comp
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Filter MeasureTheory
open scoped Topology

namespace AEtherFlow.GRBenchmark.CosmologicalRedshift

/-- Positive radial conformal distance traversed between two FLRW cosmic times. -/
noncomputable def radialNullDistance (c : ℝ) (scale : ℝ → ℝ) (emit receive : ℝ) : ℝ :=
  ∫ t in emit..receive, c / scale t

/-- Differentiate the fixed comoving radial separation for neighboring crests.
The arrival map is an input in the given radial chart. Its derivative is determined
by the integral along the light path and does not enter as a redshift premise. -/
theorem arrivalRateFromNullIntegral (c : ℝ) (scale arrival : ℝ → ℝ)
    (emit arrivalRate separation : ℝ) (hc : 0 < c) (hscale : Continuous scale)
    (hpos : ∀ t, 0 < scale t) (hArrival : HasDerivAt arrival arrivalRate emit)
    (hCrests : (fun x => radialNullDistance c scale x (arrival x)) =ᶠ[𝓝 emit]
      fun _ => separation) :
    arrivalRate = scale (arrival emit) / scale emit := by
  let f : ℝ → ℝ := fun t => c / scale t
  let primitive : ℝ → ℝ := fun x => ∫ t in (0 : ℝ)..x, f t
  have hf : Continuous f := continuous_const.div hscale (fun x => (hpos x).ne')
  have hPrimitive (x : ℝ) : HasDerivAt primitive (f x) x :=
    (hf.integral_hasStrictDerivAt 0 x).hasDerivAt
  have hDifference :
      HasDerivAt (fun x => primitive (arrival x) - primitive x)
        (f (arrival emit) * arrivalRate - f emit) emit := by
    simpa only [Function.comp_apply, Pi.sub_apply] using
      (((hPrimitive (arrival emit)).comp emit hArrival).sub (hPrimitive emit))
  have hConstant :
      (fun _ : ℝ => separation) =ᶠ[𝓝 emit] (fun x => primitive (arrival x) - primitive x) := by
    filter_upwards [hCrests] with x hx
    change (∫ t in x..arrival x, f t) = separation at hx
    change separation = (∫ t in (0 : ℝ)..arrival x, f t) - ∫ t in (0 : ℝ)..x, f t
    rw [intervalIntegral.integral_interval_sub_left (hf.intervalIntegrable 0 (arrival x))
      (hf.intervalIntegrable 0 x)]
    exact hx.symm
  have hZero := (hDifference.congr_of_eventuallyEq hConstant).unique
    (hasDerivAt_const emit separation)
  have hEquation : c / scale (arrival emit) * arrivalRate = c / scale emit :=
    sub_eq_zero.mp hZero
  have hReduced : c * (arrivalRate / scale (arrival emit)) = c * (1 / scale emit) := by
    calc
      _ = c / scale (arrival emit) * arrivalRate := by ring
      _ = c / scale emit := hEquation
      _ = _ := by ring
  calc
    arrivalRate = (1 / scale emit) * scale (arrival emit) :=
      (div_eq_iff (hpos (arrival emit)).ne').mp (mul_left_cancel₀ hc.ne' hReduced)
    _ = scale (arrival emit) / scale emit := by ring

/-- Comoving receivers and emitters measure phase per unit cosmic proper time.
The chain rule applied to the same phase gives the endpoint-frequency ratio. -/
theorem frequencyRatioFromCrests (c : ℝ) (scale arrival emittedPhase receivedPhase : ℝ → ℝ)
    (emit arrivalRate separation nuEmit nuReceive : ℝ) (hc : 0 < c)
    (hscale : Continuous scale) (hpos : ∀ t, 0 < scale t)
    (hArrival : HasDerivAt arrival arrivalRate emit)
    (hCrests : (fun x => radialNullDistance c scale x (arrival x)) =ᶠ[𝓝 emit]
      fun _ => separation)
    (hEmitted : HasDerivAt emittedPhase nuEmit emit)
    (hReceived : HasDerivAt receivedPhase nuReceive (arrival emit))
    (hSamePhase : (receivedPhase ∘ arrival) =ᶠ[𝓝 emit] emittedPhase)
    (hNuReceive : 0 < nuReceive) :
    nuEmit / nuReceive = scale (arrival emit) / scale emit := by
  have hSameDerivative : nuReceive * arrivalRate = nuEmit :=
    (((hReceived.comp emit hArrival).congr_of_eventuallyEq hSamePhase.symm).unique hEmitted)
  calc
    nuEmit / nuReceive = arrivalRate := (div_eq_iff hNuReceive.ne').mpr (by
      rw [← hSameDerivative, mul_comm])
    _ = _ := arrivalRateFromNullIntegral c scale arrival emit arrivalRate separation hc
      hscale hpos hArrival hCrests

theorem constantScaleCrests (emit : ℝ) :
    (fun x => radialNullDistance 2 (fun _ => 2) x (x + 1)) =ᶠ[𝓝 emit] fun _ => 1 := by
  apply Filter.Eventually.of_forall
  intro x
  unfold radialNullDistance
  simp [intervalIntegral.integral_const]

theorem constantScaleUnitFrequency (emit : ℝ) :
    (1 : ℝ) / 1 = 2 / 2 := by
  apply frequencyRatioFromCrests 2 (fun _ => 2) (fun x => x + 1) id (fun x => x - 1)
    emit 1 1 1 1
  · exact zero_lt_two
  · exact continuous_const
  · intro x
    exact zero_lt_two
  · simpa using (hasDerivAt_id emit).add_const 1
  · exact constantScaleCrests emit
  · exact hasDerivAt_id emit
  · simpa using (hasDerivAt_id (emit + 1)).sub_const 1
  · apply Filter.Eventually.of_forall
    intro x
    simp
  · exact zero_lt_one

end AEtherFlow.GRBenchmark.CosmologicalRedshift
