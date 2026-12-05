import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring

set_option autoImplicit false

namespace AEtherFlow.GRBenchmark.ClockLibraryAudit

/-- Generic real polynomial with powers, fractional coefficients and signs. -/
theorem normalizedSquare (a b : ℝ) :
    (a / 2 - b / 4) ^ 2 = a ^ 2 / 4 - a * b / 4 + b ^ 2 / 16 := by ring

/-- Generic degree-six product with coefficients of both signs. -/
theorem mixedProduct (a b c : ℝ) :
    ((2 + a) * b * c) ^ 2 = 4 * b ^ 2 * c ^ 2 +
      4 * a * b ^ 2 * c ^ 2 + a ^ 2 * b ^ 2 * c ^ 2 := by ring

/-- Exercise a kernel proof of elementary conjunctions over real rings. -/
theorem conjunction (a b : ℝ) :
    (a + b) ^ 2 = a ^ 2 + 2 * a * b + b ^ 2 ∧
    a - (a - b) = b ∧ a * b = b * a := by
  refine ⟨?_, ?_, ?_⟩ <;> ring

end AEtherFlow.GRBenchmark.ClockLibraryAudit
