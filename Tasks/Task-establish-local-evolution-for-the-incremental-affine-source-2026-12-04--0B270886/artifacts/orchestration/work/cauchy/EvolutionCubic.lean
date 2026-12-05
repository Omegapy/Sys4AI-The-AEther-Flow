import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

set_option autoImplicit false

namespace CauchyEvolutionCandidate

@[ext] structure Spatial where
  x : ℝ
  y : ℝ
  z : ℝ

def dot (u v : Spatial) : ℝ := u.x*v.x + u.y*v.y + u.z*v.z

def lin (a : ℝ) (u : Spatial) (b : ℝ) (v : Spatial) : Spatial :=
  ⟨a*u.x+b*v.x, a*u.y+b*v.y, a*u.z+b*v.z⟩

def mul (a : ℝ) (u : Spatial) : Spatial := ⟨a*u.x,a*u.y,a*u.z⟩

@[ext] structure Jet where
  p : ℝ
  s : Spatial
  d : ℝ

def sumJet (a : ℝ) (u : Jet) (b : ℝ) (v : Jet) : Jet :=
  ⟨a*u.p+b*v.p, lin a u.s b v.s, a*u.d+b*v.d⟩

def step (n b L : Spatial) (h c : ℝ) (v : Jet) : Jet :=
  ⟨h*v.p + dot L v.s + c*v.d,
   lin (v.p+dot b v.s) n (-dot b n) v.s,
   -dot b n*v.d⟩

def longitudinal (n : Spatial) (p k : ℝ) : Jet := ⟨p,mul k n,0⟩

/-- Shifting the augmented wave symbol by the material speed puts every vector
in its two-dimensional longitudinal subspace, including the forcing by density. -/
theorem shifted_long (n b L : Spatial) (h c : ℝ) (v : Jet) :
    sumJet 1 (step n b L h c v) (dot b n) v =
    longitudinal n ((h+dot b n)*v.p+dot L v.s+c*v.d) (v.p+dot b v.s) := by
  ext <;> simp [sumJet, step, longitudinal, lin, mul, dot] <;> ring

theorem step_long (n b L : Spatial) (h c p k : ℝ) :
    step n b L h c (longitudinal n p k) =
    longitudinal n (h*p + dot L n*k) p := by
  ext <;> simp [step, longitudinal, lin, mul, dot] <;> ring

/-- The three-factor annihilator of the full one-wave, one-density symbol,
in arbitrary spatial direction and with arbitrary real forcing, tilt and shift.
Reality and separation of its three roots require the independent timelike gap. -/
theorem augmented_cubic (n b L : Spatial) (h c : ℝ) (v : Jet) :
    let A := step n b L h c
    let u := sumJet 1 (A v) (dot b n) v
    A (A u) = sumJet h (A u) (dot L n) u := by
  dsimp only
  rw [shifted_long, step_long, step_long]
  ext <;> simp [sumJet, longitudinal, lin, mul, dot] <;> ring

/-- The only non-isometric part of the inverse seed derivative acts on its
temporal entry and normalized spatial trace. This is the universal upper bound. -/
theorem seed_trace_bound (a b r : ℝ) (hr : r^2=3) (positive : 0<r) :
    (-a+r*b)^2+(-2*b)^2 ≤ (1+r)^2*(a^2+b^2) := by
  have ident : (3+2*r)*((4+2*r)*(a^2+b^2)-((-a+r*b)^2+(-2*b)^2)) =
      ((3+2*r)*a+r*b)^2 := by
    linear_combination -2*r*b^2*hr
  have pos : 0<3+2*r := by linarith
  have prod : 0≤(3+2*r)*((4+2*r)*(a^2+b^2)-((-a+r*b)^2+(-2*b)^2)) := ident.symm ▸ sq_nonneg _
  have nonneg := nonneg_of_mul_nonneg_right prod pos
  have factor : (1+r)^2=4+2*r := by nlinarith
  rw [factor]
  linarith

end CauchyEvolutionCandidate
