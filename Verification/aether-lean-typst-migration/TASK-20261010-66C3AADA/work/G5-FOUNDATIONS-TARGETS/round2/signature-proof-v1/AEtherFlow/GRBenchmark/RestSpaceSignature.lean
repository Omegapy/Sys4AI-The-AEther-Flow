import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.LinearAlgebra.BilinearForm.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FinCases

/-! Independent pointwise signature definitions and unaccepted statement carriers.
A frame witnesses the metric signature; it is not a globally preferred physical
observer or a source reconstruction. Every theorem is a placeholder. In particular
the named resting/moving theorem carriers are not operative nonvacuity evidence.
The explicit-gamma target belongs to RelativeVelocity and is absent here. -/
noncomputable section
namespace AEtherFlow.GRBenchmark.LorentzSignature

abbrev Four := Fin 4 → ℝ

def spatialSq (x : Four) : ℝ := x 1 ^ 2 + x 2 ^ 2 + x 3 ^ 2

def spatialDot (x y : Four) : ℝ := x 1 * y 1 + x 2 * y 2 + x 3 * y 3

def eta : LinearMap.BilinForm ℝ Four where
  toFun x := {
    toFun := fun y => -(x 0 * y 0) + spatialDot x y
    map_add' := by
      intro y z
      change -(x 0 * (y 0 + z 0)) +
          (x 1 * (y 1 + z 1) + x 2 * (y 2 + z 2) + x 3 * (y 3 + z 3)) =
        (-(x 0 * y 0) + (x 1 * y 1 + x 2 * y 2 + x 3 * y 3)) +
        (-(x 0 * z 0) + (x 1 * z 1 + x 2 * z 2 + x 3 * z 3))
      simp only [mul_add, neg_add]
      ac_rfl
    map_smul' := by
      intro r y
      change -(x 0 * (r * y 0)) +
          (x 1 * (r * y 1) + x 2 * (r * y 2) + x 3 * (r * y 3)) =
        r * (-(x 0 * y 0) + (x 1 * y 1 + x 2 * y 2 + x 3 * y 3))
      rw [mul_left_comm (x 0) r (y 0), mul_left_comm (x 1) r (y 1),
        mul_left_comm (x 2) r (y 2), mul_left_comm (x 3) r (y 3)]
      simp only [mul_add, mul_neg] }
  map_add' := by
    intro x y
    apply LinearMap.ext
    intro z
    change -((x 0 + y 0) * z 0) +
        ((x 1 + y 1) * z 1 + (x 2 + y 2) * z 2 + (x 3 + y 3) * z 3) =
      (-(x 0 * z 0) + (x 1 * z 1 + x 2 * z 2 + x 3 * z 3)) +
      (-(y 0 * z 0) + (y 1 * z 1 + y 2 * z 2 + y 3 * z 3))
    simp only [add_mul, neg_add]
    ac_rfl
  map_smul' := by
    intro r x
    apply LinearMap.ext
    intro y
    change -((r * x 0) * y 0) +
        ((r * x 1) * y 1 + (r * x 2) * y 2 + (r * x 3) * y 3) =
      r * (-(x 0 * y 0) + (x 1 * y 1 + x 2 * y 2 + x 3 * y 3))
    simp only [mul_add, mul_neg, mul_assoc]

theorem eta_apply (x y : Four) : eta x y = -(x 0 * y 0) + spatialDot x y := by sorry

theorem eta_self (x : Four) : eta x x = -(x 0 ^ 2) + spatialSq x := by sorry

theorem eta_symmetric (x y : Four) : eta x y = eta y x := by sorry

theorem spatialSq_nonneg (x : Four) : 0 ≤ spatialSq x := by sorry

theorem spatial_cauchy (x y : Four) : spatialDot x y ^ 2 ≤ spatialSq x * spatialSq y := by sorry

theorem orthogonal_positive (u x : Four) (hu : eta u u < 0)
    (hux : eta u x = 0) (hx : x ≠ 0) : 0 < eta x x := by sorry

theorem future_pairing_negative (u w : Four) (hu : eta u u < 0)
    (hw : eta w w < 0) (fu : 0 < u 0) (fw : 0 < w 0) : eta u w < 0 := by sorry

universe v
variable {V : Type v} [AddCommGroup V] [Module ℝ V]

structure Signature (g : LinearMap.BilinForm ℝ V) where
  frame : V ≃ₗ[ℝ] Four
  metric_eq : ∀ x y, g x y = eta (frame x) (frame y)

theorem rest_positive (g : LinearMap.BilinForm ℝ V) (sig : Signature g)
    (u x : V) (hu : g u u < 0) (hux : g u x = 0) (hx : x ≠ 0) : 0 < g x x := by sorry

theorem symmetric (g : LinearMap.BilinForm ℝ V) (sig : Signature g) (x y : V) :
    g x y = g y x := by sorry

def Future (g : LinearMap.BilinForm ℝ V) (sig : Signature g) (x : V) : Prop :=
  g x x < 0 ∧ 0 < sig.frame x 0

theorem future_inner_negative (g : LinearMap.BilinForm ℝ V) (sig : Signature g)
    (u w : V) (hu : Future g sig u) (hw : Future g sig w) : g u w < 0 := by sorry

end AEtherFlow.GRBenchmark.LorentzSignature

namespace AEtherFlow.GRBenchmark.SignatureExamples
open AEtherFlow.GRBenchmark.LorentzSignature

def standardSignature : Signature eta where
  frame := LinearEquiv.refl ℝ Four
  metric_eq := by intros; rfl

def resting (c : ℝ) : Four := fun i => if i = 0 then c else 0

def moving (c : ℝ) : Four := fun i => if i = 0 then 5*c/4 else if i = 1 then 3*c/4 else 0

theorem resting_normalized (c : ℝ) : eta (resting c) (resting c) = -(c^2) := by sorry

theorem moving_normalized (c : ℝ) : eta (moving c) (moving c) = -(c^2) := by sorry

theorem resting_future (c : ℝ) (hc : 0 < c) : Future eta standardSignature (resting c) := by sorry

theorem moving_future (c : ℝ) (hc : 0 < c) : Future eta standardSignature (moving c) := by sorry

universe v
variable {V : Type v} [AddCommGroup V] [Module ℝ V]

def restSquare (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u x : V) : ℝ :=
  g x x + (g u x)^2 / c^2

theorem restSquare_on_orthogonal (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u x : V)
    (hux : g u x = 0) : restSquare g c u x = g x x := by sorry

end AEtherFlow.GRBenchmark.SignatureExamples
