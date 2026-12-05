import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace AEtherFlow.GRBenchmark.SVT

open scoped BigOperators

noncomputable section

abbrev SpatialVector := Fin 3 → ℝ
abbrev SpatialTensor := Fin 3 → Fin 3 → ℝ

def spatialTrace (m : SpatialTensor) : ℝ := ∑ i, m i i

def delta (i j : Fin 3) : ℝ := if i = j then 1 else 0

def temporalScalar (φ : ℝ) : ℝ := -2 * φ

def mixed (transverse gradB : SpatialVector) : SpatialVector := fun i => transverse i + gradB i

def spatial (tt dF hessian : SpatialTensor) (laplacianE H : ℝ) : SpatialTensor :=
  fun i j => tt i j + (dF i j + dF j i) / 2 +
    (hessian i j - delta i j * laplacianE / 3) + delta i j * H / 3

theorem trace_free_scalar_piece (hessian : SpatialTensor) (laplacianE : ℝ)
    (trace_hessian : spatialTrace hessian = laplacianE) :
    spatialTrace (fun i j => hessian i j - delta i j * laplacianE / 3) = 0 := by
  unfold spatialTrace at trace_hessian ⊢
  simp only [Fin.sum_univ_succ, Fin.sum_univ_zero, add_zero, delta, ite_true, one_mul] at trace_hessian ⊢
  linarith

/-- This component-level verification assumes the TT trace and vector
divergence vanish and the scalar Laplacian is its Hessian trace. It does
not construct the global decomposition or its gauge. -/
theorem spatial_trace_is_H (tt dF hessian : SpatialTensor) (laplacianE H : ℝ)
    (trace_tt : spatialTrace tt = 0) (div_F : spatialTrace dF = 0)
    (trace_hessian : spatialTrace hessian = laplacianE) :
    spatialTrace (spatial tt dF hessian laplacianE H) = H := by
  unfold spatialTrace at trace_tt div_F trace_hessian ⊢
  simp only [spatial, Fin.sum_univ_succ, Fin.sum_univ_zero, add_zero, delta, ite_true, one_mul] at *
  linarith

end

end AEtherFlow.GRBenchmark.SVT
