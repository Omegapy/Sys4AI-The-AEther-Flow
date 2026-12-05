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
  simp only [curvatureResponse, Prod.mk.injEq]
  repeat' apply And.intro
  all_goals first | rfl | exact True.intro | ring

end AEtherFlow.GRBenchmark.AffineScalarRank
