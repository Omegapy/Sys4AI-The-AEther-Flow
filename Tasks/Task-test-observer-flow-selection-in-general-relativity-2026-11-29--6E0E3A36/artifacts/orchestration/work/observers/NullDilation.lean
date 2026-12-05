import Mathlib.Basic.Real.Basic

namespace GRObserverCandidate

/-- In null coordinates, this is the differential of the positive
    null dilation (r,s,y,z) ↦ (2r,s/2,y,z). Its fixed vectors
    cannot satisfy the strict timelike inequality. -/
theorem null_dilation_excludes_timelike_fixed (r s y z : ℝ)
    (ht : y ^ 2 + z ^ 2 < r * s) :
    (2 * r, s / 2, y, z) ≠ (r, s, y, z) := by
  intro h
  have hf : 2 * r = r := congrArg Prod.fst h
  have he : r + r = r + 0 := by simpa only [two_mul, add_zero] using hf
  have hr : r = 0 := add_left_cancel he
  rw [hr, zero_mul] at ht
  exact (not_lt_of_ge (add_nonneg (sq_nonneg y) (sq_nonneg z))) ht

end GRObserverCandidate

#check GRObserverCandidate.null_dilation_excludes_timelike_fixed
#print axioms GRObserverCandidate.null_dilation_excludes_timelike_fixed
