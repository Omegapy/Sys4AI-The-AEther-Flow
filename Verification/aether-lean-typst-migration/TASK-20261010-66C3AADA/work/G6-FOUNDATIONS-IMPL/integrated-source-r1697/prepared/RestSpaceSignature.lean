import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.LinearAlgebra.BilinearMap
import Mathlib.LinearAlgebra.BilinearForm.Basic
import Mathlib.LinearAlgebra.Pi
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Pointwise Lorentzian frames for the adopted benchmark. -/

namespace AEtherFlow.GRBenchmark.LorentzSignature

noncomputable section

abbrev Space := EuclideanSpace ℝ (Fin 3)
abbrev Frame := ℝ × Space

private def coordinate (i : Fin 3) : Space →ₗ[ℝ] ℝ where
  toFun x := x i
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

private def spatialProjection (i : Fin 3) : Frame →ₗ[ℝ] ℝ :=
  (coordinate i).comp (LinearMap.snd ℝ ℝ Space)

private def squarePair (f : Frame →ₗ[ℝ] ℝ) : LinearMap.BilinForm ℝ Frame :=
  (LinearMap.lsmul ℝ ℝ).compl₁₂ f f

def spatialPair (x y : Space) : ℝ := x 0 * y 0 + x 1 * y 1 + x 2 * y 2

/-- The ordered pointwise pairing with signature `(-+++)`. -/
def eta : LinearMap.BilinForm ℝ Frame :=
  squarePair (spatialProjection 0) + squarePair (spatialProjection 1) +
    squarePair (spatialProjection 2) - squarePair (LinearMap.fst ℝ ℝ Space)

theorem eta_apply (x y : Frame) : eta x y = spatialPair x.2 y.2 - x.1 * y.1 := rfl

theorem eta_symmetric (x y : Frame) : eta x y = eta y x := by
  simp only [eta_apply, spatialPair]
  ring

theorem spatial_nonnegative (x : Space) : 0 ≤ spatialPair x x := by
  unfold spatialPair
  nlinarith only [sq_nonneg (x 0), sq_nonneg (x 1), sq_nonneg (x 2)]

theorem spatial_zero (x : Space) (hx : spatialPair x x = 0) : x = 0 := by
  unfold spatialPair at hx
  have h1 : (x 0) ^ 2 = 0 := by
    nlinarith only [hx, sq_nonneg (x 0), sq_nonneg (x 1), sq_nonneg (x 2)]
  have h2 : (x 1) ^ 2 = 0 := by
    nlinarith only [hx, sq_nonneg (x 0), sq_nonneg (x 1), sq_nonneg (x 2)]
  have h3 : (x 2) ^ 2 = 0 := by
    nlinarith only [hx, sq_nonneg (x 0), sq_nonneg (x 1), sq_nonneg (x 2)]
  ext i
  fin_cases i
  · simpa using sq_eq_zero_iff.mp h1
  · simpa using sq_eq_zero_iff.mp h2
  · simpa using sq_eq_zero_iff.mp h3

theorem spatial_cauchy (x y : Space) :
    spatialPair x y ^ 2 ≤ spatialPair x x * spatialPair y y := by
  have lagrange :
      spatialPair x x * spatialPair y y - spatialPair x y ^ 2 =
        ((x 0) * (y 1) - (x 1) * (y 0)) ^ 2 +
        ((x 0) * (y 2) - (x 2) * (y 0)) ^ 2 +
        ((x 1) * (y 2) - (x 2) * (y 1)) ^ 2 := by
    unfold spatialPair
    ring
  nlinarith only [lagrange,
    sq_nonneg ((x 0) * (y 1) - (x 1) * (y 0)),
    sq_nonneg ((x 0) * (y 2) - (x 2) * (y 0)),
    sq_nonneg ((x 1) * (y 2) - (x 2) * (y 1))]

