import Mathlib.Algebra.Module.LinearMap.Basic
import Mathlib.Data.Real.Basic

namespace AEtherFlow.GRBenchmark.Geodesics

variable {V : Type*} [AddCommGroup V] [Module ℝ V]

/-- The local connection term is bilinear in the coordinate velocities. -/
def covariantAcceleration (connection : V →ₗ[ℝ] V →ₗ[ℝ] V)
    (velocity acceleration : V) : V :=
  acceleration + connection velocity velocity

/-- For a parameter change τ(t), the ordinary second derivative has the
term β v with β = d²τ/dt². This is the local transformation after the
curve chain rules, which are separate from the variational derivation. -/
theorem acceleration_reparametrization (connection : V →ₗ[ℝ] V →ₗ[ℝ] V)
    (v a : V) (α β : ℝ) :
    covariantAcceleration connection (α • v) (α ^ 2 • a + β • v) =
      α ^ 2 • covariantAcceleration connection v a + β • v := by
  simp only [covariantAcceleration, map_smul, LinearMap.smul_apply, smul_smul, pow_two,
    smul_add]
  ac_rfl

/-- Once the independent Euler–Lagrange residual is identified with the
metric pairing of covariant acceleration, the metric's nondegeneracy
turns its vanishing in all directions into the geodesic equation. -/
theorem geodesic_from_residual (metric : V → V → ℝ)
    (connection : V →ₗ[ℝ] V →ₗ[ℝ] V) (v a : V) (residual : V → ℝ)
    (nondegenerate : ∀ z, (∀ w, metric z w = 0) → z = 0)
    (pairing : ∀ w, metric (covariantAcceleration connection v a) w = residual w)
    (stationary : ∀ w, residual w = 0) :
    covariantAcceleration connection v a = 0 :=
  nondegenerate _ (fun w => (pairing w).trans (stationary w))

end AEtherFlow.GRBenchmark.Geodesics
