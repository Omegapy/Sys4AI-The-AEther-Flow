import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring

set_option autoImplicit false

namespace AEtherFlow.GRBenchmark.AffineScalarRank

/-- The diagonal variations 00, 11, 22, 33, followed by 01, 02, 03, 12, 13, 23. -/
abbrev Components := ℝ × ℝ × ℝ × ℝ × ℝ × ℝ × ℝ × ℝ × ℝ × ℝ

/-- At the chosen event this is the linear variation of contravariant curvature
momentum at fixed scalar gradient, represented in the same component order. -/
noncomputable def curvatureResponse : Components → Components
  | (a, b, c, d, e, f, g, h, i, j) =>
    let s := (-a + b + c + d) / 2
    (-s - a, s - b, s - c, s - d, e, f, g, -h, -i, -j)

/-- After identifying the two ordered component spaces, the response is its
own inverse. This statement includes all ten symmetric curvature variations. -/
theorem curvatureResponse_involutive (x : Components) :
    curvatureResponse (curvatureResponse x) = x := by
  rcases x with ⟨a, b, c, d, e, f, g, h, i, j⟩
  letI : AddCommGroup ℝ := Ring.toAddCommGroup
  letI : AddGroup ℝ := AddCommGroup.toAddGroup
  letI : AddMonoid ℝ := AddCommMonoid.toAddMonoid
  letI : AddSemigroup ℝ := AddMonoid.toAddSemigroup
  let u := (-a + b + c + d) / 2
  let v := (-(-u - a) + (u - b) + (u - c) + (u - d)) / 2
  change (-v - (-u - a), v - (u - b), v - (u - c), v - (u - d),
          e, f, g, -(-h), -(-i), -(-j)) = (a, b, c, d, e, f, g, h, i, j)
  have half : u + u = -a + b + c + d := add_halves _
  have regroup (p q r s t : ℝ) :
      -(-t - p) + (t - q) + (t - r) + (t - s) =
        (t + t) + (t + t) - (-p + q + r + s) := by
        simp only [sub_eq_add_neg, neg_add_rev, neg_neg, add_assoc, add_left_comm, add_comm]
  have invariant : v = u := by
    apply congrArg (fun y : ℝ => y / 2)
    calc
      -(-u - a) + (u - b) + (u - c) + (u - d) =
          (u + u) + (u + u) - (-a + b + c + d) := regroup a b c d u
      _ = (u + u) + (u + u) - (u + u) :=
        congrArg (fun y => (u + u) + (u + u) - y) half.symm
      _ = u + u := add_sub_cancel_right _ _
      _ = -a + b + c + d := half
  have undo (p q : ℝ) : p - (p - q) = q := by
    calc
      p - (p - q) = p + -(p - q) := sub_eq_add_neg _ _
      _ = p + (q - p) := congrArg (fun y => p + y) (neg_sub _ _)
      _ = (q - p) + p := add_comm _ _
      _ = q := sub_add_cancel _ _
  simp only [invariant, undo, neg_neg]

end AEtherFlow.GRBenchmark.AffineScalarRank
