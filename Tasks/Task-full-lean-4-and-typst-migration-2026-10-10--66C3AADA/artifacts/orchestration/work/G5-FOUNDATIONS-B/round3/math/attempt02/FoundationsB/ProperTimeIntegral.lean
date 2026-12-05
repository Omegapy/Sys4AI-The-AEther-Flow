import FoundationsB.ClockRate
import Mathlib.MeasureTheory.Integral.IntervalIntegral.IntegrationByParts
import Mathlib.Analysis.Calculus.Deriv.Mul

/-! Full proper-time and actual-curve comparison attempt. Missing prepared imports
prevented elaboration at the observed runtime; the sources and exact route remain
retained and no theorem in this file is claimed compiled or accepted. -/
noncomputable section
open Set
open FoundationsB.LorentzSignature FoundationsB.ClockRate
namespace FoundationsB.ProperTimeIntegral

def properTime (g : LinearMap.BilinForm ℝ Four) (c : ℝ)
    (velocity : ℝ → Four) (a b : ℝ) : ℝ := ∫ t in a..b, rate g c (velocity t)

structure RegularClockCurve (g : LinearMap.BilinForm ℝ Four) (a b : ℝ) where
  curve : ℝ → Four
  tangent : ℝ → Four
  derivative : ∀ t ∈ uIcc a b, HasDerivAt curve (tangent t) t
  continuous_tangent : ContinuousOn tangent (uIcc a b)
  timelike : ∀ t ∈ uIcc a b, g (tangent t) (tangent t) < 0
  future : ∀ t ∈ uIcc a b, 0 < tangent t 0

theorem reparameterization (g : LinearMap.BilinForm ℝ Four) (c a b : ℝ)
    (velocity : ℝ → Four) (f f' : ℝ → ℝ)
    (hf : ∀ t ∈ uIcc a b, HasDerivAt f (f' t) t)
    (hf' : ContinuousOn f' (uIcc a b))
    (hpositive : ∀ t, 0 < f' t)
    (hrate : ContinuousOn (fun t => rate g c (velocity t)) (f '' uIcc a b)) :
    properTime g c (fun t => f' t • velocity (f t)) a b =
      properTime g c velocity (f a) (f b) := by
  unfold properTime
  simp_rw [rate_homogeneous g c _ _ (le_of_lt (hpositive _))]
  simpa only [Function.comp_apply, mul_comm] using
    (intervalIntegral.integral_comp_mul_deriv' hf hf' hrate)

theorem excursion_derivative (t : ℝ) : HasDerivAt excursion (excursionVelocity t) t := by
  let e0 : Four := fun i => if i = 0 then 1 else 0
  let e1 : Four := fun i => if i = 1 then 1 else 0
  have heq : excursion = fun s : ℝ => s • e0 + (s * (2 - s) / 4) • e1 := by
    funext s i
    fin_cases i <;> simp [excursion, e0, e1]
  rw [heq]
  have h := ((hasDerivAt_id t).smul_const e0).add
    ((((hasDerivAt_id t).mul ((hasDerivAt_const t (2 : ℝ)).sub
      (hasDerivAt_id t))).div_const 4).smul_const e1)
  convert h using 1
  · rfl
  · ext i
    fin_cases i <;> simp [e0, e1, excursionVelocity] <;> ring

theorem excursion_rate_continuous : Continuous (fun t => rate eta 1 (excursionVelocity t)) := by
  have heq : (fun t => rate eta 1 (excursionVelocity t)) =
      (fun t : ℝ => Real.sqrt (1 - (1 - t)^2 / 4)) := by
    funext t
    simp [rate, excursion_norm, neg_add_rev, sub_eq_add_neg, add_comm]
  rw [heq]
  exact (continuous_const.sub (((continuous_const.sub continuous_id).pow 2).div_const 4)).sqrt

theorem excursion_proper_time_less_than_two :
    properTime eta 1 excursionVelocity 0 2 < 2 := by
  have h := intervalIntegral.integral_lt_integral_of_continuousOn_of_le_of_exists_lt
    (by norm_num : (0 : ℝ) < 2) excursion_rate_continuous.continuousOn
    (continuous_const.continuousOn : ContinuousOn (fun _ : ℝ => (1 : ℝ)) (Icc 0 2))
    (fun t _ => excursion_rate_le_one t)
    ⟨0, by norm_num, excursion_rate_strict_at_initial⟩
  simpa [properTime, intervalIntegral.integral_const] using h

theorem rest_proper_time_two :
    properTime eta 1 (fun _ => fun i => if i = (0 : Fin 4) then (1 : ℝ) else 0) 0 2 = 2 := by
  norm_num [properTime, rate, eta_apply, spatialDot, intervalIntegral.integral_const]

/- Same endpoints are the compiled same_initial_event and same_final_event.
The polynomial excursion is C∞; its explicit derivative is future timelike on
[0,2]. Continuity, the pointwise rate bound and strictness at the initial endpoint
supply the strict integral comparison; no instantaneous corner or source clock
is used. Full derivative and integral declarations still need actual elaboration
and current export/replay after the prepared dependency gap is resolved. -/
end FoundationsB.ProperTimeIntegral
