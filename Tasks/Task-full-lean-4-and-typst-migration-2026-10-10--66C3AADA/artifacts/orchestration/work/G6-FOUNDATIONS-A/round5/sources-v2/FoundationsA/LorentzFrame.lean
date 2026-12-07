import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.BilinearForm.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! G10 and the sign premise in G12/G13 are genuinely Lorentzian.
The frame is pointwise, with one negative and three positive directions.
Its positive-time half agrees with the chosen future timelike cone where
that orientation is invoked. There is no global smooth frame premise.
-/

namespace FoundationsA.LorentzFrame

noncomputable section

abbrev Space := ℝ × ℝ × ℝ
abbrev Frame := ℝ × Space

def spatialPair (x y : Space) : ℝ :=
  x.1 * y.1 + x.2.1 * y.2.1 + x.2.2 * y.2.2

def pair (x y : Frame) : ℝ :=
  spatialPair x.2 y.2 - x.1 * y.1

theorem spatial_nonnegative (x : Space) : 0 ≤ spatialPair x x := by
  unfold spatialPair
  nlinarith only [sq_nonneg x.1, sq_nonneg x.2.1, sq_nonneg x.2.2]

theorem spatial_zero (x : Space) (hx : spatialPair x x = 0) : x = 0 := by
  unfold spatialPair at hx
  have h1 : x.1 ^ 2 = 0 := by
    nlinarith only [hx, sq_nonneg x.1, sq_nonneg x.2.1, sq_nonneg x.2.2]
  have h2 : x.2.1 ^ 2 = 0 := by
    nlinarith only [hx, sq_nonneg x.1, sq_nonneg x.2.1, sq_nonneg x.2.2]
  have h3 : x.2.2 ^ 2 = 0 := by
    nlinarith only [hx, sq_nonneg x.1, sq_nonneg x.2.1, sq_nonneg x.2.2]
  exact Prod.ext (sq_eq_zero_iff.mp h1)
    (Prod.ext (sq_eq_zero_iff.mp h2) (sq_eq_zero_iff.mp h3))

theorem spatial_cauchy (x y : Space) :
    spatialPair x y ^ 2 ≤ spatialPair x x * spatialPair y y := by
  have lagrange :
      spatialPair x x * spatialPair y y - spatialPair x y ^ 2 =
        (x.1 * y.2.1 - x.2.1 * y.1) ^ 2 +
        (x.1 * y.2.2 - x.2.2 * y.1) ^ 2 +
        (x.2.1 * y.2.2 - x.2.2 * y.2.1) ^ 2 := by
    unfold spatialPair
    ring
  nlinarith only [lagrange,
    sq_nonneg (x.1 * y.2.1 - x.2.1 * y.1),
    sq_nonneg (x.1 * y.2.2 - x.2.2 * y.1),
    sq_nonneg (x.2.1 * y.2.2 - x.2.2 * y.2.1)]

theorem rest_positive (u x : Frame) (ht : pair u u < 0)
    (horth : pair u x = 0) (hx : x ≠ 0) : 0 < pair x x := by
  have hu : spatialPair u.2 u.2 < u.1 ^ 2 := by
    unfold pair at ht
    nlinarith only [ht]
  have hu2 : 0 < u.1 ^ 2 := lt_of_le_of_lt (spatial_nonnegative u.2) hu
  have hu0 : u.1 ≠ 0 := by
    intro he
    simp [he] at hu2
  have hd : spatialPair u.2 x.2 = u.1 * x.1 := by
    unfold pair at horth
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
  unfold pair
  nlinarith only [hsp]

theorem future_pair_negative (u w : Frame) (hu : pair u u < 0) (hw : pair w w < 0)
    (hu0 : 0 < u.1) (hw0 : 0 < w.1) : pair u w < 0 := by
  have hu' : spatialPair u.2 u.2 < u.1 ^ 2 := by
    unfold pair at hu
    nlinarith only [hu]
  have hw' : spatialPair w.2 w.2 < w.1 ^ 2 := by
    unfold pair at hw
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

theorem signature_rest_positive {V : Type*} [AddCommGroup V] [Module ℝ V]
    (g : LinearMap.BilinForm ℝ V) (frame : V ≃ₗ[ℝ] Frame)
    (diag : ∀ x y, g x y = pair (frame x) (frame y)) (u x : V)
    (ht : g u u < 0) (horth : g u x = 0) (hx : x ≠ 0) : 0 < g x x := by
  rw [diag] at ht horth ⊢
  apply rest_positive (frame u) (frame x) ht horth
  intro he
  apply hx
  apply frame.injective
  simpa using he

theorem signature_future_pair {V : Type*} [AddCommGroup V] [Module ℝ V]
    (g : LinearMap.BilinForm ℝ V) (frame : V ≃ₗ[ℝ] Frame)
    (diag : ∀ x y, g x y = pair (frame x) (frame y)) (u w : V)
    (hu : g u u < 0) (hw : g w w < 0)
    (hu0 : 0 < (frame u).1) (hw0 : 0 < (frame w).1) : g u w < 0 := by
  rw [diag] at hu hw ⊢
  exact future_pair_negative (frame u) (frame w) hu hw hu0 hw0

theorem flat_frame_witness :
    pair (1, (0, 0, 0)) (1, (0, 0, 0)) = -1 ∧
    pair (1, (0, 0, 0)) (0, (1, 0, 0)) = 0 ∧
    pair (0, (1, 0, 0)) (0, (1, 0, 0)) = 1 := by
  norm_num [pair, spatialPair]

end

end FoundationsA.LorentzFrame
