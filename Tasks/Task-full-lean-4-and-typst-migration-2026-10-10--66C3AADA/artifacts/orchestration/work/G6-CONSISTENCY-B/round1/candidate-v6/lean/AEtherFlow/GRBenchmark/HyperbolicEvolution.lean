import Mathlib.Data.Real.Basic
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

/-- A lower-order forcing term leaves the principal symbol unchanged. The
parameter acceleration is the supplied x-independent second derivative. -/
def forcedFlatResidual (c acceleration spatialLaplacian source : ℝ) : ℝ :=
  acceleration - c ^ 2 * spatialLaplacian - source

theorem spatially_constant_forced_residual (c : ℝ) : forcedFlatResidual c 2 0 2 = 0 := by
  unfold forcedFlatResidual
  ring

/-- The corresponding scalar profile t² is unbounded. Its second derivative
is the elementary calculation d²(t²)/dt² = 2. The physical Einstein–matter
system and its analytic local-existence hypotheses are separate. -/
theorem scalar_growth_exceeds_bound (B : ℝ) (hB : 0 ≤ B) :
    ∃ t : ℝ, B < t * t := by
  refine ⟨B + 1, ?_⟩
  nlinarith [sq_nonneg B]

end

end AEtherFlow.GRBenchmark.HyperbolicEvolution
