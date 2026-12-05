import Mathlib.Basic.Real.Basic

set_option autoImplicit false

namespace AEtherFlow.GRBenchmark.ObserverLibraryAudit

/- Each alias specializes a single public library result at the real numbers.
They expose hidden instance dependencies for the independent environment
comparison. The audit module is outside the target and candidate imports. -/
theorem cancelAdd (a b : ℝ) : a + b = a ↔ b = 0 := add_eq_left
theorem cancelLeft (a b c : ℝ) : a + b = a + c → b = c := add_left_cancel
theorem rightZero (a : ℝ) : a + 0 = a := add_zero a
theorem scaleZero (a : ℝ) : 0 * a = 0 := zero_mul a
theorem squareNonneg (a : ℝ) : 0 ≤ a * a := mul_self_nonneg a
theorem sumNonneg (a b : ℝ) : 0 ≤ a → 0 ≤ b → 0 ≤ a + b := add_nonneg
theorem orderExclusion (a b : ℝ) : a ≤ b → ¬ b < a := not_lt_of_ge

end AEtherFlow.GRBenchmark.ObserverLibraryAudit
