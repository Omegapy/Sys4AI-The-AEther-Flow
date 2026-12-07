import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! Exact components in the stated circular stationary-axisymmetric chart.
    Frobenius and frame-dragging observables require separate arguments. -/

namespace AEtherFlow.GRBenchmark.GeometryZAMO

theorem circular_chart_components (N c gamma Omega gtt gtphi : ℝ)
    (hN : 0 < N) (hgamma : 0 < gamma)
    (time_component : gtt = -(N ^ 2) * c ^ 2 + gamma * Omega ^ 2)
    (mixed_component : gtphi = -gamma * Omega) :
    gtt / N + gtphi * (Omega / N) = -N * c ^ 2 ∧
      gtphi / N + gamma * (Omega / N) = 0 ∧
      -gtphi / gamma = Omega := by
  constructor
  · rw [time_component, mixed_component]
    field_simp [ne_of_gt hN]
    <;> ring
  constructor
  · rw [mixed_component]
    field_simp [ne_of_gt hN]
    <;> ring
  · rw [mixed_component]
    field_simp [ne_of_gt hgamma]
    <;> ring

end AEtherFlow.GRBenchmark.GeometryZAMO
