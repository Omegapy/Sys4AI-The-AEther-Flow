import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

set_option autoImplicit false

namespace AEtherFlow.GRBenchmark.VacuumClockLibraryAudit

/-- Generic polynomial normalization, independent of the clock statement. -/
theorem polynomial (x y : ℝ) :
    (x + y) ^ 3 - (x - y) ^ 3 = 6 * x ^ 2 * y + 2 * y ^ 3 := by ring

/-- Linear order certificates. -/
theorem orderedSum (a b : ℝ) (h : a < b) : a + a < b + b := by linarith

/-- Positivity of an unrelated quadratic. -/
theorem positiveOffset (x : ℝ) : 0 < x ^ 2 + 3 := by nlinarith [sq_nonneg x]

/-- Cancellation and an existential with real values. -/
theorem productAlternative (u v : ℝ) (h : u * v = 0) :
    u = 0 ∨ ∃ w : ℝ, w = v ∧ w = 0 := by
  rcases mul_eq_zero.mp h with hu | hv
  · exact Or.inl hu
  · exact Or.inr ⟨v, rfl, hv⟩

end AEtherFlow.GRBenchmark.VacuumClockLibraryAudit
