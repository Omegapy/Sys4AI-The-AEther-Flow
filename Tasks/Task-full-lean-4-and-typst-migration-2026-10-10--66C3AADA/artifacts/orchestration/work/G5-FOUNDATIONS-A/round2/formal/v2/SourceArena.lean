import Mathlib.Geometry.Manifold.IsManifold.Basic
import Mathlib.LinearAlgebra.Dimension.Constructions

/-! Candidate F01/A04: a smooth real four-dimensional arena only.
The mathematical manifold convention here is Hausdorff and second countable.
No metric, matter, clock, physical realization, or source-order field is supplied.
-/
open scoped Manifold ContDiff

namespace FoundationsA.Source
abbrev R4 := Fin 4 → ℝ

/-- Dimension is fixed by the chart model; topology on the carrier stays a parameter. -/
structure Arena (M : Type*) [TopologicalSpace M] [ChartedSpace R4 M] : Prop where
  smooth : IsManifold (𝓘(ℝ, R4)) ∞ M
  hausdorff : T2Space M
  second_countable : SecondCountableTopology M

theorem model_dimension : Module.finrank ℝ R4 = 4 := by
  exact Module.finrank_fin_fun ℝ

/-- The ordinary charted space on real four-space is an actual smooth witness. -/
theorem ordinary_real_four_space : Arena R4 := by
  exact ⟨inferInstance, inferInstance, inferInstance⟩

theorem witness_nonempty : Nonempty R4 := ⟨0⟩

/-- The witness only supplies the arena clause, independent of later source data. -/
theorem arena_clause_realized :
    Arena R4 ∧ Module.finrank ℝ R4 = 4 ∧ Nonempty R4 :=
  ⟨ordinary_real_four_space, model_dimension, witness_nonempty⟩
end FoundationsA.Source
