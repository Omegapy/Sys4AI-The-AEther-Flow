import Mathlib.Analysis.Real.Sqrt
import Mathlib.LinearAlgebra.BilinearForm.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Trace
import Mathlib.Tactic.Abel
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! Ordered projector algebra and conditional relative-velocity formulas.
This is a separate candidate namespace. The ordered map is compared to the
protected pilot definition at the formula level. Positivity and time
orientation enter separately in LorentzFrame.lean.
-/

namespace FoundationsA.Pointwise

universe u
variable {V : Type u} [AddCommGroup V] [Module ℝ V]

def NullDirection (g : LinearMap.BilinForm ℝ V) (x : V) : Prop :=
  x ≠ 0 ∧ g x x = 0

theorem null_direction_nonzero (g : LinearMap.BilinForm ℝ V) :
    ¬ NullDirection g 0 := by
  intro h
  exact h.1 rfl

theorem causal_classification (g : LinearMap.BilinForm ℝ V) (x : V)
    (hx : x ≠ 0) : g x x < 0 ∨ NullDirection g x ∨ 0 < g x x := by
  rcases lt_trichotomy (g x x) 0 with h | h | h
  · exact Or.inl h
  · exact Or.inr (Or.inl ⟨hx, h⟩)
  · exact Or.inr (Or.inr h)

noncomputable def projector (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u : V) :
    V →ₗ[ℝ] V :=
  LinearMap.id + (c ^ 2)⁻¹ • (g u).smulRight u

theorem projector_apply (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u x : V) :
    projector g c u x = x + (g u x / c ^ 2) • u := by
  simp [projector, smul_smul, div_eq_mul_inv, mul_comm]

theorem projector_paired (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u x y : V) :
    g y (projector g c u x) = g y x + (g u x / c ^ 2) * g y u := by
  simp only [projector_apply, map_add, map_smul, smul_eq_mul]

theorem projector_orthogonal (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u x : V)
    (hc : 0 < c) (hu : g u u = -(c ^ 2)) : g u (projector g c u x) = 0 := by
  rw [projector_apply]
  simp only [map_add, map_smul, smul_eq_mul, hu]
  field_simp [ne_of_gt hc]
  ring

theorem projector_range (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u : V)
    (hc : 0 < c) (hu : g u u = -(c ^ 2)) :
    LinearMap.range (projector g c u) = LinearMap.ker (g u) := by
  apply le_antisymm
  · rintro _ ⟨x, rfl⟩
    exact projector_orthogonal g c u x hc hu
  · intro x hx
    change g u x = 0 at hx
    refine ⟨x, ?_⟩
    simp [projector_apply, hx]

theorem projector_trace_three [FiniteDimensional ℝ V]
    (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u : V)
    (hc : 0 < c) (hu : g u u = -(c ^ 2)) (hdim : Module.finrank ℝ V = 4) :
    LinearMap.trace ℝ V (projector g c u) = 3 := by
  rw [projector, map_add, map_smul, LinearMap.trace_id, LinearMap.trace_smulRight, hdim, hu]
  rw [smul_eq_mul, mul_neg, inv_mul_cancel₀ (pow_ne_zero 2 (ne_of_gt hc))]
  norm_num

theorem projector_rank_three [FiniteDimensional ℝ V]
    (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u : V)
    (hc : 0 < c) (hu : g u u = -(c ^ 2)) (hdim : Module.finrank ℝ V = 4) :
    Module.finrank ℝ (LinearMap.range (projector g c u)) = 3 := by
  have hnorm : g u u ≠ 0 := by
    rw [hu]
    exact neg_ne_zero.mpr (pow_ne_zero 2 (ne_of_gt hc))
  have hsurj : Function.Surjective (g u) := by
    intro t
    refine ⟨(t / g u u) • u, ?_⟩
    rw [map_smul, smul_eq_mul, div_mul_cancel₀ _ hnorm]
  have hr := LinearMap.finrank_range_add_finrank_ker (g u)
  rw [LinearMap.range_eq_top.mpr hsurj, finrank_top, Module.finrank_self, hdim] at hr
  rw [projector_range g c u hc hu]
  omega

theorem rest_decomposition (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u x : V) :
    x = (-(g u x / c ^ 2)) • u + projector g c u x := by
  rw [projector_apply, neg_smul]
  abel

theorem rest_decomposition_unique (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u : V)
    (hc : 0 < c) (hu : g u u = -(c ^ 2)) (a b : ℝ) (x y : V)
    (hx : g u x = 0) (hy : g u y = 0) (h : a • u + x = b • u + y) :
    a = b ∧ x = y := by
  have hpair := congrArg (g u) h
  simp only [map_add, map_smul, smul_eq_mul, hu, hx, hy, add_zero] at hpair
  have hab := mul_right_cancel₀ (neg_ne_zero.mpr (pow_ne_zero 2 (ne_of_gt hc))) hpair
  subst b
  exact ⟨rfl, add_left_cancel h⟩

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

end FoundationsA.Pointwise
