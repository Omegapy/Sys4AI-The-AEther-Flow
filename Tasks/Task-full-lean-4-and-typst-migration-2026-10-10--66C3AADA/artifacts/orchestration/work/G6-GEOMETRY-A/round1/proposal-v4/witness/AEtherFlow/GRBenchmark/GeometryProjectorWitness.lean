import AEtherFlow.GRBenchmark.RestProjectorTensor
import AEtherFlow.GRBenchmark.RestSpaceSignature

/-! An independent mathematical test input for the proposed pointwise bridge.
    It uses the existing four-dimensional Lorentzian signature model. -/

namespace AEtherFlow.GRBenchmark.GeometryProjectorWitness

open LorentzSignature RestProjectorTensor

noncomputable def spatialUnit (i : Fin 3) : Space :=
  WithLp.toLp 2 (fun j : Fin 3 => if j = i then (1 : ℝ) else 0)

theorem eta_injective : Function.Injective eta := by
  intro x y equal
  have same (z : Frame) : eta x z = eta y z :=
    congrArg (fun f : Frame →ₗ[ℝ] ℝ => f z) equal
  have time : x.1 = y.1 := by
    have h := same (1, 0)
    simp [eta_apply, spatialPair] at h
    exact h
  apply Prod.ext time
  ext i
  fin_cases i
  · simpa [eta_apply, spatialPair, spatialUnit] using same (0, spatialUnit 0)
  · simpa [eta_apply, spatialPair, spatialUnit] using same (0, spatialUnit 1)
  · simpa [eta_apply, spatialPair, spatialUnit] using same (0, spatialUnit 2)

theorem normalized_nonzero_fixed :
    eta (resting 1) (resting 1) = -((1 : ℝ) ^ 2) ∧
    Future eta standardSignature (resting 1) ∧
    eta (0, spatialUnit 0) (0, spatialUnit 0) = 1 ∧
    raiseFirst eta eta_injective (covariant eta 1 (resting 1)) (0, spatialUnit 0) =
      (0, spatialUnit 0) := by
  refine ⟨resting_normalized 1, resting_future 1 (by norm_num), ?_, ?_⟩
  · norm_num [eta_apply, spatialPair, spatialUnit]
  · rw [raised_eq_ordered eta eta_injective eta_symmetric]
    simp [restProjector, eta_apply, spatialPair, resting]

end AEtherFlow.GRBenchmark.GeometryProjectorWitness
