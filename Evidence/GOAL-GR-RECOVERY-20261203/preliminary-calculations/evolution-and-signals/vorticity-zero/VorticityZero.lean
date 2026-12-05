import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

set_option autoImplicit false
namespace VorticityZero

structure Triple where
  x : ℝ
  y : ℝ
  z : ℝ

private def zero : Triple := ⟨0,0,0⟩
private def add (a b : Triple) : Triple := ⟨a.x+b.x,a.y+b.y,a.z+b.z⟩
private def scale (k : ℝ) (a : Triple) : Triple := ⟨k*a.x,k*a.y,k*a.z⟩
private def dot (a b : Triple) : ℝ := a.x*b.x+a.y*b.y+a.z*b.z
def cross (a b : Triple) : Triple :=
  ⟨a.y*b.z-a.z*b.y, a.z*b.x-a.x*b.z, a.x*b.y-a.y*b.x⟩
def det3 (u v w : Triple) : ℝ := dot u (cross v w)
/-- One column of a derivative of the cross product, by the product rule. -/
def column (a b da db : Triple) : Triple := add (cross da b) (cross a db)

private theorem coordinates (a b : Triple)
    (hx : a.x=b.x) (hy : a.y=b.y) (hz : a.z=b.z) : a=b := by
  cases a
  cases b
  simp_all

private theorem annihilator (a u v w : Triple)
    (hu : dot a u=0) (hv : dot a v=0) (hw : dot a w=0)
    (invertible : det3 u v w ≠ 0) : a=zero := by
  have adj : scale (det3 u v w) a =
      add (scale (dot a u) (cross v w))
        (add (scale (dot a v) (cross w u)) (scale (dot a w) (cross u v))) := by
    apply coordinates <;> dsimp [scale,add,det3,dot,cross] <;> ring
  rw [hu,hv,hw] at adj
  have hx := congrArg Triple.x adj
  have hy := congrArg Triple.y adj
  have hz := congrArg Triple.z adj
  simp [scale,add] at hx hy hz
  exact coordinates a zero (hx.resolve_left invertible)
    (hy.resolve_left invertible)
    (hz.resolve_left invertible)

private theorem first_orthogonal (a b da db : Triple) (h : cross a b=zero) :
    dot a (column a b da db)=0 := by
  calc
    _ = -(dot da (cross a b)) := by dsimp [dot,column,add,cross]; ring
    _ = 0 := by rw [h]; simp [zero,dot]

private theorem second_orthogonal (a b da db : Triple) (h : cross a b=zero) :
    dot b (column a b da db)=0 := by
  calc
    _ = -(dot db (cross a b)) := by dsimp [dot,column,add,cross]; ring
    _ = 0 := by rw [h]; simp [zero,dot]

/-- A cross product vanishing at a point cannot have an invertible
three-by-three first derivative there. The six derivative inputs are free. -/
theorem singular_at_zero (a b da₁ da₂ da₃ db₁ db₂ db₃ : Triple)
    (vanishes : cross a b = ⟨0,0,0⟩) :
    det3 (column a b da₁ db₁) (column a b da₂ db₂) (column a b da₃ db₃)=0 := by
  by_contra inv
  have ha := annihilator a _ _ _ (first_orthogonal a b da₁ db₁ vanishes)
    (first_orthogonal a b da₂ db₂ vanishes) (first_orthogonal a b da₃ db₃ vanishes) inv
  have hb := annihilator b _ _ _ (second_orthogonal a b da₁ db₁ vanishes)
    (second_orthogonal a b da₂ db₂ vanishes) (second_orthogonal a b da₃ db₃ vanishes) inv
  rw [ha,hb] at inv
  simp [zero,det3,dot,column,cross,add] at inv

/-- Determinant of the marked vorticity derivative in the constrained example. -/
theorem prepared_jet :
    det3 ⟨1/24,0,0⟩ ⟨0,1/24,0⟩ ⟨0,0,-1/12⟩ = -(1/6912 : ℝ) := by
  norm_num [det3,dot,cross]

end VorticityZero
