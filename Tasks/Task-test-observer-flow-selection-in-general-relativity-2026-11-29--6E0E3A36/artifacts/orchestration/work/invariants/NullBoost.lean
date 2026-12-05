import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace GRObserverCandidate

/-- Real null-coordinate norm of a vector (t+x,t−x,y,z). -/
def minkowskiNullNorm (a b y z : ℝ) : ℝ := -a * b + y ^ 2 + z ^ 2

/-- Every vector fixed by the model boost is nontimelike. -/
theorem boost_fixed_nonnegative (a b y z : ℝ)
    (ha : 2 * a = a) (hb : b / 2 = b) :
    0 ≤ minkowskiNullNorm a b y z := by
  have a0 : a = 0 := by linarith
  have b0 : b = 0 := by linarith
  rw [minkowskiNullNorm, a0, b0]
  simpa only [neg_zero, zero_mul, zero_add] using add_nonneg (sq_nonneg y) (sq_nonneg z)

#print axioms boost_fixed_nonnegative

end GRObserverCandidate
