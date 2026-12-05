import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.BilinearForm.Basic
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FinCases

/-! Pointwise signature (-+++) presented by an arbitrary Lorentz frame.
The frame is not required to align with the observer. Rest positivity and the
future pairing sign are derived from the indefinite diagonal form. This module
supplies no smooth metric field, connection, source structure or field equation.
-/
namespace FoundationsA.LorentzAlgebra
abbrev R4 := Fin 4 → ℝ

def eta (x y : R4) : ℝ :=
  -x 0 * y 0 + x 1 * y 1 + x 2 * y 2 + x 3 * y 3

def spatialSq (x : R4) : ℝ := (x 1)^2 + (x 2)^2 + (x 3)^2

def spatialDot (x y : R4) : ℝ := x 1 * y 1 + x 2 * y 2 + x 3 * y 3

noncomputable def form : LinearMap.BilinForm ℝ R4 :=
  LinearMap.mk₂ ℝ eta
    (by intro x z y; simp only [eta, Pi.add_apply]; ring)
    (by intro a x y; simp only [eta, Pi.smul_apply, smul_eq_mul]; ring)
    (by intro x y z; simp only [eta, Pi.add_apply]; ring)
    (by intro a x y; simp only [eta, Pi.smul_apply, smul_eq_mul]; ring)

theorem spatialSq_nonneg (x : R4) : 0 ≤ spatialSq x := by
  exact add_nonneg (add_nonneg (sq_nonneg _) (sq_nonneg _)) (sq_nonneg _)

theorem lagrange_identity (u x : R4) :
    spatialSq u * spatialSq x - (spatialDot u x)^2 =
      (u 1*x 2-u 2*x 1)^2 + (u 1*x 3-u 3*x 1)^2 + (u 2*x 3-u 3*x 2)^2 := by
  unfold spatialSq spatialDot
  ring

theorem spatial_cauchy (u x : R4) : (spatialDot u x)^2 ≤ spatialSq u * spatialSq x := by
  have h := add_nonneg (add_nonneg (sq_nonneg (u 1*x 2-u 2*x 1))
    (sq_nonneg (u 1*x 3-u 3*x 1))) (sq_nonneg (u 2*x 3-u 3*x 2))
  rw [← lagrange_identity] at h
  linarith

theorem normalized_time_square (u : R4) (c : ℝ) (hu : eta u u = -(c^2)) :
    (u 0)^2 = spatialSq u + c^2 := by
  unfold eta spatialSq at *
  nlinarith

theorem normalized_time_ne_zero (u : R4) (c : ℝ) (hc : 0<c)
    (hu : eta u u = -(c^2)) : u 0 ≠ 0 := by
  have h := normalized_time_square u c hu
  have hs := spatialSq_nonneg u
  have hp := sq_pos_of_pos hc
  intro hz
  rw [hz] at h
  nlinarith

theorem orthogonal_spatial_positive (u x : R4) (c : ℝ) (hc : 0<c)
    (hu : eta u u = -(c^2)) (hx : eta u x = 0) (hne : x ≠ 0) :
    0 < spatialSq x := by
  have hu0 := normalized_time_ne_zero u c hc hu
  by_contra h
  have hs : spatialSq x = 0 := le_antisymm (le_of_not_gt h) (spatialSq_nonneg x)
  have h1 : x 1 = 0 := by unfold spatialSq at hs; nlinarith [sq_nonneg (x 2), sq_nonneg (x 3), sq_nonneg (x 1)]
  have h2 : x 2 = 0 := by unfold spatialSq at hs; nlinarith [sq_nonneg (x 1), sq_nonneg (x 3), sq_nonneg (x 2)]
  have h3 : x 3 = 0 := by unfold spatialSq at hs; nlinarith [sq_nonneg (x 1), sq_nonneg (x 2), sq_nonneg (x 3)]
  have hx0 : x 0 = 0 := by
    have hm : u 0 * x 0 = 0 := by simpa [eta, h1, h2, h3] using congrArg Neg.neg hx
    exact (mul_eq_zero.mp hm).resolve_left hu0
  apply hne
  funext i
  fin_cases i <;> simp [hx0,h1,h2,h3]

