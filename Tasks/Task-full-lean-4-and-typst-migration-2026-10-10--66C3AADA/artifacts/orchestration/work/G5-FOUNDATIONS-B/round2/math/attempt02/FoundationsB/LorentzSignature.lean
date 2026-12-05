import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.LinearAlgebra.BilinearForm.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FinCases

/-! Pointwise Lorentzian signature and its orthogonal-complement theorem.
A frame witnesses signature; it is not a distinguished physical observer or a
source reconstruction. No smooth global frame is asserted. -/
noncomputable section
namespace FoundationsB.LorentzSignature
abbrev Four := Fin 4 → ℝ

def spatialSq (x : Four) : ℝ := x 1 ^ 2 + x 2 ^ 2 + x 3 ^ 2
def spatialDot (x y : Four) : ℝ := x 1 * y 1 + x 2 * y 2 + x 3 * y 3

def eta : LinearMap.BilinForm ℝ Four where
  toFun x := {
    toFun := fun y => -(x 0 * y 0) + spatialDot x y
    map_add' := by intros; simp [spatialDot]; ring
    map_smul' := by intros; simp [spatialDot]; ring }
  map_add' := by intros; ext; simp [spatialDot]; ring
  map_smul' := by intros; ext; simp [spatialDot]; ring

theorem eta_apply (x y : Four) : eta x y = -(x 0 * y 0) + spatialDot x y := rfl

theorem eta_self (x : Four) : eta x x = -(x 0 ^ 2) + spatialSq x := by
  simp [eta_apply, spatialDot, spatialSq]; ring

theorem eta_symmetric (x y : Four) : eta x y = eta y x := by
  simp [eta_apply, spatialDot]; ring

theorem spatialSq_nonneg (x : Four) : 0 ≤ spatialSq x := by
  dsimp [spatialSq]
  positivity

theorem spatial_cauchy (x y : Four) : spatialDot x y ^ 2 ≤ spatialSq x * spatialSq y := by
  dsimp [spatialDot, spatialSq]
  nlinarith [sq_nonneg (x 1 * y 2 - x 2 * y 1),
    sq_nonneg (x 1 * y 3 - x 3 * y 1), sq_nonneg (x 2 * y 3 - x 3 * y 2)]

theorem orthogonal_positive (u x : Four) (hu : eta u u < 0)
    (hux : eta u x = 0) (hx : x ≠ 0) : 0 < eta x x := by
  have hU := spatialSq_nonneg u
  have hX := spatialSq_nonneg x
  have ht : spatialSq u < u 0 ^ 2 := by rw [eta_self] at hu; linarith
  have heq : spatialDot u x = u 0 * x 0 := by rw [eta_apply] at hux; linarith
  have hcs := spatial_cauchy u x
  rw [heq] at hcs
  by_contra hnot
  have hbound : spatialSq x ≤ x 0 ^ 2 := by
    have := le_of_not_gt hnot
    rw [eta_self] at this
    linarith
  have hmul := mul_le_mul_of_nonneg_left hbound hU
  have hzero : x 0 = 0 := by
    by_contra hn
    have hpos := mul_pos (sub_pos.mpr ht) (sq_pos_of_ne_zero hn)
    nlinarith
  have hsmall : spatialSq x ≤ 0 := by simpa [hzero] using hbound
  have h1 : x 1 = 0 := by
    dsimp [spatialSq] at hsmall
    nlinarith [sq_nonneg (x 1), sq_nonneg (x 2), sq_nonneg (x 3)]
  have h2 : x 2 = 0 := by
    dsimp [spatialSq] at hsmall
    nlinarith [sq_nonneg (x 1), sq_nonneg (x 2), sq_nonneg (x 3)]
  have h3 : x 3 = 0 := by
    dsimp [spatialSq] at hsmall
    nlinarith [sq_nonneg (x 1), sq_nonneg (x 2), sq_nonneg (x 3)]
  apply hx
  ext i
  fin_cases i <;> simp_all

theorem future_pairing_negative (u w : Four) (hu : eta u u < 0)
    (hw : eta w w < 0) (fu : 0 < u 0) (fw : 0 < w 0) : eta u w < 0 := by
  have hU := spatialSq_nonneg u
  have ht : spatialSq u < u 0 ^ 2 := by rw [eta_self] at hu; linarith
  have hs : spatialSq w < w 0 ^ 2 := by rw [eta_self] at hw; linarith
  have hm1 := mul_le_mul_of_nonneg_left (le_of_lt hs) hU
  have hm2 := mul_lt_mul_of_pos_right ht (sq_pos_of_pos fw)
  have hc := spatial_cauchy u w
  have htime := mul_pos fu fw
  by_contra hn
  have hd : u 0 * w 0 ≤ spatialDot u w := by
    have := le_of_not_gt hn
    rw [eta_apply] at this
    linarith
  nlinarith

universe v
variable {V : Type v} [AddCommGroup V] [Module ℝ V]

structure Signature (g : LinearMap.BilinForm ℝ V) where
  frame : V ≃ₗ[ℝ] Four
  metric_eq : ∀ x y, g x y = eta (frame x) (frame y)

theorem rest_positive (g : LinearMap.BilinForm ℝ V) (sig : Signature g)
    (u x : V) (hu : g u u < 0) (hux : g u x = 0) (hx : x ≠ 0) : 0 < g x x := by
  rw [sig.metric_eq] at hu hux ⊢
  apply orthogonal_positive (sig.frame u) (sig.frame x) hu hux
  intro he
  apply hx
  exact sig.frame.injective (by simpa using he)

theorem symmetric (g : LinearMap.BilinForm ℝ V) (sig : Signature g) (x y : V) :
    g x y = g y x := by
  rw [sig.metric_eq, sig.metric_eq]
  exact eta_symmetric _ _

def Future (g : LinearMap.BilinForm ℝ V) (sig : Signature g) (x : V) : Prop :=
  g x x < 0 ∧ 0 < sig.frame x 0

theorem future_inner_negative (g : LinearMap.BilinForm ℝ V) (sig : Signature g)
    (u w : V) (hu : Future g sig u) (hw : Future g sig w) : g u w < 0 := by
  rw [sig.metric_eq]
  apply future_pairing_negative _ _ _ _ hu.2 hw.2
  · simpa only [sig.metric_eq] using hu.1
  · simpa only [sig.metric_eq] using hw.1

end FoundationsB.LorentzSignature
