import LorentzAlgebra
import Mathlib.MeasureTheory.Integral.IntervalIntegral.IntegrationByParts
import Mathlib.Analysis.Calculus.FDeriv.Prod
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.FieldSimp

/-! Candidate D17/R03. Proper time is the adopted ideal-clock rule.
The integral is an oriented real interval integral. Reparametrizations have a
positive derivative on the closed interval and the stated continuity hypotheses.
The flat example has smooth polynomial curves with identical endpoints, a common
Minkowski metric, c=1 and future timelike tangent everywhere on [0,1].
No source clock, dynamical law or arbitrary matter propagation is supplied.
-/
noncomputable section
namespace FoundationsA.ProperTime
open Set MeasureTheory FoundationsA.LorentzAlgebra
open scoped Interval

noncomputable def rate (c q : ℝ) : ℝ := Real.sqrt (-q)/c
noncomputable def duration (c : ℝ) (q : ℝ → ℝ) (a b : ℝ) : ℝ :=
  ∫ t in a..b, rate c (q t)

theorem rate_positive (c q : ℝ) (hc : 0<c) (hq : q<0) : 0<rate c q := by
  exact div_pos (Real.sqrt_pos.mpr (neg_pos.mpr hq)) hc

theorem rate_scaled (c q r : ℝ) (hr : 0≤r) : rate c (r^2*q) = r*rate c q := by
  unfold rate
  rw [show -(r^2*q)=r^2*(-q) by ring, Real.sqrt_mul (sq_nonneg r),
    Real.sqrt_sq_eq_abs, abs_of_nonneg hr]
  ring

/-- The quadratic form transforms by the square of the parameter speed. -/
theorem energy_scaled {V : Type*} [AddCommGroup V] [Module ℝ V]
    (g : LinearMap.BilinForm ℝ V) (v : V) (r : ℝ) :
    g (r • v) (r • v) = r^2*g v v := by
  simp only [map_smul,LinearMap.smul_apply,smul_eq_mul]
  ring

/-- The curve-tangent chain rule supplying the velocity used by energy_scaled. -/
theorem velocity_reparam {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]
    (γ : ℝ → V) (f : ℝ → ℝ) (v : V) (r t : ℝ)
    (hγ : HasDerivAt γ v (f t)) (hf : HasDerivAt f r t) :
    HasDerivAt (γ ∘ f) (r • v) t := hγ.scomp t hf

