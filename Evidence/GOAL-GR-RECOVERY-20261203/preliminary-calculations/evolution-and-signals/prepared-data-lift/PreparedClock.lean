import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring

namespace PreparedClock

/-- Evaluate the preserved oscillator area form on an arbitrary tangent vector.
The initial canonical coordinate is q and the initial momentum divided by ω is r.
The parameter τ is proper time. The hypothesis is the circle identity of the rotation. -/
theorem rotated_area (c s q r dq dr ω dτ : ℝ) (unit : c^2 + s^2 = 1) :
    (r*c-q*s)*(dq*c+dr*s+ω*(r*c-q*s)*dτ)
      - (q*c+r*s)*(dr*c-dq*s-ω*(q*c+r*s)*dτ)
    = r*dq-q*dr+ω*(q^2+r^2)*dτ := by
  calc
    _ = (c^2+s^2)*(r*dq-q*dr+ω*(q^2+r^2)*dτ) := by ring
    _ = _ := by rw [unit, one_mul]

/-- Propagation of the oscillator contact constraint from its initial value.
No nonzero amplitude or phase-chart hypothesis is required for this algebra.
The hypothesis `initial` represents the initial spatial equation evaluated on
the selected tangent, and `mass` fixes the oscillator rest-energy law. -/
theorem propagated_contact (c s q r dq dr ω m μ dτ dθ B : ℝ)
    (unit : c^2+s^2=1) (mass : μ=m+(ω^2/2)*(q^2+r^2))
    (initial : dθ+ω*r*dq = -μ*B) :
    let q1 := q*c+r*s
    let r1 := r*c-q*s
    let dq1 := dq*c+dr*s+ω*r1*dτ
    let dr1 := dr*c-dq*s-ω*q1*dτ
    let dθ1 := dθ+m*dτ-(ω/2)*(dr1*q1+r1*dq1-dr*q-r*dq)
    dθ1+ω*r1*dq1 = μ*(dτ-B) := by
  dsimp only
  have area := rotated_area c s q r dq dr ω dτ unit
  calc
    _ = dθ+m*dτ+(ω/2)*
          ((r*c-q*s)*(dq*c+dr*s+ω*(r*c-q*s)*dτ) -
           (q*c+r*s)*(dr*c-dq*s-ω*(q*c+r*s)*dτ) + dr*q+r*dq) := by ring
    _ = (dθ+ω*r*dq)+(m+(ω^2/2)*(q^2+r^2))*dτ := by rw [area]; ring
    _ = μ*(dτ-B) := by rw [initial, ← mass]; ring

end PreparedClock
