import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring

namespace AffineOpticalArrival

/-- The coefficient forced by the second-order Taylor balance for two ray integrals. -/
theorem secondJet (b w g ell d : ℝ) (hb : b ≠ 0)
    (balance : 2*b*d + b*(g-ell)*((w-1)^2-1) = -(b*w*g)) :
    2*d = w*((1-w)*g-(2-w)*ell) := by
  have hzero : b*(2*d - w*((1-w)*g-(2-w)*ell)) = 0 := by
    calc
      _ = (2*b*d + b*(g-ell)*((w-1)^2-1)) + b*w*g := by ring
      _ = 0 := by rw [balance]; ring
  exact sub_eq_zero.mp ((mul_eq_zero.mp hzero).resolve_left hb)

#print axioms secondJet

end AffineOpticalArrival
