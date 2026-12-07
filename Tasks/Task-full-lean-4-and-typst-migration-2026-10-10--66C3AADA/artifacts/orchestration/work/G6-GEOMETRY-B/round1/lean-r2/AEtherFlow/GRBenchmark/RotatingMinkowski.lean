import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace AEtherFlow.GRBenchmark.RotatingMinkowski

/-- Substitute dΦ=dφ+Ωdt in the flat cylindrical metric. The resulting
off-diagonal term is a coordinate effect, with no curvature premise added. -/
theorem rotating_coordinates (c r omega dt dphi dr dz : ℝ) :
    -(c ^ 2) * dt ^ 2 + dr ^ 2 + r ^ 2 * (dphi + omega * dt) ^ 2 + dz ^ 2 =
      (-(c ^ 2) + r ^ 2 * omega ^ 2) * dt ^ 2 +
        2 * r ^ 2 * omega * dt * dphi + dr ^ 2 + r ^ 2 * dphi ^ 2 + dz ^ 2 := by
  ring

theorem nonzero_cross_component (r omega : ℝ) (hr : 0 < r) (hw : omega ≠ 0) :
    r ^ 2 * omega ≠ 0 := by
  exact mul_ne_zero (pow_ne_zero 2 (ne_of_gt hr)) hw

end AEtherFlow.GRBenchmark.RotatingMinkowski
