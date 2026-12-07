import Mathlib.Basic.Real.Basic

set_option autoImplicit false

namespace AEtherFlow.GRBenchmark.VacuumObserverBoost

/-- A real vector with negative Minkowski norm in null coordinates cannot
be fixed by the boost that doubles its first null coordinate. -/
theorem noTimelikeFixedBoost (u v y z : ℝ)
    (timelike : y * y + z * z < u * v) :
    (u + u, v / 2, y, z) ≠ (u, v, y, z) := by
  intro fixed
  have first : u + u = u := congrArg Prod.fst fixed
  have uZero : u = 0 := add_eq_left.mp first
  have productZero : u * v = 0 :=
    (congrArg (fun a : ℝ => a * v) uZero).trans (zero_mul v)
  have transverse : 0 ≤ y * y + z * z :=
    add_nonneg (mul_self_nonneg y) (mul_self_nonneg z)
  exact (not_lt_of_ge transverse)
    (Eq.mp (congrArg (fun a : ℝ => y * y + z * z < a) productZero) timelike)

end AEtherFlow.GRBenchmark.VacuumObserverBoost
