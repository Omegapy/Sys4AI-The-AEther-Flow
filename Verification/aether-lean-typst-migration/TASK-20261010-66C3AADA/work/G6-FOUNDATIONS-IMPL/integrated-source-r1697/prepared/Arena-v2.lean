import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Geometry.Manifold.IsManifold.Basic

/-! The smooth four-dimensional arena clause and its real Euclidean witness. -/

open scoped ContDiff

namespace AEtherFlow.Source

abbrev R4 := EuclideanSpace ℝ (Fin 4)

def Arena (M : Type*) [TopologicalSpace M] [ChartedSpace R4 M] : Prop :=
  IsManifold (modelWithCornersSelf ℝ R4) ∞ M

theorem model_dimension : Module.finrank ℝ R4 = 4 := finrank_euclideanSpace_fin

theorem ordinary_real_four_space : Arena R4 := by
  unfold Arena
  infer_instance

theorem witness_nonempty : Nonempty R4 := ⟨0⟩

theorem witness_hausdorff : T2Space R4 := inferInstance

theorem witness_second_countable : SecondCountableTopology R4 := inferInstance

theorem arena_clause_realized :
    Arena R4 ∧ Module.finrank ℝ R4 = 4 ∧ Nonempty R4 :=
  ⟨ordinary_real_four_space, model_dimension, witness_nonempty⟩

end AEtherFlow.Source
