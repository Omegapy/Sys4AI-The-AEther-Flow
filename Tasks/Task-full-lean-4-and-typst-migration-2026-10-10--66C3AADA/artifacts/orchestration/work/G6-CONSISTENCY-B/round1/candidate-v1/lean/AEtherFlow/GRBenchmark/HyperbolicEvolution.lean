import Mathlib.Analysis.SpecialFunctions.ExpDeriv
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

/-- A lower-order negative restoring coefficient admits growing behavior
without changing the principal wave symbol. For an x-independent mode this
checks u'' - u = 0 for u(t) = exp(t), by two exact derivatives. -/
theorem lower_order_growing_mode (t : ℝ) :
    HasDerivAt Real.exp (Real.exp t) t ∧
    HasDerivAt (fun s : ℝ => deriv Real.exp s) (Real.exp t) t ∧
    Real.exp t - Real.exp t = 0 := by
  have first := Real.hasDerivAt_exp t
  have h : (fun s : ℝ => deriv Real.exp s) = Real.exp := by
    funext s
    exact (Real.hasDerivAt_exp s).deriv
  exact ⟨first, by rw [h]; exact first, sub_self _⟩

theorem growing_mode_exceeds_initial (t : ℝ) (ht : 0 < t) : 1 < Real.exp t := by
  simpa using Real.exp_lt_exp.mpr ht

end

end AEtherFlow.GRBenchmark.HyperbolicEvolution
