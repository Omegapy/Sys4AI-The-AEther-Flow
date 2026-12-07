import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring

namespace VacuumMeasurement

/-- The three integration intervals give three distinct interior points
    with inverse conformal scale one. This lemma handles the quadratic only. -/
theorem three_reciprocal_mean_nodes
    (a b c x y z : ℝ) (hxy : x < y) (hyz : y < z)
    (hx : a * x * x + b * x + c = 1)
    (hy : a * y * y + b * y + c = 1)
    (hz : a * z * z + b * z + c = 1) :
    a = 0 ∧ b = 0 ∧ c = 1 := by
  have secant (u v : ℝ) (huv : u < v)
      (hu : a * u * u + b * u + c = 1)
      (hv : a * v * v + b * v + c = 1) : a * (u + v) + b = 0 := by
    have hprod : (u - v) * (a * (u + v) + b) = 0 := by
      calc
        _ = (a * u * u + b * u + c) - (a * v * v + b * v + c) := by ring
        _ = 0 := by rw [hu, hv]; ring
    exact (mul_eq_zero.mp hprod).resolve_left (sub_ne_zero.mpr (ne_of_lt huv))
  have h₁ := secant x y hxy hx hy
  have h₂ := secant y z hyz hy hz
  have hprod : a * (x - z) = 0 := by
    calc
      _ = (a * (x + y) + b) - (a * (y + z) + b) := by ring
      _ = 0 := by rw [h₁, h₂]; ring
  have ha := (mul_eq_zero.mp hprod).resolve_right (sub_ne_zero.mpr (ne_of_lt (lt_trans hxy hyz)))
  have hb : b = 0 := by simpa [ha] using h₁
  exact ⟨ha, hb, by simpa [ha, hb] using hx⟩

#print axioms three_reciprocal_mean_nodes

end VacuumMeasurement
