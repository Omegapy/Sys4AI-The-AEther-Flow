import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.NormNum

namespace AEtherFlow.GRBenchmark.ADM

/-- The symmetric spatial metric and its momentum each have six independent
components. This finite carrier models the regular local gravitational bulk count. -/
abbrev LocalPhase := Fin 6 → ℝ
abbrev PhaseCoordinates := LocalPhase × LocalPhase

/-- One Hamiltonian and three momentum constraint values in a regular patch. -/
abbrev ConstraintValues := ℝ × (Fin 3 → ℝ)

theorem phase_coordinate_count : Module.finrank ℝ PhaseCoordinates = 12 := by
  simp [PhaseCoordinates, LocalPhase, Module.finrank_prod]

theorem constraint_coordinate_count : Module.finrank ℝ ConstraintValues = 4 := by
  simp [ConstraintValues, Module.finrank_prod]

/-- Independence is the range-rank premise. Gauge tangency is represented by a
subspace of the actual kernel. The source's field-theoretic first-class and
regularity hypotheses are upstream of this local linear dimension calculation. -/
theorem regular_local_reduction (dConstraints : PhaseCoordinates →ₗ[ℝ] ConstraintValues)
    (gauge : Submodule ℝ (LinearMap.ker dConstraints))
    (hindependent : Module.finrank ℝ (LinearMap.range dConstraints) = 4)
    (hgauge : Module.finrank ℝ gauge = 4) :
    Module.finrank ℝ (LinearMap.ker dConstraints) = 8 ∧
    Module.finrank ℝ ((LinearMap.ker dConstraints) ⧸ gauge) = 4 := by
  have hconstraint := dConstraints.finrank_range_add_finrank_ker
  rw [hindependent, phase_coordinate_count] at hconstraint
  have hkernel : Module.finrank ℝ (LinearMap.ker dConstraints) = 8 := by omega
  have hquotient := gauge.finrank_quotient_add_finrank
  rw [hgauge, hkernel] at hquotient
  exact ⟨hkernel, by omega⟩

/-- Arithmetic after the regular local reduction, kept separate from the
construction of ADM constraints, their brackets, and gauge orbits. -/
theorem count_arithmetic : 2 * 4 = (8 : ℕ) ∧ 12 - 8 = (4 : ℕ) ∧ 4 / 2 = (2 : ℕ) := by
  norm_num

end AEtherFlow.GRBenchmark.ADM
