import Mathlib.Geometry.Manifold.Instances.Real

/-! The Euclidean normed model supplies charts for the smooth arena witness.
There is no distinguished metric, clock, matter field or source evolution in
the source arena predicate. Euclidean space is one witness for the stated
smooth clause and does not select the topology of the source hypothesis.
-/

namespace FoundationsA.Arena

open scoped Manifold ContDiff

abbrev Model4 := EuclideanSpace ℝ (Fin 4)

def SmoothArena (M : Type*) [TopologicalSpace M] [ChartedSpace Model4 M] : Prop :=
  IsManifold (𝓡 4) ∞ M

theorem euclidean_witness : SmoothArena Model4 ∧ Nonempty Model4 ∧
    Module.finrank ℝ Model4 = 4 := by
  refine ⟨?_, ⟨0⟩, ?_⟩
  · unfold SmoothArena
    infer_instance
  · exact finrank_euclideanSpace_fin

end FoundationsA.Arena
