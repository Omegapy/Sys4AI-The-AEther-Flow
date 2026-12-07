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

/-- The augmented cubic annihilates the displayed real wave-and-density block. -/
theorem augmented_cubic :
  ∀ (n b L : Spatial) (h c : ℝ) (v : State),
    let a := spatialDot b n
    let q := spatialDot L n
    let A := symbol n b L h c
    let u := stateAdd (A v) (stateScale a v)
    A (A u) = stateAdd (stateScale h (A u)) (stateScale q u) := by
  intro n b L h c v
  let a := spatialDot b n
  let q := spatialDot L n
  let A := symbol n b L h c
  let u := stateAdd (A v) (stateScale a v)
  let W : ℝ → ℝ → State := fun x y => (x, spatialScale y n, 0)
  let m := h * v.1 + spatialDot L v.2.1 + c * v.2.2 + a * v.1
  let t := v.1 + spatialDot b v.2.1
  -- Shifting removes the density and leaves a spatial multiple of n.
  have shifted : u = W m t := by
    refine Prod.ext ?_ (Prod.ext (Prod.ext ?_ (Prod.ext ?_ ?_)) ?_)
    all_goals dsimp only [u, A, W, a, m, t, symbol, stateAdd, stateScale,
      spatialAdd, spatialSub, spatialScale]
    all_goals ring
  -- The pair of coefficients evolves by (x,y) ↦ (h*x+q*y,x).
  have step (x y : ℝ) : A (W x y) = W (h * x + q * y) x := by
    refine Prod.ext ?_ (Prod.ext (Prod.ext ?_ (Prod.ext ?_ ?_)) ?_)
    all_goals dsimp only [A, W, q, symbol, spatialDot, spatialSub, spatialScale]
    all_goals ring
  change A (A u) = stateAdd (stateScale h (A u)) (stateScale q u)
  simp only [shifted, step]
  refine Prod.ext ?_ (Prod.ext (Prod.ext ?_ (Prod.ext ?_ ?_)) ?_)
  all_goals dsimp only [W, stateAdd, stateScale, spatialAdd, spatialScale]
  all_goals ring

#print axioms augmented_cubic

end AEtherFlow.Finite.CauchyEvolution
