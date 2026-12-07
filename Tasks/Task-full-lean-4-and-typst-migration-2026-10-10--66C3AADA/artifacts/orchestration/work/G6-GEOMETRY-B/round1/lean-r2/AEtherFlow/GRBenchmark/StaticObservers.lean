import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace AEtherFlow.GRBenchmark.StaticObservers

/-- The log lapse derivative after the metric connection has supplied N'/N. -/
theorem log_lapse_gradient (N : ℝ → ℝ) (Nprime x c : ℝ)
    (positive : 0 < N x) (dN : HasDerivAt N Nprime x) :
    c ^ 2 * deriv (fun y => Real.log (N y)) x = c ^ 2 * Nprime / N x := by
  rw [(dN.log (ne_of_gt positive)).deriv]
  ring

theorem monopole_outward (G M r : ℝ) (hG : 0 < G) (hM : 0 < M) (hr : 0 < r) :
    0 < G * M / r ^ 2 := by
  positivity

end AEtherFlow.GRBenchmark.StaticObservers
