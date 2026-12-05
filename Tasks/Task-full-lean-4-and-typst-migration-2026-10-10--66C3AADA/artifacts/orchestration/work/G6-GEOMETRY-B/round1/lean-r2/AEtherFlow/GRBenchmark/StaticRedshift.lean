import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace AEtherFlow.GRBenchmark.StaticRedshift

/-- For the same ray and common nonzero Killing frequency scale, static
observers measure the inverse lapse ratio. Conservation is a geometric input. -/
theorem frequency_ratio (energy NE NR : ℝ) (hE : energy ≠ 0) (hNE : NE ≠ 0) (hNR : NR ≠ 0) :
    (energy / NR) / (energy / NE) = NE / NR := by
  field_simp [hE, hNE, hNR]

/-- The exact weak-lapse remainder before imposing a uniform smallness estimate.
e and r are the dimensionless potentials at emission and reception. -/
theorem weak_ratio_remainder (e r remE remR : ℝ) (hr : 1 + r + remR ≠ 0) :
    (1 + e + remE) / (1 + r + remR) - 1 =
      (e - r) + (remE - remR - (e - r) * (r + remR)) / (1 + r + remR) := by
  field_simp [hr]
  <;> ring

end AEtherFlow.GRBenchmark.StaticRedshift
