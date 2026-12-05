import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace AEtherFlow.GRBenchmark.HyperbolicEvolution

noncomputable section

/-- The flat principal symbol in frequency variables for the selected
wave convention. kSquared is the squared Euclidean covector norm. -/
def flatPrincipal (c omega kSquared : ℝ) : ℝ := -(omega ^ 2 / c ^ 2) + kSquared

theorem flat_characteristic_pair (c kLength : ℝ) (hc : c ≠ 0) :
    flatPrincipal c (c * kLength) (kLength ^ 2) = 0 ∧
    flatPrincipal c (-(c * kLength)) (kLength ^ 2) = 0 := by
  constructor <;> unfold flatPrincipal <;> field_simp [hc] <;> ring

theorem distinct_nonzero_spatial_characteristics {c kLength : ℝ}
    (hc : 0 < c) (hk : 0 < kLength) : -(c * kLength) < c * kLength := by
  have h := mul_pos hc hk
  linarith

/-- A lower-order constant forcing leaves the principal wave symbol fixed.
The x-independent field u(t) = t² satisfies u'' = 2 and is unbounded in time.
This is a scalar diagnostic, not a claim about solutions of the Einstein system. -/
theorem scalar_lower_order_growth (t : ℝ) :
    HasDerivAt (fun s : ℝ => s * s) (2 * t) t ∧
    HasDerivAt (fun s : ℝ => 2 * s) 2 t := by
  constructor
  · have h := (hasDerivAt_id t).mul (hasDerivAt_id t)
    have h' : HasDerivAt (fun s : ℝ => s * s) (t + t) t := by simpa using h
    simpa [two_mul] using h'
  · simpa using (hasDerivAt_id t).const_mul 2

theorem scalar_growth_exceeds_bound (B : ℝ) (hB : 0 ≤ B) :
    ∃ t : ℝ, B < t * t := by
  refine ⟨B + 1, ?_⟩
  nlinarith [sq_nonneg B]

end

end AEtherFlow.GRBenchmark.HyperbolicEvolution
