import AEtherFlow.Countermodels.RegularFlowConformal
import Mathlib.Basic.Real.Basic
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

set_option autoImplicit false

namespace AEtherFlow.Countermodels.RegularFlowRealMatrix

open AEtherFlow.Countermodels.RegularFlowConformal

/-- Index the ordered real coordinate basis by the four axes of the finite theorem. -/
def axisOfIndex (i : Fin 4) : Axis :=
  match i.val with
  | 0 => .t
  | 1 => .x
  | 2 => .y
  | _ => .z

def indexOfAxis : Axis → Fin 4
  | .t => 0
  | .x => 1
  | .y => 2
  | .z => 3

/-- Diagonal entries in order are 1, 2, 2, and 1/4. -/
noncomputable def eigenvalue (i : Fin 4) : ℝ :=
  (fourTimesDiagonal (axisOfIndex i) : ℝ) / 4

noncomputable def sourceSymmetry : Matrix (Fin 4) (Fin 4) ℝ :=
  Matrix.diagonal eigenvalue

/-- Literal matrix congruence for every real matrix of nonzero determinant
and every real multiplier. Real symmetric forms and positive multipliers
are included. This independently prepared template supplies the type. -/
theorem noRealMatrixConformal
    (G : Matrix (Fin 4) (Fin 4) ℝ) (c : ℝ) (nondegenerate : G.det ≠ 0)
    (conformal : sourceSymmetry.transpose * G * sourceSymmetry = c • G) : False := by
  sorry

end AEtherFlow.Countermodels.RegularFlowRealMatrix
