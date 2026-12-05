import AEtherFlow.GRBenchmark.RestSpaceDimension
import Mathlib.LinearAlgebra.Multilinear.Basic

/-! Local tensor-index projection of a supplied covariant derivative. -/

namespace AEtherFlow.GRBenchmark.GeometryProjectedDerivative

open RestSpaceDimension

variable {V : Type*} [AddCommGroup V] [Module ℝ V]

theorem projection_observer (g : LinearMap.BilinForm ℝ V)
    (c : ℝ) (u : V) (hc : 0 < c) (hu : g u u = -(c ^ 2)) :
    projection g c u u = 0 := by
  have hc2 : c ^ 2 ≠ 0 := pow_ne_zero 2 (ne_of_gt hc)
  simp [projection_apply, restProjector, hu, hc2]

/-- A scalar's derivative is a covector, so there is one slot to project. -/
noncomputable def projectCovector (g : LinearMap.BilinForm ℝ V) (c : ℝ)
    (u : V) (x : V →ₗ[ℝ] ℝ) : V →ₗ[ℝ] ℝ := x.comp (projection g c u)

theorem project_covector_spatial (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u : V)
    (hc : 0 < c) (hu : g u u = -(c ^ 2)) (x : V →ₗ[ℝ] ℝ) :
    projectCovector g c u x u = 0 := by
  simp [projectCovector, projection_observer g c u hc hu]

/-- Project each free covariant index, including the derivative index. -/
noncomputable def projectCovariant {ι : Type*} (g : LinearMap.BilinForm ℝ V)
    (c : ℝ) (u : V) (T : MultilinearMap ℝ (fun _ : ι => V) ℝ) :
    MultilinearMap ℝ (fun _ : ι => V) ℝ :=
  T.compLinearMap (fun _ => projection g c u)

theorem projected_slot_spatial {ι : Type*} (g : LinearMap.BilinForm ℝ V)
    (c : ℝ) (u : V) (hc : 0 < c) (hu : g u u = -(c ^ 2))
    (T : MultilinearMap ℝ (fun _ : ι => V) ℝ) (v : ι → V) (i : ι) (hi : v i = u) :
    projectCovariant g c u T v = 0 := by
  change T (fun k => projection g c u (v k)) = 0
  apply T.map_coord_zero i
  simp only [hi, projection_observer g c u hc hu]

end AEtherFlow.GRBenchmark.GeometryProjectedDerivative
