import AEtherFlow.GRBenchmark.RestSpace
import Mathlib.LinearAlgebra.Trace
import Mathlib.LinearAlgebra.Dual.Lemmas

/-! Candidate G08/G09. Finite-dimensional ordered bilinear algebra only.
The protected projector is unchanged. The Lorentzian tensor/index bridge and
positive rest metric are separate statements; no global slicing is inferred.
-/
namespace FoundationsA.RestDimension
open AEtherFlow.GRBenchmark
universe v
variable {V : Type v} [AddCommGroup V] [Module ℝ V]

noncomputable def asLinearMap (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u : V) : V →ₗ[ℝ] V :=
  LinearMap.id + (c ^ 2)⁻¹ • (g u).smulRight u

theorem asLinearMap_apply (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u x : V) :
    asLinearMap g c u x = restProjector g c u x := by
  simp [asLinearMap, restProjector, div_eq_mul_inv, smul_smul, mul_comm]

theorem range_eq_kernel (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u : V)
    (hc : 0 < c) (hu : g u u = -(c ^ 2)) :
    LinearMap.range (asLinearMap g c u) = LinearMap.ker (g u) := by
  ext x
  change (∃ y, asLinearMap g c u y = x) ↔ g u x = 0
  constructor
  · rintro ⟨y, rfl⟩
    rw [asLinearMap_apply]
    exact restProjector_orthogonal g c u y hc hu
  · intro hx
    exact ⟨x, by simp [asLinearMap_apply, restProjector, hx]⟩

theorem normalized_covector_ne_zero (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u : V)
    (hc : 0 < c) (hu : g u u = -(c ^ 2)) : g u ≠ 0 := by
  intro h
  have hz : g u u = 0 := by rw [h]; rfl
  exact (pow_ne_zero 2 (ne_of_gt hc)) (neg_eq_zero.mp (hu.symm.trans hz))

variable [FiniteDimensional ℝ V]

theorem trace_three (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u : V)
    (hc : 0 < c) (hu : g u u = -(c ^ 2)) (hd : Module.finrank ℝ V = 4) :
    LinearMap.trace ℝ V (asLinearMap g c u) = 3 := by
  simp only [asLinearMap, map_add, map_smul, LinearMap.trace_id,
    LinearMap.trace_smulRight, smul_eq_mul, hu, hd]
  field_simp [ne_of_gt hc]
  <;> ring

theorem range_dimension_three (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u : V)
    (hc : 0 < c) (hu : g u u = -(c ^ 2)) (hd : Module.finrank ℝ V = 4) :
    Module.finrank ℝ (LinearMap.range (asLinearMap g c u)) = 3 := by
  rw [range_eq_kernel g c u hc hu]
  have h := Module.Dual.finrank_ker_add_one_of_ne_zero
    (normalized_covector_ne_zero g c u hc hu)
  rw [hd] at h
  omega
end FoundationsA.RestDimension
