import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

namespace AEtherFlow.GRBenchmark.FlatPerturbations

noncomputable section

/-- Temporal and spatial second derivatives are inputs at one flat-coordinate
point. Here c converts t to the length-valued coordinate x⁰ = ct. -/
def flatWave (c timeSecond spatialLaplacian : ℝ) : ℝ := -timeSecond / c ^ 2 + spatialLaplacian

/-- Specialize the written Ricci-flat wave equation after its curvature action
vanishes. The full covariant linearization is upstream. -/
theorem minkowski_specialization (c timeSecond spatialLaplacian curvatureAction : ℝ)
    (flat : curvatureAction = 0)
    (wave : flatWave c timeSecond spatialLaplacian + 2 * curvatureAction = 0) :
    flatWave c timeSecond spatialLaplacian = 0 := by
  simpa [flat] using wave

/-- The flat divergence of the trace-adjusted active gauge shift has the
shown contraction after commuting derivatives. The two equal gradient
terms are named separately to expose their cancellation. -/
theorem flat_gauge_divergence (old boxXi divergenceGradient traceGradient : ℝ)
    (commutation : divergenceGradient = traceGradient) :
    old + (boxXi + divergenceGradient - traceGradient) = old + boxXi := by
  rw [commutation]
  ring

theorem residual_gauge_wave (old boxXi divergenceGradient traceGradient : ℝ)
    (oldGauge : old = 0) (commutation : divergenceGradient = traceGradient) :
    old + (boxXi + divergenceGradient - traceGradient) = 0 ↔ boxXi = 0 := by
  rw [flat_gauge_divergence old boxXi divergenceGradient traceGradient commutation, oldGauge, zero_add]

end

end AEtherFlow.GRBenchmark.FlatPerturbations
