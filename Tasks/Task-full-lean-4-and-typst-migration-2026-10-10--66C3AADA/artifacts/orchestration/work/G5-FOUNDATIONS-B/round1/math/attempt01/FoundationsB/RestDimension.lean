import AEtherFlow.GRBenchmark.RestSpace
import Mathlib.LinearAlgebra.Trace
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

/-! Candidate general finite-dimensional extension. This source is presently
uncompiled because the selected prepared runtime lacks the Trace and
FiniteDimensional.Lemmas module objects. No theorem acceptance is claimed. -/
namespace FoundationsB.RestDimension
open AEtherFlow.GRBenchmark
universe v
variable {V : Type v} [AddCommGroup V] [Module ℝ V]

noncomputable def projectorLinear (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u : V) : V →ₗ[ℝ] V :=
  LinearMap.id + (c ^ 2)⁻¹ • (g u).smulRight u

theorem projectorLinear_apply (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u x : V) :
    projectorLinear g c u x = restProjector g c u x := by
  simp [projectorLinear, restProjector, div_eq_mul, mul_smul, mul_comm]

theorem range_eq_kernel (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u : V)
    (hc : 0 < c) (hu : g u u = -(c ^ 2)) :
    LinearMap.range (projectorLinear g c u) = LinearMap.ker (g u) := by
  ext x
  constructor
  · rintro ⟨y, rfl⟩
    change g u (projectorLinear g c u y) = 0
    rw [projectorLinear_apply]
    exact restProjector_orthogonal g c u y hc hu
  · intro hx
    have hzero : g u x = 0 := hx
    refine ⟨x, ?_⟩
    simp [projectorLinear_apply, restProjector, hzero]

theorem observer_covector_surjective (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u : V)
    (hc : 0 < c) (hu : g u u = -(c ^ 2)) : Function.Surjective (g u) := by
  intro r
  refine ⟨(-r / c ^ 2) • u, ?_⟩
  simp only [map_smul, smul_eq_mul, hu]
  field_simp [ne_of_gt hc]
  <;> ring

theorem rest_dimension_three [FiniteDimensional ℝ V]
    (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u : V)
    (hc : 0 < c) (hu : g u u = -(c ^ 2)) (hdim : Module.finrank ℝ V = 4) :
    Module.finrank ℝ (LinearMap.range (projectorLinear g c u)) = 3 := by
  have hrange : LinearMap.range (g u) = ⊤ :=
    LinearMap.range_eq_top.mpr (observer_covector_surjective g c u hc hu)
  have h := LinearMap.finrank_range_add_finrank_ker (g u)
  rw [hrange] at h
  simp only [Submodule.finrank_top, Module.finrank_self, hdim] at h
  rw [range_eq_kernel g c u hc hu]
  omega

theorem rest_trace_three [FiniteDimensional ℝ V]
    (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u : V)
    (hc : 0 < c) (hu : g u u = -(c ^ 2)) (hdim : Module.finrank ℝ V = 4) :
    LinearMap.trace ℝ V (projectorLinear g c u) = 3 := by
  simp only [projectorLinear, map_add, map_smul, LinearMap.trace_id,
    LinearMap.trace_smulRight, hdim, hu, smul_eq_mul]
  field_simp [ne_of_gt hc]
  <;> ring

end FoundationsB.RestDimension
