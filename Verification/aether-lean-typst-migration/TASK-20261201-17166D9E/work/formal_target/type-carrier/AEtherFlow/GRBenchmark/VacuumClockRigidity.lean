import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

set_option autoImplicit false

namespace AEtherFlow.GRBenchmark.VacuumClockRigidity

/-- Dimensionless inverse conformal scale on a unit-speed timelike source geodesic,
with proper time centered between two distinct unit-scale samples. -/
noncomputable def clockScale (a b k t : ℝ) : ℝ := a + b * t - k * t ^ 2 / 2

/-- Finite implication used by the three-interval and two-free-fall-interval
clock tests. Samples are interior unit-scale values supplied by a separate
continuous argument. The normal entries are components in a spacelike frame. -/
theorem centered_clock_data_determine_jet
    (a b k nx ny nz r : ℝ)
    (center_positive : 0 < a)
    (radius_positive : 0 < r)
    (vacuum_trace : -(b ^ 2) + nx ^ 2 + ny ^ 2 + nz ^ 2 = 2 * k * a)
    (left_sample : clockScale a b k (-r) = 1)
    (right_sample : clockScale a b k r = 1)
    (extra_data : (∃ w : ℝ, r < w ∧ clockScale a b k w = 1) ∨
      (nx = 0 ∧ ny = 0 ∧ nz = 0)) :
    a = 1 ∧ b = 0 ∧ k = 0 ∧ nx = 0 ∧ ny = 0 ∧ nz = 0 := by
  -- Independent specification. A separate Task assignment supplies the proof.
  sorry

end AEtherFlow.GRBenchmark.VacuumClockRigidity
