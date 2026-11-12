import AEtherFlow.GRBenchmark.RestProjectorModel
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Trace
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! Rank and trace of the ordered projector in dimension four. -/

namespace AEtherFlow.GRBenchmark.RestSpaceDimension

variable {V : Type*} [AddCommGroup V] [Module ℝ V]

/-- The linear presentation of the ordered projector. -/
noncomputable def projection (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u : V) :
    V →ₗ[ℝ] V :=
  LinearMap.id + (c ^ 2)⁻¹ • (g u).smulRight u

private theorem projection_formula (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u x : V) :
    projection g c u x = x + (g u x / c ^ 2) • u := by
  simp [projection, smul_smul, div_eq_mul_inv, mul_comm]

theorem projection_apply (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u x : V) :
    projection g c u x = restProjector g c u x :=
  projection_formula g c u x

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
    simp only [projection_formula, map_add, map_smul, smul_eq_mul, hu]
    field_simp [ne_of_gt hc] <;> ring
  · intro hx
    change g u x = 0 at hx
    exact ⟨x, by simp [projection_formula, hx]⟩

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

end AEtherFlow.GRBenchmark.RestSpaceDimension
