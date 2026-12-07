import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring

set_option autoImplicit false

namespace AEtherFlow.GRBenchmark.MagneticWaveSymbol

/-- Determinant of a symmetric three by three operator with independent
entries xx, xz, yy and zz. Its xy and yz entries vanish. -/
noncomputable def planeBlockDet (xx xz yy zz : ℝ) : ℝ :=
  yy * (xx * zz - xz ^ 2)

/-- Electric Maxwell wave operator with the wave covector (p, 0, q),
unit inverse permeability and relative permittivity diag(1, 1, s). -/
noncomputable def electricSymbolDet (w p q s : ℝ) : ℝ :=
  planeBlockDet (w ^ 2 - q ^ 2) (p * q) (w ^ 2 - p ^ 2 - q ^ 2)
    (s * w ^ 2 - p ^ 2)

/-- The zero-frequency companion and the two physical dispersion factors.
The polynomial identity extends to arbitrary real s; positive s is imposed
when interpreting the factors in the electromagnetic material model. -/
theorem electricSymbol_factorization (w p q s : ℝ) :
    electricSymbolDet w p q s =
      w ^ 2 * (w ^ 2 - p ^ 2 - q ^ 2) * (s * (w ^ 2 - q ^ 2) - p ^ 2) := by
  have block (W P Z : ℝ) :
      (W - Z) * (s * W - P) - P * Z = W * (s * (W - Z) - P) := by
    ring
  -- Use the multiplicative structures already frozen with the real ring.
  letI : CommMonoid ℝ := @CommSemiring.toCommMonoid ℝ (@CommRing.toCommSemiring ℝ Real.commRing)
  letI : Semigroup ℝ := @Monoid.toSemigroup ℝ Real.instMonoid
  unfold electricSymbolDet planeBlockDet
  rw [mul_pow, block, ← mul_assoc, mul_comm (w ^ 2 - p ^ 2 - q ^ 2) (w ^ 2)]

end AEtherFlow.GRBenchmark.MagneticWaveSymbol
