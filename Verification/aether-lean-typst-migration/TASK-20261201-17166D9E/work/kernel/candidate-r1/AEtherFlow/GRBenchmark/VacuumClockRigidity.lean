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
  unfold clockScale at left_sample right_sample
  have hbr : b * r = 0 := by nlinarith only [left_sample, right_sample]
  have hb : b = 0 := by
    rcases mul_eq_zero.mp hbr with hb | hr
    · exact hb
    · linarith only [radius_positive, hr]
  rw [hb] at right_sample vacuum_trace
  have hk : k = 0 := by
    rcases extra_data with ⟨w, hw, sample⟩ | ⟨hx, hy, hz⟩
    · unfold clockScale at sample
      rw [hb] at sample
      have product : k * (w - r) * (w + r) = 0 := by
        nlinarith only [sample, right_sample]
      rcases mul_eq_zero.mp product with h | h
      · rcases mul_eq_zero.mp h with h | h
        · exact h
        · linarith only [hw, h]
      · linarith only [hw, radius_positive, h]
    · rw [hx, hy, hz] at vacuum_trace
      have product : k * a = 0 := by nlinarith only [vacuum_trace]
      rcases mul_eq_zero.mp product with h | h
      · exact h
      · linarith only [center_positive, h]
  rw [hk] at right_sample vacuum_trace
  have ha : a = 1 := by nlinarith only [right_sample]
  have vanish (x y z : ℝ) (sum : x ^ 2 + y ^ 2 + z ^ 2 = 0) : x = 0 := by
    have product : x * x = 0 := by
      nlinarith only [sum, sq_nonneg x, sq_nonneg y, sq_nonneg z]
    rcases mul_eq_zero.mp product with h | h <;> exact h
  refine ⟨ha, hb, hk, vanish nx ny nz ?_, vanish ny nz nx ?_, vanish nz nx ny ?_⟩ <;>
    nlinarith only [vacuum_trace]

end AEtherFlow.GRBenchmark.VacuumClockRigidity
