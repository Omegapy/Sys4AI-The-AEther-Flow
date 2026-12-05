import AffineVacuumControl
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace AffineVacuumControl

/-- The reconstructed spatial component on K = a I, J = b e₀, μ = 2.
    This defines the reduced expression; full tensor differentiation is external. -/
noncomputable def spatialComponent (a b : ℝ) : ℝ :=
  let D := Real.sqrt (a^4)
  let W := a*b^2
  let s := (2:ℝ)^2 * W / (4*D)
  (s/D)*a

theorem spatialComponent_eq {a : ℝ} (ha : 0 < a) (b : ℝ) :
    spatialComponent a b = (b/a)^2 := by
  have hD : Real.sqrt (a^4) = a^2 := by
    rw [show a^4 = (a^2)^2 by ring]
    exact Real.sqrt_sq (sq_nonneg a)
  simp only [spatialComponent, hD]
  field_simp [ne_of_gt ha]
  ring

/-- A continuous extension of the full off-shell chart would give this scalar
    component a finite limit on its positive isotropic slice. -/
theorem no_spatialComponent_limit :
    ¬ ∃ L : ℝ, ∀ ε : ℝ, 0 < ε →
        ∃ δ : ℝ, 0 < δ ∧ ∀ a b : ℝ, 0 < a → 0 < b → a < δ → b < δ →
          |spatialComponent a b - L| < ε := by
  rintro ⟨L, limit⟩
  apply no_metric_component_limit
  refine ⟨L, ?_⟩
  intro ε hε
  obtain ⟨δ, hδ, near⟩ := limit ε hε
  refine ⟨δ, hδ, ?_⟩
  intro a b ha hb had hbd
  rw [← spatialComponent_eq ha b]
  exact near a b ha hb had hbd

end AffineVacuumControl
