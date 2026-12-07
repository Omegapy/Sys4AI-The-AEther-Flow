import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring

set_option autoImplicit false

namespace AEtherFlow.GRBenchmark.AffineScalarLibrary

/- These public-library probes exercise elementary ordered-tuple and real-field
algebra. They do not implement the curvature transformation. -/
theorem symmetricMean (a b c : ℝ) :
    (a + b - c) / 2 + (b - a + c) / 2 = b := by ring

theorem signedSum (a b c d : ℝ) :
    -((a + b - c - d) / 2) + ((a - b + c - d) / 2) = c - b := by ring

theorem quarterMerge (a b c d : ℝ) :
    (((a - b) / 2 - (c + d) / 2) / 2) * 4 = a - b - c - d := by ring

theorem undoSign (a : ℝ) : - - a = a := neg_neg a

theorem realPair (a b c d : ℝ) (h : a = c) (i : b = d) : (a, b) = (c, d) :=
  Prod.ext h i

theorem tupleEqual (a b c d e f : ℝ) :
    (a + b, - -c, d, e, f) = (b + a, c, d, e, f) := by
  simp [add_comm]

end AEtherFlow.GRBenchmark.AffineScalarLibrary
