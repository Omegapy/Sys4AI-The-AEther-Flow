import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp

set_option autoImplicit false

namespace DustCompletion

/-- Normal-frame energy and momentum determine a positive subluminal dust state.
The three momenta are components in an orthonormal spatial frame. -/
theorem reconstruct (D x y z : ℝ) (hD : 0 < D) (dom : x^2+y^2+z^2 < D^2) :
    let vx := x/D
    let vy := y/D
    let vz := z/D
    let speed := vx^2+vy^2+vz^2
    let ρ := D-(x^2+y^2+z^2)/D
    0 < ρ ∧ speed < 1 ∧ ρ/(1-speed) = D ∧
    D*vx = x ∧ D*vy = y ∧ D*vz = z := by
  dsimp only
  have ne : D ≠ 0 := ne_of_gt hD
  have speed : (x/D)^2+(y/D)^2+(z/D)^2 = (x^2+y^2+z^2)/D^2 := by
    field_simp [ne]
  have lt : (x/D)^2+(y/D)^2+(z/D)^2 < 1 := by
    rw [speed]
    exact (div_lt_one (sq_pos_of_pos hD)).2 dom
  have gap : 0 < 1-((x/D)^2+(y/D)^2+(z/D)^2) := sub_pos.mpr lt
  have mass : D-(x^2+y^2+z^2)/D = D*(1-((x/D)^2+(y/D)^2+(z/D)^2)) := by
    rw [speed]
    field_simp [ne]
  exact ⟨mass.symm ▸ mul_pos hD gap, lt, (div_eq_iff (ne_of_gt gap)).2 mass,
    by field_simp [ne], by field_simp [ne], by field_simp [ne]⟩

/-- Any subluminal state with the same measured energy and three momenta
has this velocity and proper density. -/
theorem unique_state (D x y z ρ vx vy vz : ℝ) (hD : 0 < D)
    (slow : vx^2+vy^2+vz^2 < 1) (energy : ρ/(1-(vx^2+vy^2+vz^2))=D)
    (px : D*vx=x) (py : D*vy=y) (pz : D*vz=z) :
    vx=x/D ∧ vy=y/D ∧ vz=z/D ∧ ρ=D-(x^2+y^2+z^2)/D := by
  have ne := ne_of_gt hD
  have ax : vx=x/D := (eq_div_iff ne).2 (by rw [mul_comm]; exact px)
  have ay : vy=y/D := (eq_div_iff ne).2 (by rw [mul_comm]; exact py)
  have az : vz=z/D := (eq_div_iff ne).2 (by rw [mul_comm]; exact pz)
  refine ⟨ax,ay,az,?_⟩
  have mass := (div_eq_iff (ne_of_gt (sub_pos.mpr slow))).1 energy
  rw [mass,ax,ay,az]
  field_simp [ne]

end DustCompletion
