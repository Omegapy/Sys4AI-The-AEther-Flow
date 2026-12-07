import Mathlib.Data.Real.Basic
import Mathlib.Tactic.NormNum

namespace AEtherFlow.GRBenchmark.GeometricOptics

/-- The leading vacuum Maxwell symbol reduces to this principal equation
in Lorenz gauge. A nonzero polarization component forces the null symbol. -/
theorem null_symbol {Index : Type*} (kSquared kDotAmplitude : ℝ)
    (phase amplitude : Index → ℝ) (transverse : kDotAmplitude = 0)
    (nontrivial : ∃ j, amplitude j ≠ 0)
    (principal : ∀ j, kSquared * amplitude j - phase j * kDotAmplitude = 0) :
    kSquared = 0 := by
  obtain ⟨j, nonzero⟩ := nontrivial
  have h := principal j
  rw [transverse, mul_zero, sub_zero] at h
  exact (mul_eq_zero.mp h).resolve_right nonzero

/-- The gradient of the null eikonal norm gives twice the phase Hessian
paired with k. Hessian symmetry transfers that identity to the derivative
along k, with the metric pairing justified by compatibility. -/
theorem affine_transport_of_null_phase {V : Type*} [Zero V]
    (g hessian : V → V → ℝ) (k derivativeAlongRay : V)
    (nondegenerate : ∀ z, (∀ w, g z w = 0) → z = 0)
    (symmetric : ∀ v w, hessian v w = hessian w v)
    (differentiateNorm : ∀ w, (2 : ℝ) * hessian w k = 0)
    (raiseWithMetric : ∀ w, g derivativeAlongRay w = hessian k w) :
    derivativeAlongRay = 0 := by
  apply nondegenerate
  intro w
  rw [raiseWithMetric w, symmetric k w]
  exact (mul_eq_zero.mp (differentiateNorm w)).resolve_left (by norm_num)

end AEtherFlow.GRBenchmark.GeometricOptics
