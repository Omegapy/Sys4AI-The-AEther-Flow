import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace AEtherFlow.GRBenchmark.Raychaudhuri

open scoped BigOperators
variable {I : Type*} [Fintype I] [DecidableEq I]

/-- Squared Frobenius norm in an orthonormal spatial frame. -/
noncomputable def squared (A : Matrix I I ℝ) : ℝ :=
  ∑ i, ∑ j, A i j ^ 2

theorem shear_sign (S : Matrix I I ℝ) (symmetric : ∀ i j, S j i = S i j) :
    Matrix.trace (S * S) = squared S := by
  unfold Matrix.trace squared
  apply Finset.sum_congr rfl
  intro i _
  simp only [Matrix.diag_apply, Matrix.mul_apply]
  apply Finset.sum_congr rfl
  intro j _
  rw [symmetric i j, pow_two]

theorem vorticity_sign (W : Matrix I I ℝ) (antisymmetric : ∀ i j, W j i = -W i j) :
    Matrix.trace (W * W) = -squared W := by
  unfold Matrix.trace squared
  rw [← Finset.sum_neg_distrib]
  apply Finset.sum_congr rfl
  intro i _
  simp only [Matrix.diag_apply, Matrix.mul_apply]
  rw [← Finset.sum_neg_distrib]
  apply Finset.sum_congr rfl
  intro j _
  rw [antisymmetric i j]
  ring

theorem mixed_trace_zero (S W : Matrix I I ℝ) (symmetric : S.transpose = S)
    (antisymmetric : W.transpose = -W) :
    Matrix.trace (S * W) = 0 := by
  have h := Matrix.trace_transpose_mul S W
  rw [symmetric, antisymmetric, Matrix.mul_neg, Matrix.trace_neg] at h
  linarith

/-- Reassemble the scalar evolution from the ordered Ricci and contraction
identities. The divergence here is the full spacetime divergence. -/
theorem evolution (theta thetaDot divA ricciUU ordered shearSquared vortSquared : ℝ)
    (commutation : divA = ordered + thetaDot + ricciUU)
    (contraction : ordered = theta ^ 2 / 3 + shearSquared - vortSquared) :
    thetaDot = -(theta ^ 2 / 3) - shearSquared + vortSquared + divA - ricciUU := by
  linarith

theorem divergence_split (full projected along normSquared c : ℝ)
    (projection : projected = full + along / c ^ 2)
    (orthogonalityDerivative : along = -normSquared) :
    full = projected + normSquared / c ^ 2 := by
  rw [projection, orthogonalityDerivative]
  ring

end AEtherFlow.GRBenchmark.Raychaudhuri
