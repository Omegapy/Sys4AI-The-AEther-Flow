import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

set_option autoImplicit false

namespace AffineCauchyCandidate

/-- Fourier state for one differentiated wave and the shared conserved density.
The covector points along the first spatial coordinate. -/
@[ext] structure State where
  p : ℝ
  x : ℝ
  y : ℝ
  z : ℝ
  d : ℝ

def symbol (h l m n a b e k : ℝ) (v : State) : State :=
  ⟨h*v.p + l*v.x + m*v.y + n*v.z + k*v.d,
   v.p+b*v.y+e*v.z, -a*v.y, -a*v.z, -a*v.d⟩

def polynomial (h l a : ℝ) (v w u t : State) : State :=
  let C (v₀ v₁ v₂ v₃ : ℝ) := v₃+(a-h)*v₂-(l+a*h)*v₁-a*l*v₀
  ⟨C v.p w.p u.p t.p, C v.x w.x u.x t.x, C v.y w.y u.y t.y,
   C v.z w.z u.z t.z, C v.d w.d u.d t.d⟩

/-- The full five-component system, including its density gradient, is
annihilated by (X+a)(X²-hX-l) for all real entries of the reduced symbol. -/
theorem cubic_annihilator (h l m n a b e k : ℝ) (v : State) :
    let S := symbol h l m n a b e k
    polynomial h l a v (S v) (S (S v)) (S (S (S v))) = ⟨0,0,0,0,0⟩ := by
  ext <;> dsimp [symbol, polynomial] <;> ring

/-- A nonzero separation from the wave roots supplies a density eigenvector.
The density component is one, even when the material velocity is zero. -/
theorem density_lift (h l m n a b e k : ℝ) (gap : l-a*(h+a) ≠ 0) :
    let δ := l-a*(h+a)
    symbol h l m n a b e k ⟨a*k/δ,-k/δ,0,0,1⟩ =
      ⟨-a*(a*k/δ), -a*(-k/δ), 0, 0, -a⟩ := by
  ext <;> dsimp [symbol] <;> field_simp [gap] <;> ring

end AffineCauchyCandidate
