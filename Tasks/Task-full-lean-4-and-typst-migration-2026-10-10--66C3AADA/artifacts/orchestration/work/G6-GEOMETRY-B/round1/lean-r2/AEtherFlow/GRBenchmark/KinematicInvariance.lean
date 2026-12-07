import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Data.Real.Basic

namespace AEtherFlow.GRBenchmark.KinematicInvariance

variable {I : Type*} [Fintype I] [DecidableEq I]

/-- Expansion is invariant when its endomorphism components transform by an
actual inverse frame change. -/
theorem expansion_trace (S T K : Matrix I I ℝ) (inverse : T * S = 1) :
    Matrix.trace (S * K * T) = Matrix.trace K := by
  rw [Matrix.trace_mul_cycle, inverse, one_mul]

/-- An ordered scalar contraction of two endomorphisms is frame independent. -/
theorem ordered_contraction (S T K L : Matrix I I ℝ) (inverse : T * S = 1) :
    Matrix.trace ((S * K * T) * (S * L * T)) = Matrix.trace (K * L) := by
  have matrix_eq : (S * K * T) * (S * L * T) = S * (K * L) * T := by
    calc
      (S * K * T) * (S * L * T) = (S * K) * (T * S) * L * T := by
        simp only [Matrix.mul_assoc]
      _ = S * (K * L) * T := by rw [inverse, mul_one, Matrix.mul_assoc S K L]
  rw [matrix_eq, expansion_trace S T (K * L) inverse]

end AEtherFlow.GRBenchmark.KinematicInvariance
