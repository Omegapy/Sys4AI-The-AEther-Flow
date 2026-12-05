import FoundationsB.LorentzSignature
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.FieldSimp

/-! Pointwise ideal-clock rate and normalized observer algebra. The integral,
curve derivative and change-of-variables obligations are separate declarations
in the preserved ProperTimeIntegral attempt; no source clock is introduced. -/
noncomputable section
namespace FoundationsB.ClockRate
open FoundationsB.LorentzSignature
universe v
variable {V : Type v} [AddCommGroup V] [Module ℝ V]

def rate (g : LinearMap.BilinForm ℝ V) (c : ℝ) (v : V) : ℝ := Real.sqrt (-g v v) / c

theorem rate_positive (g : LinearMap.BilinForm ℝ V) (c : ℝ) (v : V)
    (hc : 0 < c) (hv : g v v < 0) : 0 < rate g c v := by
  exact div_pos (Real.sqrt_pos.mpr (neg_pos.mpr hv)) hc

theorem rate_squared (g : LinearMap.BilinForm ℝ V) (c : ℝ) (v : V)
    (hv : g v v < 0) : rate g c v ^ 2 = -g v v / c ^ 2 := by
  simp only [rate, div_pow, Real.sq_sqrt (le_of_lt (neg_pos.mpr hv))]

theorem rate_homogeneous (g : LinearMap.BilinForm ℝ V) (c a : ℝ) (v : V)
    (ha : 0 ≤ a) : rate g c (a • v) = a * rate g c v := by
  have hn : -g (a • v) (a • v) = a ^ 2 * (-g v v) := by
    simp only [map_smul, LinearMap.smul_apply, smul_eq_mul]
    ring
  rw [rate, hn, Real.sqrt_mul (sq_nonneg a), Real.sqrt_sq ha]
  unfold rate
  ring

theorem normalized_velocity (g : LinearMap.BilinForm ℝ V) (c : ℝ) (v : V)
    (hc : 0 < c) (hv : g v v < 0) :
    g ((rate g c v)⁻¹ • v) ((rate g c v)⁻¹ • v) = -(c ^ 2) := by
  have hr := rate_positive g c v hc hv
  have hs := rate_squared g c v hv
  simp only [map_smul, LinearMap.smul_apply, smul_eq_mul]
  field_simp [ne_of_gt hr] at *
  nlinarith

def secondsToLength (c : ℝ) (v : Four) : Four := fun i => if i = 0 then c * v 0 else v i
@[simp] theorem length_time_component (c : ℝ) (v : Four) : secondsToLength c v 0 = c * v 0 := by
  simp [secondsToLength]

def restCurve (t : ℝ) : Four := fun i => if i = 0 then t else 0
def excursion (t : ℝ) : Four := fun i => if i = 0 then t else if i = 1 then t * (2 - t) / 4 else 0
def excursionVelocity (t : ℝ) : Four := fun i => if i = 0 then 1 else if i = 1 then (1 - t) / 2 else 0

theorem same_initial_event : excursion 0 = restCurve 0 := by ext i; fin_cases i <;> norm_num [excursion, restCurve]
theorem same_final_event : excursion 2 = restCurve 2 := by ext i; fin_cases i <;> norm_num [excursion, restCurve]

theorem excursion_norm (t : ℝ) : eta (excursionVelocity t) (excursionVelocity t) = -1 + (1 - t)^2 / 4 := by
  simp [eta_apply, spatialDot, excursionVelocity]
  ring

theorem excursion_timelike (t : ℝ) (ht : t ∈ Set.Icc (0 : ℝ) 2) :
    eta (excursionVelocity t) (excursionVelocity t) < 0 := by
  rw [excursion_norm]
  have h := mul_nonneg ht.1 (sub_nonneg.mpr ht.2)
  nlinarith

theorem excursion_future (t : ℝ) : 0 < excursionVelocity t 0 := by simp [excursionVelocity]

theorem excursion_rate_le_one (t : ℝ) : rate eta 1 (excursionVelocity t) ≤ 1 := by
  unfold rate
  rw [excursion_norm]
  simp only [div_one]
  apply (Real.sqrt_le_iff).mpr
  constructor
  · norm_num
  · nlinarith [sq_nonneg (1-t)]

theorem excursion_rate_strict_at_initial : rate eta 1 (excursionVelocity 0) < 1 := by
  have h : -eta (excursionVelocity 0) (excursionVelocity 0) = (3 : ℝ) / 4 := by
    rw [excursion_norm]
    norm_num
  change Real.sqrt (-eta (excursionVelocity 0) (excursionVelocity 0)) / 1 < 1
  rw [h, div_one]
  apply (Real.sqrt_lt' (by norm_num : (0:ℝ)<1)).mpr
  norm_num

end FoundationsB.ClockRate
