import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Positivity

namespace AEtherFlow.GRBenchmark.StaticObservers

/-- The leading radial derivative of the exterior monopole is positive
under the stated mass, coupling and radius assumptions. -/
theorem monopole_outward (G M r : ℝ) (hG : 0 < G) (hM : 0 < M) (hr : 0 < r) :
    0 < G * M / r ^ 2 := by
  positivity

end AEtherFlow.GRBenchmark.StaticObservers
