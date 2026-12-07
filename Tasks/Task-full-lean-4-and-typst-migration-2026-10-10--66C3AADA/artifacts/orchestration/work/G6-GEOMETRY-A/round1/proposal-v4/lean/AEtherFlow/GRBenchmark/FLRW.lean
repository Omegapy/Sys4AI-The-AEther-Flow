import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Adopted-GR scalar algebra after the indicated geometric reductions.
    Density is mass-equivalent, p is pressure, and c is positive.
    The geometric equations and differentiability hypotheses are inputs. -/

namespace AEtherFlow.GRBenchmark.GeometryFLRW

theorem contracted_trace_reverse
    (c G pi rho p Lambda traceT Tuu ricciUU : ℝ) (hc : 0 < c)
    (htrace : traceT = -rho * c ^ 2 + 3 * p) (hTuu : Tuu = rho * c ^ 4)
    (hEinstein : ricciUU = (8 * pi * G / c ^ 4) * (Tuu + c ^ 2 / 2 * traceT) - Lambda * c ^ 2) :
    ricciUU = 4 * pi * G * (rho + 3 * p / c ^ 2) - Lambda * c ^ 2 := by
  rw [hEinstein, htrace, hTuu]
  field_simp [ne_of_gt hc]
  <;> ring

theorem scale_acceleration (c G pi rho p Lambda H theta dtheta addotOverA ricciUU : ℝ)
    (htheta : theta = 3 * H) (hquotient : dtheta = 3 * (addotOverA - H ^ 2))
    (hRay : dtheta = -(theta ^ 2) / 3 - ricciUU)
    (hRicci : ricciUU = 4 * pi * G * (rho + 3 * p / c ^ 2) - Lambda * c ^ 2) :
    addotOverA = -(4 * pi * G / 3) * (rho + 3 * p / c ^ 2) + Lambda * c ^ 2 / 3 := by
  rw [htheta, hRicci] at hRay
  nlinarith only [hquotient, hRay]

end AEtherFlow.GRBenchmark.GeometryFLRW
