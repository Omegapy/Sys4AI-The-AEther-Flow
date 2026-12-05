import Mathlib.Analysis.Real.Sqrt
import Mathlib.LinearAlgebra.BilinearForm.Basic
import Mathlib.Tactic.Abel
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Conditional normalized relative velocity without the finite-dimensional trace closure. -/

namespace FoundationsA.Relative

universe u
variable {V : Type u} [AddCommGroup V] [Module ℝ V]

noncomputable def gamma (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u w : V) : ℝ :=
  -(g u w) / c ^ 2

noncomputable def relative (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u w : V) : V :=
  (gamma g c u w)⁻¹ • w - u

theorem gamma_positive (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u w : V)
    (hc : 0 < c) (hpair : g u w < 0) : 0 < gamma g c u w :=
  div_pos (neg_pos.mpr hpair) (pow_pos hc 2)

theorem relative_decomposition (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u w : V)
    (hc : 0 < c) (hu : g u u = -(c ^ 2)) (hpair : g u w < 0) :
    w = (gamma g c u w) • (u + relative g c u w) ∧ g u (relative g c u w) = 0 := by
  have hg := gamma_positive g c u w hc hpair
  have hp : g u w = -(gamma g c u w * c ^ 2) := by
    unfold gamma
    field_simp [ne_of_gt hc]
  constructor
  · have hsum : u + relative g c u w = (gamma g c u w)⁻¹ • w := by
      unfold relative
      abel
    rw [hsum, smul_smul, mul_inv_cancel₀ (ne_of_gt hg), one_smul]
  · unfold relative
    simp only [map_sub, map_smul, smul_eq_mul, hp, hu]
    field_simp [ne_of_gt hg]
    ring

theorem relative_norm_branch (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u w : V)
    (hc : 0 < c) (hu : g u u = -(c ^ 2)) (hw : g w w = -(c ^ 2))
    (hpair : g u w < 0) (hsym : ∀ x y, g x y = g y x) :
    let v := relative g c u w
    g v v < c ^ 2 ∧ gamma g c u w = 1 / Real.sqrt (1 - g v v / c ^ 2) := by
  dsimp only
  let v := relative g c u w
  let G := gamma g c u w
  change g v v < c ^ 2 ∧ G = 1 / Real.sqrt (1 - g v v / c ^ 2)
  have hg : 0 < G := gamma_positive g c u w hc hpair
  have hdec : w = G • (u + v) ∧ g u v = 0 := relative_decomposition g c u w hc hu hpair
  have horth : g v u = 0 := (hsym v u).trans hdec.2
  have hsum : g (u + v) (u + v) = -(c ^ 2) + g v v := by
    simp only [map_add, LinearMap.add_apply, hu, hdec.2, horth, add_zero, zero_add]
  have hscale : g (G • (u + v)) (G • (u + v)) = G ^ 2 * g (u + v) (u + v) := by
    simp only [map_smul, LinearMap.smul_apply, smul_eq_mul]
    ring
  have hnorm := hw
  rw [hdec.1, hscale, hsum] at hnorm
  have hv : g v v < c ^ 2 := by
    by_contra h
    have hnonneg := mul_nonneg (sq_nonneg G) (sub_nonneg.mpr (le_of_not_gt h))
    have hc2 := pow_pos hc 2
    linarith
  have hratio : 0 < 1 - g v v / c ^ 2 := by
    exact sub_pos.mpr ((div_lt_one (pow_pos hc 2)).2 hv)
  have hprod : G ^ 2 * (1 - g v v / c ^ 2) = 1 := by
    field_simp [ne_of_gt hc]
    nlinarith only [hnorm]
  have hs := congrArg Real.sqrt hprod
  rw [Real.sqrt_mul (sq_nonneg G), Real.sqrt_sq hg.le, Real.sqrt_one] at hs
  exact ⟨hv, (eq_div_iff (ne_of_gt (Real.sqrt_pos.2 hratio))).2 hs⟩

end FoundationsA.Relative
