import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace AEtherFlow.GRBenchmark.TTDispersion

noncomputable section

def squaredWaveNumber (kx ky kz : ℝ) : ℝ := kx ^ 2 + ky ^ 2 + kz ^ 2

theorem squared_wave_number_nonnegative (kx ky kz : ℝ) : 0 ≤ squaredWaveNumber kx ky kz := by
  unfold squaredWaveNumber
  positivity

theorem squared_wave_number_positive (kx ky kz : ℝ) (h : kx ≠ 0 ∨ ky ≠ 0 ∨ kz ≠ 0) :
    0 < squaredWaveNumber kx ky kz := by
  unfold squaredWaveNumber
  rcases h with hx | hy | hz
  · nlinarith only [sq_pos_of_ne_zero hx, sq_nonneg ky, sq_nonneg kz]
  · nlinarith only [sq_nonneg kx, sq_pos_of_ne_zero hy, sq_nonneg kz]
  · nlinarith only [sq_nonneg kx, sq_nonneg ky, sq_pos_of_ne_zero hz]

/-- Residual coefficient obtained after substituting the reduced plane-wave ansatz. -/
def modeResidual (c ω kx ky kz amplitude : ℝ) : ℝ :=
  (-(ω ^ 2) + c ^ 2 * squaredWaveNumber kx ky kz) * amplitude

theorem mode_residual_iff (c ω kx ky kz amplitude : ℝ) (nonzero : amplitude ≠ 0) :
    modeResidual c ω kx ky kz amplitude = 0 ↔ ω ^ 2 = c ^ 2 * squaredWaveNumber kx ky kz := by
  unfold modeResidual
  constructor
  · intro h
    have zero := (mul_eq_zero.mp h).resolve_right nonzero
    linarith only [zero]
  · intro h
    rw [h, neg_add_cancel, zero_mul]

theorem finite_wavenumber_frequency_nonzero (c ω kx ky kz : ℝ)
    (hc : c > 0) (nonzero : kx ≠ 0 ∨ ky ≠ 0 ∨ kz ≠ 0)
    (dispersion : ω ^ 2 = c ^ 2 * squaredWaveNumber kx ky kz) : ω ≠ 0 := by
  have positive := mul_pos (pow_pos hc 2) (squared_wave_number_positive kx ky kz nonzero)
  intro zero
  rw [zero, zero_pow (by decide : (2 : ℕ) ≠ 0)] at dispersion
  linarith only [positive, dispersion]

end

end AEtherFlow.GRBenchmark.TTDispersion
