import FoundationsA.LorentzFrame
import Mathlib.Analysis.Calculus.ContDiff.Basic
import Mathlib.Analysis.InnerProductSpace.PiL2

/-! Candidate chart-level part of D01.
The bundle, transition laws and indefinite Levi-Civita connection are separate
obligations. The form below is bilinear and of index one, not an inner product.
-/

namespace FoundationsA.SpacetimeChart

open scoped ContDiff

abbrev Coordinates := EuclideanSpace ℝ (Fin 4)

/-- Oriented Lorentz forms on an open four-dimensional chart.
The orientation is a separate cone field, aligned by a pointwise frame witness.
The existential frame witnesses have no smooth global selection requirement. -/
structure ChartMetric (domain : Set Coordinates) where
  openDomain : IsOpen domain
  form : Coordinates → LinearMap.BilinForm ℝ Coordinates
  future : Coordinates → Coordinates → Prop
  coefficients_smooth : ∀ i j : Fin 4,
    ContDiffOn ℝ ∞ (fun p => form p (EuclideanSpace.single i 1) (EuclideanSpace.single j 1)) domain
  oriented_signature : ∀ p ∈ domain, ∃ frame : Coordinates ≃ₗ[ℝ] LorentzFrame.Frame,
    (∀ u w, form p u w = LorentzFrame.pair (frame u) (frame w)) ∧
    (∀ u, future p u ↔ form p u u < 0 ∧ 0 < (frame u).1)

theorem future_pair_negative {domain : Set Coordinates} (model : ChartMetric domain)
    (p u w : Coordinates) (hp : p ∈ domain) (hu : model.future p u)
    (hw : model.future p w) : model.form p u w < 0 := by
  obtain ⟨frame, form_in_frame, aligned⟩ := model.oriented_signature p hp
  have hU := (aligned u).mp hu
  have hW := (aligned w).mp hw
  exact LorentzFrame.signature_future_pair (model.form p) frame form_in_frame u w
    hU.1 hW.1 hU.2 hW.2

theorem rest_positive {domain : Set Coordinates} (model : ChartMetric domain)
    (p u x : Coordinates) (hp : p ∈ domain) (hu : model.future p u)
    (horth : model.form p u x = 0) (hx : x ≠ 0) : 0 < model.form p x x := by
  obtain ⟨frame, form_in_frame, aligned⟩ := model.oriented_signature p hp
  exact LorentzFrame.signature_rest_positive (model.form p) frame form_in_frame u x
    ((aligned u).mp hu).1 horth hx

end FoundationsA.SpacetimeChart
