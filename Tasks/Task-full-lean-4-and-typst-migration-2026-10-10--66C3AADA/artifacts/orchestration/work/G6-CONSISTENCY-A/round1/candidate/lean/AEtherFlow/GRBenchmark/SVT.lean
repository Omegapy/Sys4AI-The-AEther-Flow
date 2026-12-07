import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace AEtherFlow.GRBenchmark.SVT

noncomputable section

abbrev SpatialIndex := Fin 3
abbrev SpatialTensor := SpatialIndex → SpatialIndex → ℝ

def delta (i j : SpatialIndex) : ℝ := if i = j then 1 else 0

def spatialTrace (h : SpatialTensor) : ℝ := h 0 0 + h 1 1 + h 2 2

def timeTimeComponent (φ : ℝ) : ℝ := -2 * φ

def timeSpaceComponent (solenoidal scalarGradient : SpatialIndex → ℝ) : SpatialIndex → ℝ :=
  fun i => solenoidal i + scalarGradient i

def vectorPart (derivative : SpatialTensor) : SpatialTensor :=
  fun i j => (derivative i j + derivative j i) / 2

def scalarTraceFreePart (hessian : SpatialTensor) : SpatialTensor :=
  fun i j => hessian i j - delta i j * spatialTrace hessian / 3

def spatialPart (tt vectorDerivative hessian : SpatialTensor) (H : ℝ) : SpatialTensor :=
  fun i j => tt i j + vectorPart vectorDerivative i j + scalarTraceFreePart hessian i j + delta i j * H / 3

theorem vector_part_trace (derivative : SpatialTensor) :
    spatialTrace (vectorPart derivative) = spatialTrace derivative := by
  unfold spatialTrace vectorPart
  ring

theorem scalar_hessian_part_trace_free (hessian : SpatialTensor) :
    spatialTrace (scalarTraceFreePart hessian) = 0 := by
  norm_num [spatialTrace, scalarTraceFreePart, delta] <;> ring

/-- The scalar H is the trace when the TT and vector parts satisfy the named conditions. -/
theorem spatial_part_trace (tt vectorDerivative hessian : SpatialTensor) (H : ℝ)
    (hTT : spatialTrace tt = 0) (hDivergence : spatialTrace vectorDerivative = 0) :
    spatialTrace (spatialPart tt vectorDerivative hessian H) = H := by
  unfold spatialTrace at hTT hDivergence
  norm_num [spatialTrace, spatialPart, vectorPart, scalarTraceFreePart, delta]
  linarith only [hTT, hDivergence]

end

end AEtherFlow.GRBenchmark.SVT
