import FoundationsB.ProperTimeGeometry

/-! Normalization for the derivative of an actual reparameterized manifold curve.
Existence of the inverse clock parameter is not assumed to follow from notation:
its derivative and the original curve derivative are explicit hypotheses. -/
noncomputable section
open scoped Manifold ContDiff
namespace FoundationsB.ObserverCurve
open FoundationsB.SpacetimeAttempt FoundationsB.ProperTimeGeometry FoundationsB.ClockRate
variable {M : Type*} [TopologicalSpace M] [ChartedSpace E M] [IsManifold I ∞ M]

theorem normalized_clock_tangent (geometry : Geometry M) (c : ℝ) (curve : ℝ → M)
    (t : ℝ) (hc : 0 < c)
    (ht : geometry.metric (curve t) (tangent curve t) (tangent curve t) < 0) :
    geometry.metric (curve t)
      ((clockRate geometry c curve t)⁻¹ • tangent curve t)
      ((clockRate geometry c curve t)⁻¹ • tangent curve t) = -(c ^ 2) :=
  normalized_velocity _ c _ hc ht

theorem proper_parameter_normalized (geometry : Geometry M) (c : ℝ) (curve : ℝ → M)
    (f : ℝ → ℝ) (t : ℝ) (hc : 0 < c)
    (hcurve : MDifferentiableAt 𝓘(ℝ, ℝ) I curve (f t))
    (ht : geometry.metric (curve (f t)) (tangent curve (f t)) (tangent curve (f t)) < 0)
    (hf : HasDerivAt f (clockRate geometry c curve (f t))⁻¹ t) :
    geometry.metric ((curve ∘ f) t) (tangent (curve ∘ f) t) (tangent (curve ∘ f) t) =
      -(c ^ 2) := by
  rw [tangent_comp curve f t _ hcurve hf]
  exact normalized_clock_tangent geometry c curve (f t) hc ht

theorem normalized_preserves_future (geometry : Geometry M) (c : ℝ) (curve : ℝ → M)
    (t : ℝ) (hc : 0 < c)
    (ht : geometry.metric (curve t) (tangent curve t) (tangent curve t) < 0)
    (hfuture : geometry.metric (curve t) (geometry.orientation (curve t)) (tangent curve t) < 0) :
    geometry.metric (curve t) (geometry.orientation (curve t))
      ((clockRate geometry c curve t)⁻¹ • tangent curve t) < 0 := by
  have hr : 0 < clockRate geometry c curve t := rate_positive _ c _ hc ht
  simpa only [map_smul, smul_eq_mul] using mul_neg_of_pos_of_neg (inv_pos.mpr hr) hfuture

end FoundationsB.ObserverCurve
