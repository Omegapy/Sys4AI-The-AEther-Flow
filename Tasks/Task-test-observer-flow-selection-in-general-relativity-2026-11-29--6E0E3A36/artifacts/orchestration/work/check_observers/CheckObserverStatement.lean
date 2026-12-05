import NullDilation

namespace ObserverReviewer

/-- The assigned physical inequality and the two ordered quadruples,
    written independently as an expected type for the candidate theorem. -/
theorem independently_typed_target (r s y z : ℝ)
    (timelike : y ^ 2 + z ^ 2 < r * s) :
    (2 * r, s / 2, y, z) ≠ (r, s, y, z) :=
  GRObserverCandidate.null_dilation_excludes_timelike_fixed r s y z timelike

end ObserverReviewer

#print axioms ObserverReviewer.independently_typed_target
