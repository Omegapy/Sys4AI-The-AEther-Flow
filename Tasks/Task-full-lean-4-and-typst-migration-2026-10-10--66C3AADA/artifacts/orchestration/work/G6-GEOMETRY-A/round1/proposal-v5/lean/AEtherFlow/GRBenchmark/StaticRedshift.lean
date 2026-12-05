import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! Static positive lapse and the scalar steps after the conserved
    Killing-energy argument. No moving-endpoint Doppler claim is included. -/

namespace AEtherFlow.GRBenchmark.GeometryStaticRedshift

theorem proper_time_factor (N : ℝ) (positive : 0 < N) : Real.sqrt (N ^ 2) = N := by
  rw [Real.sqrt_sq_eq_abs, abs_of_pos positive]

theorem endpoint_ratio (NE NR energy nuE nuR : ℝ) (hE : 0 < NE) (hR : 0 < NR)
    (positive_energy : 0 < energy) (emitter : nuE = energy / NE)
    (receiver : nuR = energy / NR) : nuR / nuE = NE / NR := by
  rw [emitter, receiver]
  field_simp [ne_of_gt hE, ne_of_gt hR, ne_of_gt positive_energy]
  <;> ring

theorem exact_ratio_remainder (NE NR x y e r : ℝ) (hN : NR ≠ 0)
    (emitter : NE = 1 + x + e) (receiver : NR = 1 + y + r) :
    NE / NR - 1 - (x - y) = (e - r - (x - y) * (y + r)) / NR := by
  rw [receiver] at hN
  rw [emitter, receiver]
  field_simp [hN]
  <;> ring

end AEtherFlow.GRBenchmark.GeometryStaticRedshift
