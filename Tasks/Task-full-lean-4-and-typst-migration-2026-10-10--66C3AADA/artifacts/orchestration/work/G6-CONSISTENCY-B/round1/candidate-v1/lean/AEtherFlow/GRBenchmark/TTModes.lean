import Mathlib.LinearAlgebra.Matrix.Notation
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace AEtherFlow.GRBenchmark.TTModes

noncomputable section

abbrev PolarizationMatrix := Matrix (Fin 3) (Fin 3) ℝ

def matrix (plus cross : ℝ) : PolarizationMatrix :=
  !![plus, cross, 0; cross, -plus, 0; 0, 0, 0]

/-- For nonzero z wavenumber, k Hᵢ₂ = 0 forces the z column to vanish.
Symmetry supplies the row. The trace condition fixes H₁₁ = -H₀₀. -/
theorem z_propagating_representation (H : PolarizationMatrix) {k : ℝ} (hk : k ≠ 0)
    (symmetric : ∀ i j, H i j = H j i) (transverse : ∀ i, k * H i 2 = 0)
    (traceless : H 0 0 + H 1 1 + H 2 2 = 0) : H = matrix (H 0 0) (H 0 1) := by
  have hcol (i : Fin 3) : H i 2 = 0 := (mul_eq_zero.mp (transverse i)).resolve_left hk
  have hrow (i : Fin 3) : H 2 i = 0 := (symmetric 2 i).trans (hcol i)
  have hdiag : H 1 1 = -H 0 0 := by rw [hcol 2] at traceless; linarith
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [matrix, hcol, hrow, hdiag, symmetric 1 0]

/-- Conversely every pair realizes the two amplitudes in this fixed direction. -/
theorem realizes_amplitudes (plus cross k : ℝ) :
    (∀ i j, matrix plus cross i j = matrix plus cross j i) ∧
    (∀ i, k * matrix plus cross i 2 = 0) ∧
    matrix plus cross 0 0 + matrix plus cross 1 1 + matrix plus cross 2 2 = 0 := by
  refine ⟨?_, ?_, ?_⟩
  · intro i j
    fin_cases i <;> fin_cases j <;> simp [matrix]
  · intro i
    fin_cases i <;> simp [matrix]
  · simp [matrix]

theorem unique_amplitudes {p q r s : ℝ} (h : matrix p q = matrix r s) : p = r ∧ q = s := by
  constructor
  · simpa [matrix] using congrFun (congrFun h 0) 0
  · simpa [matrix] using congrFun (congrFun h 0) 1

end

end AEtherFlow.GRBenchmark.TTModes
