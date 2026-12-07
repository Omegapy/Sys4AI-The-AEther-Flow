import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Analysis.Real.Sqrt
import Mathlib.LinearAlgebra.BilinearForm.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Trace
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace FoundationsB

section OrderedBilinear

variable {V : Type*} [AddCommGroup V] [Module ℝ V]

/-- Candidate local representation of the existing ordered projector formula.
The integrated definition remains in the protected projector home. -/
noncomputable def projection (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u : V) :
    V →ₗ[ℝ] V :=
  LinearMap.id + (c ^ 2)⁻¹ • (g u).smulRight u

theorem projection_apply (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u x : V) :
    projection g c u x = x + (g u x / c ^ 2) • u := by
  simp [projection, smul_smul, div_eq_mul_inv, mul_comm]

theorem projection_trace [FiniteDimensional ℝ V] (g : LinearMap.BilinForm ℝ V)
    (c : ℝ) (u : V) (hc : 0 < c) (hu : g u u = -(c ^ 2))
    (dimension : Module.finrank ℝ V = 4) :
    LinearMap.trace ℝ V (projection g c u) = 3 := by
  simp only [projection, map_add, map_smul, LinearMap.trace_id, LinearMap.trace_smulRight,
    dimension, smul_eq_mul, hu]
  field_simp [ne_of_gt hc] <;> ring

theorem projection_range (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u : V)
    (hc : 0 < c) (hu : g u u = -(c ^ 2)) :
    LinearMap.range (projection g c u) = LinearMap.ker (g u) := by
  ext x
  constructor
  · rintro ⟨y, rfl⟩
    change g u (projection g c u y) = 0
    simp only [projection_apply, map_add, map_smul, smul_eq_mul, hu]
    field_simp [ne_of_gt hc] <;> ring
  · intro hx
    change g u x = 0 at hx
    exact ⟨x, by simp [projection_apply, hx]⟩

theorem projection_rank [FiniteDimensional ℝ V] (g : LinearMap.BilinForm ℝ V)
    (c : ℝ) (u : V) (hc : 0 < c) (hu : g u u = -(c ^ 2))
    (dimension : Module.finrank ℝ V = 4) :
    Module.finrank ℝ (LinearMap.range (projection g c u)) = 3 := by
  have hgu : g u u ≠ 0 := by rw [hu]; exact neg_ne_zero.mpr (pow_ne_zero _ (ne_of_gt hc))
  have hs : Function.Surjective (g u) := by
    intro a
    refine ⟨(a / g u u) • u, ?_⟩
    simp only [map_smul, smul_eq_mul]
    exact div_mul_cancel₀ a hgu
  have hrank := (g u).finrank_range_add_finrank_ker
  rw [LinearMap.range_eq_top.mpr hs, finrank_top, CommSemiring.finrank_self, dimension]
    at hrank
  rw [projection_range g c u hc hu]
  omega

theorem projection_decomposition (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u x : V) :
    x = (-(g u x / c ^ 2)) • u + projection g c u x := by
  simp [projection_apply, neg_smul, add_comm, add_left_comm]

theorem projection_split_unique (g : LinearMap.BilinForm ℝ V)
    (c : ℝ) (u : V) (hc : 0 < c) (hu : g u u = -(c ^ 2))
    (a b : ℝ) (x y : V) (hx : g u x = 0) (hy : g u y = 0)
    (same : a • u + x = b • u + y) : a = b ∧ x = y := by
  have h := congrArg (g u) same
  simp only [map_add, map_smul, smul_eq_mul, hu, hx, hy, add_zero] at h
  have hab : a = b := mul_right_cancel₀ (neg_ne_zero.mpr (pow_ne_zero _ (ne_of_gt hc))) h
  exact ⟨hab, add_left_cancel (hab ▸ same)⟩

def timelike (g : LinearMap.BilinForm ℝ V) (x : V) : Prop := g x x < 0

def nullDirection (g : LinearMap.BilinForm ℝ V) (x : V) : Prop :=
  x ≠ 0 ∧ g x x = 0

def spacelike (g : LinearMap.BilinForm ℝ V) (x : V) : Prop := 0 < g x x

