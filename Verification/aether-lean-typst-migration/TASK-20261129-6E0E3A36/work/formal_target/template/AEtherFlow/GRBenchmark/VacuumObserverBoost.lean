import Mathlib.Basic.Real.Basic

set_option autoImplicit false

namespace AEtherFlow.GRBenchmark.VacuumObserverBoost

/-- In real null coordinates `u = t + x` and `v = t - x`, the displayed
Lorentz boost has no timelike fixed vector. The strict inequality is the
negative-norm condition in signature `(-,+,+,+)`. -/
theorem noTimelikeFixedBoost (u v y z : ℝ)
    (timelike : y * y + z * z < u * v) :
    (u + u, v / 2, y, z) ≠ (u, v, y, z) := by
  -- Isolated specification carrier. The candidate proof has a separate owner.
  sorry

end AEtherFlow.GRBenchmark.VacuumObserverBoost