theorem rest_positive (u x : Frame) (ht : eta u u < 0)
    (horth : eta u x = 0) (hx : x ≠ 0) : 0 < eta x x := by
  have hu : spatialPair u.2 u.2 < u.1 ^ 2 := by
    rw [eta_apply] at ht
    nlinarith only [ht]
  have hu2 : 0 < u.1 ^ 2 := lt_of_le_of_lt (spatial_nonnegative u.2) hu
  have hu0 : u.1 ≠ 0 := by
    intro he
    simp [he] at hu2
  have hd : spatialPair u.2 x.2 = u.1 * x.1 := by
    rw [eta_apply] at horth
    linarith only [horth]
  have hx2 : 0 < spatialPair x.2 x.2 := by
    by_contra hn
    have hz := le_antisymm (le_of_not_gt hn) (spatial_nonnegative x.2)
    have he := spatial_zero x.2 hz
    have hh : u.1 * x.1 = 0 := by
      simpa [he, spatialPair] using hd.symm
    exact hx (Prod.ext ((mul_eq_zero.mp hh).resolve_left hu0) he)
  have hc := spatial_cauchy u.2 x.2
  rw [hd] at hc
  have hcx : u.1 ^ 2 * x.1 ^ 2 ≤ spatialPair u.2 u.2 * spatialPair x.2 x.2 := by
    nlinarith only [hc]
  have hs := mul_lt_mul_of_pos_right hu hx2
  have hsp : x.1 ^ 2 < spatialPair x.2 x.2 := by
    by_contra hn
    have hn' := mul_le_mul_of_nonneg_left (le_of_not_gt hn) hu2.le
    linarith only [hn', hs, hcx]
  rw [eta_apply]
  nlinarith only [hsp]

theorem future_pair_negative (u w : Frame) (hu : eta u u < 0) (hw : eta w w < 0)
    (hu0 : 0 < u.1) (hw0 : 0 < w.1) : eta u w < 0 := by
  have hu' : spatialPair u.2 u.2 < u.1 ^ 2 := by
    rw [eta_apply] at hu
    nlinarith only [hu]
  have hw' : spatialPair w.2 w.2 < w.1 ^ 2 := by
    rw [eta_apply] at hw
    nlinarith only [hw]
  have hprod : spatialPair u.2 u.2 * spatialPair w.2 w.2 < u.1 ^ 2 * w.1 ^ 2 :=
    lt_of_le_of_lt (mul_le_mul_of_nonneg_right hu'.le (spatial_nonnegative w.2))
      (mul_lt_mul_of_pos_left hw' (pow_pos hu0 2))
  have hCauchy := spatial_cauchy u.2 w.2
  have hdot : spatialPair u.2 w.2 < u.1 * w.1 := by
    by_contra hn
    have hl := le_of_not_gt hn
    have hp := (mul_pos hu0 hw0).le
    have hs := mul_le_mul hl hl hp (le_trans hp hl)
    nlinarith only [hprod, hCauchy, hs]
  exact sub_neg.mpr hdot

variable {V : Type*} [AddCommGroup V] [Module ℝ V]

structure Signature (g : LinearMap.BilinForm ℝ V) where
  frame : V ≃ₗ[ℝ] Frame
  metric_eq : ∀ x y, g x y = eta (frame x) (frame y)

def Future (g : LinearMap.BilinForm ℝ V) (sig : Signature g) (x : V) : Prop :=
  g x x < 0 ∧ 0 < (sig.frame x).1

theorem signature_rest_positive (g : LinearMap.BilinForm ℝ V) (sig : Signature g)
    (u x : V) (hu : g u u < 0) (horth : g u x = 0) (hx : x ≠ 0) : 0 < g x x := by
  rw [sig.metric_eq] at hu horth ⊢
  apply rest_positive (sig.frame u) (sig.frame x) hu horth
  intro he
  exact hx (sig.frame.injective (by simpa using he))

theorem signature_symmetric (g : LinearMap.BilinForm ℝ V) (sig : Signature g) (x y : V) :
    g x y = g y x := by
  rw [sig.metric_eq x y, sig.metric_eq y x, eta_symmetric]

theorem signature_future_pair (g : LinearMap.BilinForm ℝ V) (sig : Signature g)
    (u w : V) (hu : Future g sig u) (hw : Future g sig w) : g u w < 0 := by
  rw [sig.metric_eq]
  exact future_pair_negative (sig.frame u) (sig.frame w)
    (by simpa only [sig.metric_eq] using hu.1)
    (by simpa only [sig.metric_eq] using hw.1) hu.2 hw.2

def standardSignature : Signature eta where
  frame := LinearEquiv.refl ℝ Frame
  metric_eq _ _ := rfl

def resting (c : ℝ) : Frame := (c, 0)

def moving (c : ℝ) : Frame :=
  (5 * c / 4, WithLp.toLp 2 (fun i : Fin 3 => if i = 0 then 3 * c / 4 else 0))

theorem resting_normalized (c : ℝ) : eta (resting c) (resting c) = -(c ^ 2) := by
  simp [eta_apply, spatialPair, resting, pow_two]

theorem moving_normalized (c : ℝ) : eta (moving c) (moving c) = -(c ^ 2) := by
  norm_num [eta_apply, spatialPair, moving]
  <;> ring

theorem resting_future (c : ℝ) (hc : 0 < c) : Future eta standardSignature (resting c) := by
  exact ⟨by rw [resting_normalized]; exact neg_lt_zero.mpr (pow_pos hc 2), hc⟩

theorem moving_future (c : ℝ) (hc : 0 < c) : Future eta standardSignature (moving c) := by
  exact ⟨by rw [moving_normalized]; exact neg_lt_zero.mpr (pow_pos hc 2),
    by change 0 < 5 * c / 4; positivity⟩

end

end AEtherFlow.GRBenchmark.LorentzSignature
