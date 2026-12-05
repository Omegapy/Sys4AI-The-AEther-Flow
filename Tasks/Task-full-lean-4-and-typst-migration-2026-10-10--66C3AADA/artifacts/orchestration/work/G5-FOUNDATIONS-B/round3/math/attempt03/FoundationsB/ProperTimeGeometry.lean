import FoundationsB.SpacetimeAttempt
import FoundationsB.ProperTimeIntegral
import Mathlib.Geometry.Manifold.MFDeriv.FDeriv

/-! Curved-spacetime proper time evaluated on the actual manifold derivative.
The metric is the indefinite tangent-fiber metric of Geometry; no source clock
or preferred physical congruence is added. Regularity is explicit. -/
noncomputable section
open Set Bundle
open scoped Manifold ContDiff
namespace FoundationsB.ProperTimeGeometry
open FoundationsB.SpacetimeAttempt FoundationsB.ClockRate
variable {M : Type*} [TopologicalSpace M] [ChartedSpace E M] [IsManifold I ∞ M]

def tangent (curve : ℝ → M) (t : ℝ) : TangentSpace I (curve t) :=
  mfderiv 𝓘(ℝ, ℝ) I curve t (1 : ℝ)

def clockRate (geometry : Geometry M) (c : ℝ) (curve : ℝ → M) (t : ℝ) : ℝ :=
  rate (geometry.metric (curve t)) c (tangent curve t)

def properTime (geometry : Geometry M) (c : ℝ) (curve : ℝ → M) (a b : ℝ) : ℝ :=
  ∫ t in a..b, clockRate geometry c curve t

structure RegularTimelikeCurve (geometry : Geometry M) (c a b : ℝ) where
  curve : ℝ → M
  differentiable : ∀ t ∈ uIcc a b, MDifferentiableAt 𝓘(ℝ, ℝ) I curve t
  timelike : ∀ t ∈ uIcc a b,
    geometry.metric (curve t) (tangent curve t) (tangent curve t) < 0
  future : ∀ t ∈ uIcc a b,
    geometry.metric (curve t) (geometry.orientation (curve t)) (tangent curve t) < 0
  continuous_rate : ContinuousOn (clockRate geometry c curve) (uIcc a b)

theorem rate_positive_on (geometry : Geometry M) (c a b : ℝ) (hc : 0 < c)
    (curve : RegularTimelikeCurve geometry c a b) (t : ℝ) (ht : t ∈ uIcc a b) :
    0 < clockRate geometry c curve.curve t :=
  rate_positive _ _ _ hc (curve.timelike t ht)

theorem rate_integrable (geometry : Geometry M) (c a b : ℝ)
    (curve : RegularTimelikeCurve geometry c a b) :
    IntervalIntegrable (clockRate geometry c curve.curve) MeasureTheory.volume a b :=
  curve.continuous_rate.intervalIntegrable

theorem tangent_comp (curve : ℝ → M) (f : ℝ → ℝ) (t d : ℝ)
    (hc : MDifferentiableAt 𝓘(ℝ, ℝ) I curve (f t)) (hf : HasDerivAt f d t) :
    tangent (curve ∘ f) t = d • tangent curve (f t) := by
  have hfm := hf.hasFDerivAt.hasMFDerivAt
  have h := mfderiv_comp_apply t hc hfm.mdifferentiableAt (1 : ℝ)
  rw [hfm.mfderiv] at h
  have h' : tangent (curve ∘ f) t = mfderiv 𝓘(ℝ, ℝ) I curve (f t) d := by
    simpa [tangent, ContinuousLinearMap.toSpanSingleton_apply] using h
  rw [h']
  convert! (map_smul (mfderiv 𝓘(ℝ, ℝ) I curve (f t)) d (1 : ℝ)) using 1 <;>
    simp only [tangent, Function.comp_def, smul_eq_mul, mul_one]

theorem rate_comp (geometry : Geometry M) (c : ℝ) (curve : ℝ → M)
    (f : ℝ → ℝ) (t d : ℝ) (hd : 0 < d)
    (hc : MDifferentiableAt 𝓘(ℝ, ℝ) I curve (f t)) (hf : HasDerivAt f d t) :
    clockRate geometry c (curve ∘ f) t = d * clockRate geometry c curve (f t) := by
  unfold clockRate
  rw [tangent_comp curve f t d hc hf]
  exact rate_homogeneous _ c d _ hd.le

theorem reparameterization (geometry : Geometry M) (c a b : ℝ) (curve : ℝ → M)
    (f f' : ℝ → ℝ)
    (hf : ∀ t ∈ uIcc a b, HasDerivAt f (f' t) t)
    (hf' : ContinuousOn f' (uIcc a b))
    (hpositive : ∀ t ∈ uIcc a b, 0 < f' t)
    (hcurve : ∀ t ∈ uIcc a b, MDifferentiableAt 𝓘(ℝ, ℝ) I curve (f t))
    (hrate : ContinuousOn (clockRate geometry c curve) (f '' uIcc a b)) :
    properTime geometry c (curve ∘ f) a b = properTime geometry c curve (f a) (f b) := by
  unfold properTime
  calc
    (∫ t in a..b, clockRate geometry c (curve ∘ f) t) =
        ∫ t in a..b, clockRate geometry c curve (f t) * f' t := by
      apply intervalIntegral.integral_congr
      intro t ht
      rw [rate_comp geometry c curve f t (f' t) (hpositive t ht) (hcurve t ht) (hf t ht)]
      ring
    _ = _ := by
      simpa only [Function.comp_apply] using intervalIntegral.integral_comp_mul_deriv' hf hf' hrate

/- Coordinate-change invariance follows from pulling back the metric and the
manifold chain rule, but no chart-change theorem is claimed by the declarations
above. Their reparameterization changes the curve parameter on the same manifold.
Full model nonemptiness and the implication from smooth metric/C1 curve to the
explicit rate-continuity field remain separate obligations. -/
end FoundationsB.ProperTimeGeometry
