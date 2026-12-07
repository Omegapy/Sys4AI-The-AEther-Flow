import FoundationsB.RestDimension
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.LinearAlgebra.Matrix.ToLin

/-! Trace of the exact projector in an arbitrary four-element basis.
The result quantifies over the basis; it is not restricted to a diagonal metric.
The separate attempted LinearMap.trace interface remains preserved. -/
noncomputable section
namespace FoundationsB.RestTrace
open FoundationsB.RestDimension
universe v
variable {V : Type v} [AddCommGroup V] [Module ℝ V]

theorem rank_one_trace (b : Module.Basis (Fin 4) ℝ V) (f : V →ₗ[ℝ] ℝ) (u : V) :
    Matrix.trace (LinearMap.toMatrix b b (f.smulRight u)) = f u := by
  rw [LinearMap.toMatrix_smulRight, Matrix.trace_vecMulVec]
  change (∑ i : Fin 4, b.repr u i * f (b i)) = f u
  have h := congrArg f (b.sum_repr u)
  simpa only [map_sum, map_smul, smul_eq_mul] using h

theorem trace_three_in_every_basis (b : Module.Basis (Fin 4) ℝ V)
    (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u : V)
    (hc : 0 < c) (hu : g u u = -(c ^ 2)) :
    Matrix.trace (LinearMap.toMatrix b b (projectorLinear g c u)) = 3 := by
  rw [projectorLinear, map_add, map_smul, Matrix.trace_add, Matrix.trace_smul,
    LinearMap.toMatrix_id, Matrix.trace_one, rank_one_trace, hu]
  norm_num
  field_simp [ne_of_gt hc]
  <;> ring

theorem independent_of_basis (b d : Module.Basis (Fin 4) ℝ V)
    (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u : V)
    (hc : 0 < c) (hu : g u u = -(c ^ 2)) :
    Matrix.trace (LinearMap.toMatrix b b (projectorLinear g c u)) =
      Matrix.trace (LinearMap.toMatrix d d (projectorLinear g c u)) := by
  rw [trace_three_in_every_basis b g c u hc hu, trace_three_in_every_basis d g c u hc hu]

end FoundationsB.RestTrace
