import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring

/- In an orthonormal coframe at V = 1, lower both indices of δP/L.
   The resulting map on a symmetric curvature variation has ten slots. -/
namespace AffineScalarCandidate

@[ext] structure Curvature10 where
  tt : ℝ
  tx : ℝ
  ty : ℝ
  tz : ℝ
  xx : ℝ
  xy : ℝ
  xz : ℝ
  yy : ℝ
  yz : ℝ
  zz : ℝ

noncomputable def reverseTrace (h : Curvature10) : Curvature10 :=
  let halfTrace := (-h.tt + h.xx + h.yy + h.zz) / 2
  ⟨-halfTrace - h.tt, -h.tx, -h.ty, -h.tz,
    halfTrace - h.xx, -h.xy, -h.xz, halfTrace - h.yy, -h.yz,
    halfTrace - h.zz⟩

theorem reverseTrace_involutive (h : Curvature10) :
    reverseTrace (reverseTrace h) = h := by
  apply Curvature10.ext <;> dsimp [reverseTrace] <;> ring

end AffineScalarCandidate
