import Mathlib.Geometry.Manifold.Instances.Real
import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.LinearAlgebra.FiniteDimensional.Defs

/-! The source arena has only a smooth four-dimensional manifold structure.
Its concrete nonempty witness is not a model of any undefined source flow. -/
namespace FoundationsB.Arena
open scoped Manifold ContDiff
abbrev RealFour := EuclideanSpace ℝ (Fin 4)

def IsSourceArena (M : Type*) [TopologicalSpace M] [ChartedSpace RealFour M] : Prop :=
  IsManifold (𝓘(ℝ, RealFour)) ∞ M

theorem realFour_smooth : IsSourceArena RealFour := by
  unfold IsSourceArena
  infer_instance

theorem realFour_dimension : Module.finrank ℝ RealFour = 4 := by
  simp [RealFour]

theorem realFour_nonempty : Nonempty RealFour := ⟨0⟩

end FoundationsB.Arena
