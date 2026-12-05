import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring

namespace AEtherFlow.GRBenchmark.Geodesics

open scoped BigOperators

noncomputable section

/-- The quadratic term of the adopted coordinate geodesic equation. -/
def connectionAcceleration (Γ : Fin 4 → Fin 4 → Fin 4 → ℝ)
    (velocity : Fin 4 → ℝ) (μ : Fin 4) : ℝ :=
  ∑ α, ∑ β, Γ μ α β * velocity α * velocity β

theorem affine_velocity_scaling (Γ : Fin 4 → Fin 4 → Fin 4 → ℝ)
    (velocity : Fin 4 → ℝ) (μ : Fin 4) (scale : ℝ) :
    connectionAcceleration Γ (fun j => scale * velocity j) μ =
      scale ^ 2 * connectionAcceleration Γ velocity μ := by
  unfold connectionAcceleration
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro α _
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro β _
  ring

/-- An affine change scales both terms of the equation by the same
nonzero factor. The derivatives of a reparametrized curve and the
particle action variation are separate geometric inputs. -/
theorem affine_geodesic_residual (Γ : Fin 4 → Fin 4 → Fin 4 → ℝ)
    (velocity acceleration : Fin 4 → ℝ) (μ : Fin 4) (scale : ℝ) (h : scale ≠ 0) :
    scale ^ 2 * acceleration μ + connectionAcceleration Γ (fun j => scale * velocity j) μ = 0
      ↔ acceleration μ + connectionAcceleration Γ velocity μ = 0 := by
  rw [affine_velocity_scaling, ← mul_add]
  exact mul_eq_zero.trans (or_iff_right (pow_ne_zero _ h))

end

end AEtherFlow.GRBenchmark.Geodesics
