import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

set_option autoImplicit false

namespace AEtherFlow.Finite.MagneticCompression

noncomputable def z (p : ℝ) : ℝ :=
  2 * (p ^ 2 - 1) / (1 + p ^ 2) ^ 2

noncomputable def f (p η : ℝ) : ℝ :=
  (1 - η) * (4 * p ^ 3 / (1 + p ^ 2) ^ 2) + η * (1 + z p)

noncomputable def fZ (p η : ℝ) : ℝ :=
  (1 - η) * p + η

noncomputable def fZZ (p η : ℝ) : ℝ :=
  (1 - η) * (1 + p ^ 2) ^ 3 / (4 * p * (3 - p ^ 2))

noncomputable def numerator (p η : ℝ) : ℝ :=
  (fZ p η) ^ 2 * (f p η - z p * fZ p η) -
    f p η * fZZ p η * (f p η - 3 * z p * fZ p η)

/-- The four independent interval bounds are the full list of hypotheses. -/
theorem numerator_pos (p η : ℝ)
    (hpLo : 1 ≤ p) (hpHi : p ≤ 7 / 6) (hηLo : 0 < η) (hηHi : η ≤ 1) :
    0 < numerator p η := by
  sorry

end AEtherFlow.Finite.MagneticCompression
