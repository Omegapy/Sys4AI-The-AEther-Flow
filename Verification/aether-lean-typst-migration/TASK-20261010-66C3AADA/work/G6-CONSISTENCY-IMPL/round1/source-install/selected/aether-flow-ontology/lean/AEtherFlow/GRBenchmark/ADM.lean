import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Option
import Mathlib.Data.Fintype.Sum
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.NormNum

namespace AEtherFlow.GRBenchmark.ADM

abbrev SpatialIndex := Fin 3
abbrev SpatialComponents := SpatialIndex → SpatialIndex → ℝ

/-- Three diagonal and three independent off-diagonal components. -/
abbrev SymmetricCoordinates := Fin 3 ⊕ Fin 3
abbrev PhaseCoordinates := SymmetricCoordinates ⊕ SymmetricCoordinates

/-- One lapse and three shift multipliers in the gravitational bulk count. -/
abbrev ConstraintLabels := Option (Fin 3)

def coordinates (h : SpatialComponents) : SymmetricCoordinates → ℝ
  | .inl i => h i i
  | .inr k => if k = 0 then h 0 1 else if k = 1 then h 0 2 else h 1 2

theorem coordinates_determine_symmetric (h g : SpatialComponents)
    (hSym : ∀ i j, h i j = h j i) (gSym : ∀ i j, g i j = g j i)
    (same : coordinates h = coordinates g) : h = g := by
  have e00 : h 0 0 = g 0 0 := congrFun same (.inl 0)
  have e11 : h 1 1 = g 1 1 := congrFun same (.inl 1)
  have e22 : h 2 2 = g 2 2 := congrFun same (.inl 2)
  have e01 : h 0 1 = g 0 1 := by simpa [coordinates] using congrFun same (.inr 0)
  have e02 : h 0 2 = g 0 2 := by simpa [coordinates] using congrFun same (.inr 1)
  have e12 : h 1 2 = g 1 2 := by simpa [coordinates] using congrFun same (.inr 2)
  have e10 := (hSym 1 0).trans (e01.trans (gSym 1 0).symm)
  have e20 := (hSym 2 0).trans (e02.trans (gSym 2 0).symm)
  have e21 := (hSym 2 1).trans (e12.trans (gSym 2 1).symm)
  funext i j
  fin_cases i <;> fin_cases j <;> assumption

theorem component_count : Fintype.card SymmetricCoordinates = 6 := by
  norm_num [SymmetricCoordinates, Fintype.card_sum]

theorem phase_component_count : Fintype.card PhaseCoordinates = 12 := by
  norm_num [PhaseCoordinates, Fintype.card_sum, component_count]

theorem multiplier_count : Fintype.card ConstraintLabels = 4 := by
  norm_num [ConstraintLabels, Fintype.card_option]

/-- Arithmetic once regular independent first-class reduction has been justified. -/
theorem conditional_count_arithmetic :
    2 * Fintype.card ConstraintLabels = 8 ∧
    Fintype.card PhaseCoordinates - 2 * Fintype.card ConstraintLabels = 4 ∧
    (Fintype.card PhaseCoordinates - 2 * Fintype.card ConstraintLabels) / 2 = 2 := by
  rw [phase_component_count, multiplier_count]
  decide

end AEtherFlow.GRBenchmark.ADM