theorem causal_classification (g : LinearMap.BilinForm ℝ V) (x : V) (hx : x ≠ 0) :
    timelike g x ∨ nullDirection g x ∨ spacelike g x := by
  rcases lt_trichotomy (g x x) 0 with h | h | h
  · exact Or.inl h
  · exact Or.inr (Or.inl ⟨hx, h⟩)
  · exact Or.inr (Or.inr h)

theorem null_excludes_zero (g : LinearMap.BilinForm ℝ V) :
    ¬ nullDirection g (0 : V) := by
  intro h
  exact h.1 rfl

end OrderedBilinear

section LorentzFrame

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- A form in one compatible Lorentz frame. It makes no choice of global frame. -/
noncomputable def lorentz (x y : ℝ × E) : ℝ :=
  -(x.1 * y.1) + inner ℝ x.2 y.2

theorem frame_future_pairing_negative (u w : ℝ × E)
    (hu : lorentz u u < 0) (hw : lorentz w w < 0)
    (huTime : 0 < u.1) (hwTime : 0 < w.1) : lorentz u w < 0 := by
  have husq : ‖u.2‖ ^ 2 < u.1 ^ 2 := by
    rw [lorentz, real_inner_self_eq_norm_sq] at hu
    nlinarith
  have hwsq : ‖w.2‖ ^ 2 < w.1 ^ 2 := by
    rw [lorentz, real_inner_self_eq_norm_sq] at hw
    nlinarith
  have hunorm : ‖u.2‖ < u.1 := (sq_lt_sq₀ (norm_nonneg _) huTime.le).mp husq
  have hwnorm : ‖w.2‖ < w.1 := (sq_lt_sq₀ (norm_nonneg _) hwTime.le).mp hwsq
  have hinner := real_inner_le_norm u.2 w.2
  have hprod : ‖u.2‖ * ‖w.2‖ < u.1 * w.1 := calc
    _ ≤ ‖u.2‖ * w.1 := mul_le_mul_of_nonneg_left hwnorm.le (norm_nonneg _)
    _ < _ := mul_lt_mul_of_pos_right hunorm hwTime
  unfold lorentz
  linarith

/-- In the timelike domain, a frame aligned with the orientation vector
has the same future cone as the negative-pairing definition. -/
theorem frame_future_pairing_iff (u w : ℝ × E)
    (hu : lorentz u u < 0) (hw : lorentz w w < 0)
    (huTime : 0 < u.1) : lorentz u w < 0 ↔ 0 < w.1 := by
  constructor
  · intro hpair
    have hw0 : w.1 ≠ 0 := by
      intro hz
      rw [lorentz, hz, real_inner_self_eq_norm_sq] at hw
      nlinarith [sq_nonneg ‖w.2‖]
    by_contra! hwTime
    have hwNeg : w.1 < 0 := lt_of_le_of_ne hwTime hw0
    have hw' : lorentz (-w) (-w) < 0 := by simpa [lorentz] using hw
    have hnegPair := frame_future_pairing_negative u (-w) hu hw' huTime
      (by simpa using neg_pos.mpr hwNeg)
    have hflip : lorentz u (-w) = -lorentz u w := by simp [lorentz]; ring
    rw [hflip] at hnegPair
    linarith
  · exact frame_future_pairing_negative u w hu hw huTime

theorem frame_rest_positive (u x : ℝ × E) (hu : lorentz u u < 0)
    (ho : lorentz u x = 0) (hx : x ≠ 0) : 0 < lorentz x x := by
  have husq : ‖u.2‖ ^ 2 < u.1 ^ 2 := by
    rw [lorentz, real_inner_self_eq_norm_sq] at hu
    nlinarith
  have hut : u.1 ≠ 0 := by
    intro h
    rw [h] at husq
    nlinarith [sq_nonneg ‖u.2‖]
  have hux : inner ℝ u.2 x.2 = u.1 * x.1 := by
    unfold lorentz at ho
    linarith
  have hxn : x.2 ≠ 0 := by
    intro h
    rw [h, inner_zero_right] at hux
    have hxt : x.1 = 0 := (mul_eq_zero.mp hux.symm).resolve_left hut
    exact hx (Prod.ext hxt h)
  have hbound : |u.1 * x.1| ≤ ‖u.2‖ * ‖x.2‖ := by
    rw [← hux]
    exact abs_real_inner_le_norm _ _
  have hsq : u.1 ^ 2 * x.1 ^ 2 ≤ ‖u.2‖ ^ 2 * ‖x.2‖ ^ 2 := by
    have hmul := mul_le_mul hbound hbound (abs_nonneg _) (mul_nonneg (norm_nonneg _) (norm_nonneg _))
    calc
      _ = |u.1 * x.1| * |u.1 * x.1| := by rw [← sq, sq_abs]; ring
      _ ≤ (‖u.2‖ * ‖x.2‖) * (‖u.2‖ * ‖x.2‖) := hmul
      _ = _ := by ring
  have hn : 0 < ‖x.2‖ ^ 2 := pow_pos (norm_pos_iff.mpr hxn) _
  have hlt := hsq.trans_lt (mul_lt_mul_of_pos_right husq hn)
  have hcoord : x.1 ^ 2 < ‖x.2‖ ^ 2 := by
    by_contra! h
    exact (not_le_of_gt hlt) (mul_le_mul_of_nonneg_left h (sq_nonneg _))
  rw [lorentz, real_inner_self_eq_norm_sq]
  nlinarith

