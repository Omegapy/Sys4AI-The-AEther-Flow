import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring

set_option autoImplicit false

namespace AEtherFlow.GRBenchmark.MagneticLibraryAudit

/-- Independent public-library probe for elementary real polynomial normalization. -/
theorem differenceSquares (a b : ℝ) :
    (a + b) * (a - b) = a ^ 2 - b ^ 2 := by ring

/-- Exercise degree-six products with real coefficients and repeated variables. -/
theorem cubicSquare (a b c : ℝ) :
    (a ^ 3 + b * c ^ 2) ^ 2 =
      a ^ 6 + 2 * a ^ 3 * b * c ^ 2 + b ^ 2 * c ^ 4 := by ring

/-- Probe sign cancellation and four distinct factors in a generic expression. -/
theorem commuteDifference (a b c d : ℝ) :
    (a - b) * (c - d) - a * c + b * c = d * b - d * a := by ring

end AEtherFlow.GRBenchmark.MagneticLibraryAudit
