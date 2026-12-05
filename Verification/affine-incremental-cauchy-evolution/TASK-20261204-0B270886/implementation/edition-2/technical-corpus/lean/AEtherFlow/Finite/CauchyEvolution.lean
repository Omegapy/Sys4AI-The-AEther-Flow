import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

namespace AEtherFlow.Finite.CauchyEvolution

/-- Three spatial coordinates in the ordered basis of the frozen question. -/
abbrev Spatial := ℝ × ℝ × ℝ

/-- Momentum, three spatial covector components, and density perturbation. -/
abbrev State := ℝ × Spatial × ℝ

noncomputable def spatialDot (v w : Spatial) : ℝ :=
  v.1 * w.1 + v.2.1 * w.2.1 + v.2.2 * w.2.2

noncomputable def spatialAdd (v w : Spatial) : Spatial :=
  (v.1 + w.1, v.2.1 + w.2.1, v.2.2 + w.2.2)

noncomputable def spatialSub (v w : Spatial) : Spatial :=
  (v.1 - w.1, v.2.1 - w.2.1, v.2.2 - w.2.2)

noncomputable def spatialScale (r : ℝ) (v : Spatial) : Spatial :=
  (r * v.1, r * v.2.1, r * v.2.2)

noncomputable def stateAdd (v w : State) : State :=
  (v.1 + w.1, spatialAdd v.2.1 w.2.1, v.2.2 + w.2.2)

noncomputable def stateScale (r : ℝ) (v : State) : State :=
  (r * v.1, spatialScale r v.2.1, r * v.2.2)

noncomputable def symbol (n b L : Spatial) (h c : ℝ) (v : State) : State :=
  let a := spatialDot b n
  (h * v.1 + spatialDot L v.2.1 + c * v.2.2,
   spatialSub (spatialScale (v.1 + spatialDot b v.2.1) n) (spatialScale a v.2.1),
   (-a) * v.2.2)

/-- Exact proposition independently specified before a proof is supplied. -/
def augmentedCubicStatement : Prop :=
  ∀ (n b L : Spatial) (h c : ℝ) (v : State),
    let a := spatialDot b n
    let q := spatialDot L n
    let A := symbol n b L h c
    let u := stateAdd (A v) (stateScale a v)
    A (A u) = stateAdd (stateScale h (A u)) (stateScale q u)

/-- A state in the direction of n with vanishing density. -/
noncomputable def waveState (n : Spatial) (x y : ℝ) : State :=
  (x, spatialScale y n, 0)

/-- Contracting a scaled triple scales its coordinate contraction. -/
theorem dot_scaled (w n : Spatial) (y : ℝ) :
    spatialDot w (spatialScale y n) = spatialDot w n * y := by
  dsimp only [spatialDot, spatialScale]
  rw [mul_comm _ y, mul_add, mul_add, mul_left_comm w.1 y,
    mul_left_comm w.2.1 y, mul_left_comm w.2.2 y]

/-- The advective terms cancel in one spatial coordinate. -/
theorem wave_coordinate (x a y z : ℝ) :
    (x + a * y) * z - a * (y * z) = x * z := by
  rw [add_mul, mul_assoc, add_sub_cancel_right]

/-- The shift by the advection coefficient kills density and the transverse terms. -/
theorem shifted_state (n b L : Spatial) (h c : ℝ) (v : State) :
    stateAdd (symbol n b L h c v) (stateScale (spatialDot b n) v) =
      waveState n (h * v.1 + spatialDot L v.2.1 + c * v.2.2 + spatialDot b n * v.1)
        (v.1 + spatialDot b v.2.1) := by
  refine Prod.ext rfl (Prod.ext ?_ ?_)
  · exact Prod.ext (sub_add_cancel _ _)
      (Prod.ext (sub_add_cancel _ _) (sub_add_cancel _ _))
  · change -(spatialDot b n) * v.2.2 + spatialDot b n * v.2.2 = 0
    rw [neg_mul, neg_add_cancel]

/-- On the two wave coefficients the symbol maps (x,y) to (h*x+q*y,x). -/
theorem wave_action (n b L : Spatial) (h c x y : ℝ) :
    symbol n b L h c (waveState n x y) = waveState n (h*x + spatialDot L n*y) x := by
  refine Prod.ext ?_ (Prod.ext ?_ ?_)
  · change h*x + spatialDot L (spatialScale y n) + c*0 = h*x + spatialDot L n*y
    rw [dot_scaled, mul_zero, add_zero]
  · change spatialSub (spatialScale (x + spatialDot b (spatialScale y n)) n)
        (spatialScale (spatialDot b n) (spatialScale y n)) = spatialScale x n
    rw [dot_scaled]
    exact Prod.ext (wave_coordinate x (spatialDot b n) y n.1)
      (Prod.ext (wave_coordinate x (spatialDot b n) y n.2.1)
        (wave_coordinate x (spatialDot b n) y n.2.2))
  · exact mul_zero _

/-- Coordinate distributivity combines two states in the same spatial direction. -/
theorem combine_coordinate (h q x y z : ℝ) :
    (h*x + q*y)*z = h*(x*z) + q*(y*z) := by
  rw [add_mul, mul_assoc, mul_assoc]

/-- The two wave coefficients obey the quadratic recurrence. -/
theorem wave_recurrence (n : Spatial) (h q x y : ℝ) :
    waveState n (h*(h*x + q*y) + q*x) (h*x + q*y) =
      stateAdd (stateScale h (waveState n (h*x + q*y) x))
        (stateScale q (waveState n x y)) := by
  refine Prod.ext rfl (Prod.ext ?_ ?_)
  · exact Prod.ext (combine_coordinate h q x y n.1)
      (Prod.ext (combine_coordinate h q x y n.2.1) (combine_coordinate h q x y n.2.2))
  · change 0 = h*0 + q*0
    rw [mul_zero, mul_zero, add_zero]

/-- The cubic annihilates the displayed real wave-and-density block. -/
theorem augmented_cubic :
  ∀ (n b L : Spatial) (h c : ℝ) (v : State),
    let a := spatialDot b n
    let q := spatialDot L n
    let A := symbol n b L h c
    let u := stateAdd (A v) (stateScale a v)
    A (A u) = stateAdd (stateScale h (A u)) (stateScale q u) := by
  intro n b L h c v
  dsimp only
  simp only [shifted_state, wave_action]
  apply wave_recurrence

#print axioms augmented_cubic

end AEtherFlow.Finite.CauchyEvolution
