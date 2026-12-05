import Mathlib.Geometry.Manifold.Instances.Real

open scoped Manifold ContDiff

namespace FoundationsB

abbrev Coordinates4 := EuclideanSpace ℝ (Fin 4)

/-- The smooth dimension-four arena clause alone. This statement contains
no metric, matter, time, or mathematical type for the source placeholder. -/
def SmoothArena (A : Type*) [TopologicalSpace A] [ChartedSpace Coordinates4 A] : Prop :=
  IsManifold (𝓡 4) ∞ A

theorem coordinates_have_dimension_four : Module.finrank ℝ Coordinates4 = 4 :=
  finrank_euclideanSpace_fin

theorem smooth_arena_witness : SmoothArena Coordinates4 := by
  unfold SmoothArena
  infer_instance

theorem smooth_arena_witness_nonempty : Nonempty Coordinates4 := ⟨0⟩

theorem smooth_arena_witness_hausdorff : T2Space Coordinates4 := inferInstance

theorem smooth_arena_witness_second_countable : SecondCountableTopology Coordinates4 :=
  inferInstance

end FoundationsB
