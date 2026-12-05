import Mathlib.Basic.Real.Basic
import Mathlib.LinearAlgebra.BilinearForm.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Trace
import Mathlib.Tactic.Abel
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! Ordered projector core with no square-root or relative-velocity imports. -/

namespace FoundationsA.Projector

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

end FoundationsA.Projector
