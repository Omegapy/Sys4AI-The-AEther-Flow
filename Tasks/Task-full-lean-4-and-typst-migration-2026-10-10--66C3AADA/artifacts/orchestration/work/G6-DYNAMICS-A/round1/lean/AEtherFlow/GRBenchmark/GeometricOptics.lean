import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.BilinearForm.Basic

namespace AEtherFlow.GRBenchmark.GeometricOptics

/-- At an event, the phase Hessian is symmetric. Metric compatibility and
the null field identity give zero contraction of its derivative with the
ray direction in every test direction. Nondegeneracy yields affine
transport. Maxwell's eikonal limit supplies the field identity separately. -/
theorem null_gradient_transport {V : Type*} [AddCommMonoid V] [Module ℝ V]
    (g : LinearMap.BilinForm ℝ V) (ray : V) (derivative : V → V)
    (nondegenerate : ∀ v : V, (∀ w, g v w = 0) → v = 0)
    (phaseHessian : ∀ v w, g (derivative v) w = g (derivative w) v)
    (differentiatedNull : ∀ v, g (derivative v) ray = 0) :
    derivative ray = 0 := by
  apply nondegenerate
  intro v
  exact (phaseHessian ray v).trans (differentiatedNull v)

end AEtherFlow.GRBenchmark.GeometricOptics
