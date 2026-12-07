import AEtherFlow.GRBenchmark.TTDispersion
import Mathlib.Tactic.Ring

namespace AEtherFlow.GRBenchmark.HyperbolicEvolution

noncomputable section

/-- Scalar principal part of the specified flat wave equation. -/
def wavePrincipal (c τ kx ky kz : ℝ) : ℝ :=
  τ ^ 2 - c ^ 2 * TTDispersion.squaredWaveNumber kx ky kz

theorem characteristic_roots (c τ kx ky kz spatialNorm : ℝ)
    (hNorm : TTDispersion.squaredWaveNumber kx ky kz = spatialNorm ^ 2) :
    wavePrincipal c τ kx ky kz = 0 ↔ τ = c * spatialNorm ∨ τ = -(c * spatialNorm) := by
  unfold wavePrincipal
  rw [hNorm]
  have factor : τ ^ 2 - c ^ 2 * spatialNorm ^ 2 = (τ - c * spatialNorm) * (τ + c * spatialNorm) := by
    ring
  rw [factor, mul_eq_zero, sub_eq_zero]
  constructor
  · rintro (h | h)
    · exact Or.inl h
    · exact Or.inr (eq_neg_of_add_eq_zero_left h)
  · rintro (h | h)
    · exact Or.inl h
    · exact Or.inr (by rw [h, neg_add_cancel])

theorem distinct_characteristic_roots (c spatialNorm : ℝ) (hc : c > 0) (hn : spatialNorm > 0) :
    c * spatialNorm ≠ -(c * spatialNorm) := by
  have positive := mul_pos hc hn
  intro equal
  linarith only [positive, equal]

end

end AEtherFlow.GRBenchmark.HyperbolicEvolution