theorem duration_reparam (c a b : ℝ) (q f f' : ℝ → ℝ)
    (hf : ∀ t ∈ uIcc a b, HasDerivAt f (f' t) t)
    (hf' : ContinuousOn f' (uIcc a b))
    (hpos : ∀ t ∈ uIcc a b, 0<f' t)
    (hq : ContinuousOn (fun t => rate c (q t)) (f '' uIcc a b)) :
    duration c (fun t => (f' t)^2*q (f t)) a b = duration c q (f a) (f b) := by
  unfold duration
  calc
    (∫ t in a..b, rate c ((f' t)^2*q (f t))) =
        ∫ t in a..b, (rate c (q (f t)))*f' t := by
      apply intervalIntegral.integral_congr
      intro t ht
      dsimp only
      rw [rate_scaled c (q (f t)) (f' t) (le_of_lt (hpos t ht)),mul_comm]
    _ = _ := intervalIntegral.integral_comp_mul_deriv' hf hf' hq

/-- Two smooth curves, compared at coordinate events (0,0,0,0) and (1,0,0,0). -/
def stationary (t : ℝ) : R4 := fun i => if i=0 then t else 0
def detour (t : ℝ) : R4 := fun i => if i=0 then t else if i=1 then t*(1-t)/2 else 0
def detourVelocity (t : ℝ) : R4 := fun i => if i=0 then 1 else if i=1 then 1/2-t else 0

theorem comparison_endpoints : stationary 0 = detour 0 ∧ stationary 1 = detour 1 := by
  constructor <;> funext i <;> fin_cases i <;> norm_num [stationary,detour]

/-- Specialization of the prepared FDeriv product interface. The library's
Deriv.Prod wrapper uses the same underlying result (lines 68–79). -/
theorem curve_derivative_pi {φ : ℝ → R4} {φ' : R4} {t : ℝ} :
    HasDerivAt φ φ' t ↔ ∀ i, HasDerivAt (fun x => φ x i) (φ' i) t :=
  hasFDerivAtFilter_pi'

theorem stationary_derivative (t : ℝ) : HasDerivAt stationary (restObserver 1) t := by
  apply curve_derivative_pi.mpr
  intro i
  by_cases hi : i=0
  · convert (hasDerivAt_id' t) using 1 <;> simp [stationary,restObserver,hi]
  · simpa [stationary,restObserver,hi] using hasDerivAt_const t (0:ℝ)

theorem detour_derivative (t : ℝ) : HasDerivAt detour (detourVelocity t) t := by
  apply curve_derivative_pi.mpr
  intro i
  by_cases h0 : i=0
  · convert (hasDerivAt_id' t) using 1 <;> simp [detour,detourVelocity,h0]
  by_cases h1 : i=1
  · have h := ((hasDerivAt_id t).mul ((hasDerivAt_const t (1:ℝ)).sub (hasDerivAt_id t))).div_const 2
    convert h using 1 <;> simp [detour,detourVelocity,h0,h1] <;> ring
  · simpa [detour,detourVelocity,h0,h1] using hasDerivAt_const t (0:ℝ)

theorem detour_energy (t : ℝ) : eta (detourVelocity t) (detourVelocity t) = -1+(1/2-t)^2 := by
  simp [eta,detourVelocity,pow_two]

theorem detour_future_timelike (t : ℝ) (ht : t ∈ Icc (0:ℝ) 1) :
    eta (detourVelocity t) (detourVelocity t)<0 ∧ 0<detourVelocity t 0 := by
  constructor
  · rw [detour_energy]
    nlinarith [mul_nonneg ht.1 (sub_nonneg.mpr ht.2)]
  · norm_num [detourVelocity]

noncomputable def detourRate (t : ℝ) : ℝ := Real.sqrt (1-(1/2-t)^2)

theorem detourRate_le_one (t : ℝ) : detourRate t ≤ 1 := by
  apply Real.sqrt_le_one.mpr
  nlinarith [sq_nonneg ((1:ℝ)/2-t)]

theorem detourRate_zero_lt : detourRate 0 < 1 := by
  have hs := Real.sq_sqrt (show 0≤1-((1:ℝ)/2-0)^2 by norm_num)
  have hn := Real.sqrt_nonneg (1-((1:ℝ)/2-0)^2)
  unfold detourRate
  nlinarith

theorem unequal_clock_integrals : (∫ t in (0:ℝ)..1, detourRate t) < 1 := by
  have hcont : Continuous detourRate :=
    Real.continuous_sqrt.comp (continuous_const.sub ((continuous_const.sub continuous_id).pow 2))
  have h := intervalIntegral.integral_lt_integral_of_continuousOn_of_le_of_exists_lt
    (show (0:ℝ)<1 by norm_num) hcont.continuousOn continuous_const.continuousOn
    (fun t _ => detourRate_le_one t) ⟨0,by simp,detourRate_zero_lt⟩
  simpa using h

theorem stationary_clock_integral : duration 1 (fun _ => -(1:ℝ)) 0 1 = 1 := by
  simp [duration,rate]

theorem detour_clock_integral :
    duration 1 (fun t => eta (detourVelocity t) (detourVelocity t)) 0 1 <
      duration 1 (fun _ => eta (restObserver 1) (restObserver 1)) 0 1 := by
  simpa [duration,rate,detour_energy,restObserver_normalized,detourRate,
    neg_add_rev,sub_eq_add_neg,add_comm] using unequal_clock_integrals
end FoundationsA.ProperTime
