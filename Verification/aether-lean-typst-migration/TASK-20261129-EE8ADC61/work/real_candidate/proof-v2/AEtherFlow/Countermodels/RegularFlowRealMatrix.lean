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
  have axis_roundtrip (i : Axis) : axisOfIndex (indexOfAxis i) = i := by
    cases i <;> rfl
  have index_roundtrip : ∀ j : Fin 4, indexOfAxis (axisOfIndex j) = j :=
    Fin.cases rfl (Fin.cases rfl (Fin.cases rfl (Fin.cases rfl (fun j => Fin.elim0 j))))
  let entry (i j : Axis) : ℝ := G (indexOfAxis i) (indexOfAxis j)
  have rows (i : Axis) : ∃ j : Axis, entry i j ≠ 0 := by
    apply Classical.byContradiction
    intro absent
    apply nondegenerate
    apply Matrix.det_eq_zero_of_row_eq_zero (indexOfAxis i)
    intro j
    apply Classical.byContradiction
    intro hj
    apply absent
    refine ⟨axisOfIndex j, ?_⟩
    change G (indexOfAxis i) (indexOfAxis (axisOfIndex j)) ≠ 0
    rw [index_roundtrip j]
    exact hj
  have weight (i : Axis) :
      eigenvalue (indexOfAxis i) * 4 = (fourTimesDiagonal i : ℝ) := by
    change (fourTimesDiagonal (axisOfIndex (indexOfAxis i)) : ℝ) / 4 * 4 = _
    rw [axis_roundtrip i, div_mul_cancel₀ _ (four_ne_zero : (4 : ℝ) ≠ 0)]
  refine noConformalNonzeroRows ℝ 0 (· * ·) (fun n => (n : ℝ))
    (fun _ _ h => Nat.cast_injective h)
    (fun _ _ _ hv h => mul_right_cancel₀ hv h) entry ((4 * 4) * c) rows ?_
  intro i j
  have component := congrArg
    (fun A : Matrix (Fin 4) (Fin 4) ℝ => A (indexOfAxis i) (indexOfAxis j)) conformal
  change ((Matrix.diagonal eigenvalue).transpose * G * Matrix.diagonal eigenvalue)
      (indexOfAxis i) (indexOfAxis j) = c * entry i j at component
  rw [Matrix.diagonal_transpose, Matrix.mul_diagonal, Matrix.diagonal_mul] at component
  change (eigenvalue (indexOfAxis i) * entry i j) * eigenvalue (indexOfAxis j) =
      c * entry i j at component
  change ((fourTimesDiagonal i * fourTimesDiagonal j : Nat) : ℝ) * entry i j =
      ((4 * 4) * c) * entry i j
  rw [Nat.cast_mul, ← weight i, ← weight j]
  calc
    (eigenvalue (indexOfAxis i) * 4) * (eigenvalue (indexOfAxis j) * 4) * entry i j =
        ((eigenvalue (indexOfAxis i) * entry i j) * eigenvalue (indexOfAxis j)) * (4 * 4) := by
          simp only [mul_assoc, mul_comm, mul_left_comm]
    _ = (c * entry i j) * (4 * 4) := congrArg (fun x : ℝ => x * (4 * 4)) component
    _ = ((4 * 4) * c) * entry i j := by simp only [mul_assoc, mul_comm, mul_left_comm]

end AEtherFlow.Countermodels.RegularFlowRealMatrix
