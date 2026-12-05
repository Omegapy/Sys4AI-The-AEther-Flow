import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace AffineVacuumControl

/-- The scalar (b/a)^2 has no finite limit at the origin of the positive quadrant. -/
theorem no_metric_component_limit :
    ¬ ∃ L : ℝ, ∀ ε : ℝ, 0 < ε →
        ∃ δ : ℝ, 0 < δ ∧ ∀ a b : ℝ, 0 < a → 0 < b → a < δ → b < δ →
          |(b / a)^2 - L| < ε := by
  rintro ⟨L, limit⟩
  obtain ⟨δ, hδ, near⟩ := limit (1 / 4) (by norm_num)
  let t := δ / 4
  have ht : 0 < t := by dsimp [t]; linarith
  have hsmall : t < δ := by dsimp [t]; linarith
  have htwice : 2 * t < δ := by dsimp [t]; linarith
  have first := near t t ht ht hsmall hsmall
  have second := near t (2 * t) ht (by linarith) hsmall htwice
  have hratio : 2 * t / t = 2 := (div_eq_iff (ne_of_gt ht)).2 rfl
  rw [div_self (ne_of_gt ht)] at first
  rw [hratio] at second
  have upper := (abs_lt.mp first).1
  have lower := (abs_lt.mp second).2
  norm_num at upper lower
  linarith

end AffineVacuumControl