end LorentzFrame

section RelativeVelocity

variable {V : Type*} [AddCommGroup V] [Module ℝ V]

noncomputable def lorentzFactor (g : LinearMap.BilinForm ℝ V) (c : ℝ)
    (u w : V) : ℝ := -g u w / c ^ 2

noncomputable def velocityInFrame (u w : V) (γ : ℝ) : V :=
  γ⁻¹ • w - u

theorem factor_positive (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u w : V)
    (hc : 0 < c) (hf : g u w < 0) :
    0 < lorentzFactor g c u w := by
  exact div_pos (neg_pos.mpr hf) (pow_pos hc _)

theorem factor_pairing (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u w : V)
    (hc : 0 < c) : g u w = -(lorentzFactor g c u w * c ^ 2) := by
  unfold lorentzFactor
  rw [div_mul_cancel₀ _ (pow_ne_zero _ (ne_of_gt hc)), neg_neg]

theorem relative_split (u w : V) (γ : ℝ) (hγ : γ ≠ 0) :
    w = γ • (u + velocityInFrame u w γ) := by
  rw [velocityInFrame, add_comm u, sub_add_cancel, smul_smul, mul_inv_cancel₀ hγ, one_smul]

theorem relative_orthogonal (g : LinearMap.BilinForm ℝ V) (c γ : ℝ) (u w : V)
    (hγ : γ ≠ 0) (hu : g u u = -(c ^ 2)) (huw : g u w = -(γ * c ^ 2)) :
    g u (velocityInFrame u w γ) = 0 := by
  simp only [velocityInFrame, map_sub, map_smul, smul_eq_mul, hu, huw]
  field_simp [hγ] <;> ring

theorem relative_norm_square (g : LinearMap.BilinForm ℝ V) (c γ : ℝ) (u w : V)
    (hγ : γ ≠ 0) (hu : g u u = -(c ^ 2)) (hw : g w w = -(c ^ 2))
    (huw : g u w = -(γ * c ^ 2)) (hwu : g w u = g u w) :
    g (velocityInFrame u w γ) (velocityInFrame u w γ) =
      c ^ 2 * (1 - (γ⁻¹) ^ 2) := by
  simp only [velocityInFrame, map_sub, map_smul, LinearMap.sub_apply, LinearMap.smul_apply,
    smul_eq_mul, hwu, huw, hu, hw]
  field_simp [hγ] <;> ring

theorem positive_gamma_branch (c γ s : ℝ) (hc : 0 < c) (hγ : 0 < γ)
    (hs : s = c ^ 2 * (1 - (γ⁻¹) ^ 2)) :
    s < c ^ 2 ∧ γ = (Real.sqrt (1 - s / c ^ 2))⁻¹ := by
  have hq : 1 - s / c ^ 2 = (γ⁻¹) ^ 2 := by
    rw [hs]
    field_simp [ne_of_gt hc] <;> ring
  constructor
  · rw [hs]
    calc
      c ^ 2 * (1 - (γ⁻¹) ^ 2) < c ^ 2 * 1 := by
        apply mul_lt_mul_of_pos_left _ (pow_pos hc _)
        linarith [pow_pos (inv_pos.mpr hγ) 2]
      _ = c ^ 2 := mul_one _
  · rw [hq, Real.sqrt_sq_eq_abs, abs_of_pos (inv_pos.mpr hγ), inv_inv]

end RelativeVelocity

end FoundationsB
