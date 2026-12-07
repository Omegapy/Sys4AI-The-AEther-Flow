import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring

namespace AffineCrossingCandidate

/-- Mixed-index components in four dimensions, before imposing symmetry. -/
abbrev Mat4 := Fin 4 → Fin 4 → ℝ

def tr4 (x : Mat4) : ℝ := x 0 0 + x 1 1 + x 2 2 + x 3 3

/-- The trace-reversal factor in the curvature Legendre differential. -/
noncomputable def rev (x : Mat4) : Mat4 := fun i j =>
  (if i = j then tr4 x / 2 else 0) - x i j

theorem tr_rev (x : Mat4) : tr4 (rev x) = tr4 x := by
  simp [tr4, rev]
  ring

theorem rev_involutive (x : Mat4) : rev (rev x) = x := by
  funext i j
  change (if i = j then tr4 (rev x) / 2 else 0) -
    ((if i = j then tr4 x / 2 else 0) - x i j) = x i j
  rw [tr_rev]
  ring

/-- Algebraic cancellation after replacing both accelerations by -ω² v. -/
theorem wronskian_algebra (x p y q coeff : ℝ) :
    p * q + x * (-coeff * y) - (-coeff * x) * y - p * q = 0 := by
  ring

end AffineCrossingCandidate