theorem rest_positive_coordinates (u x : R4) (c : ℝ) (hc : 0<c)
    (hu : eta u u = -(c^2)) (hx : eta u x = 0) (hne : x ≠ 0) :
    0 < eta x x := by
  have hu0 := normalized_time_ne_zero u c hc hu
  have hu2 := normalized_time_square u c hu
  have hsp := orthogonal_spatial_positive u x c hc hu hx hne
  have hux : u 0 * x 0 = spatialDot u x := by unfold eta spatialDot at *; linarith
  have key : (u 0)^2 * eta x x = c^2 * spatialSq x +
      (spatialSq u * spatialSq x - (spatialDot u x)^2) := by
    calc
      (u 0)^2 * eta x x = (u 0)^2 * spatialSq x - (u 0*x 0)^2 := by unfold eta spatialSq; ring
      _ = (spatialSq u+c^2)*spatialSq x-(spatialDot u x)^2 := by rw [hu2,hux]
      _ = _ := by ring
  have hp : 0 < (u 0)^2 * eta x x := by
    rw [key]
    exact add_pos_of_pos_of_nonneg (mul_pos (sq_pos_of_pos hc) hsp)
      (sub_nonneg.mpr (spatial_cauchy u x))
  exact (mul_pos_iff_of_pos_left (sq_pos_of_ne_zero hu0)).mp hp

theorem future_pairing_coordinates (u w : R4) (hu : eta u u < 0) (hw : eta w w < 0)
    (hu0 : 0<u 0) (hw0 : 0<w 0) : eta u w < 0 := by
  have hu2 : spatialSq u < (u 0)^2 := by unfold eta spatialSq at *; nlinarith
  have hw2 : spatialSq w < (w 0)^2 := by unfold eta spatialSq at *; nlinarith
  have hs : spatialSq u*spatialSq w < (u 0)^2*(w 0)^2 := by
    calc
      spatialSq u*spatialSq w ≤ (u 0)^2*spatialSq w :=
        mul_le_mul_of_nonneg_right (le_of_lt hu2) (spatialSq_nonneg w)
      _ < (u 0)^2*(w 0)^2 := mul_lt_mul_of_pos_left hw2 (sq_pos_of_pos hu0)
  have hd2 : (spatialDot u w)^2 < (u 0*w 0)^2 := by
    have he : (u 0*w 0)^2 = (u 0)^2*(w 0)^2 := by ring
    rw [he]
    exact lt_of_le_of_lt (spatial_cauchy u w) hs
  have hd : spatialDot u w < u 0*w 0 := by nlinarith [mul_pos hu0 hw0]
  unfold eta spatialDot at *
  linarith

universe v
variable {V : Type v} [AddCommGroup V] [Module ℝ V]
/-- An explicit presentation of Lorentzian signature on a four-dimensional space.
It contains no rest-positivity or observer-adapted-frame premise. -/
structure LorentzFrame (g : LinearMap.BilinForm ℝ V) where
  coordinates : V ≃ₗ[ℝ] R4
  pairing : ∀ x y, g x y = eta (coordinates x) (coordinates y)

theorem rest_positive (g : LinearMap.BilinForm ℝ V) (F : LorentzFrame g)
    (c : ℝ) (u x : V) (hc : 0<c) (hu : g u u = -(c^2))
    (hx : g u x = 0) (hne : x ≠ 0) : 0 < g x x := by
  rw [F.pairing u u] at hu
  rw [F.pairing u x] at hx
  rw [F.pairing x x]
  apply rest_positive_coordinates _ _ c hc hu hx
  intro hz
  apply hne
  apply F.coordinates.injective
  simpa using hz

theorem future_pairing (g : LinearMap.BilinForm ℝ V) (F : LorentzFrame g)
    (u w : V) (hu : g u u < 0) (hw : g w w < 0)
    (hu0 : 0 < F.coordinates u 0) (hw0 : 0 < F.coordinates w 0) : g u w < 0 := by
  rw [F.pairing u u] at hu
  rw [F.pairing w w] at hw
  rw [F.pairing u w]
  exact future_pairing_coordinates _ _ hu hw hu0 hw0

noncomputable def standardFrame : LorentzFrame form where
  coordinates := LinearEquiv.refl ℝ R4
  pairing := by intro x y; rfl

def restObserver (c : ℝ) : R4 := fun i => if i=0 then c else 0

theorem restObserver_normalized (c : ℝ) : eta (restObserver c) (restObserver c) = -(c^2) := by
  simp [eta,restObserver,pow_two]

theorem restObserver_future (c : ℝ) (hc : 0<c) : 0 < restObserver c 0 := by
  simpa [restObserver] using hc
end FoundationsA.LorentzAlgebra
