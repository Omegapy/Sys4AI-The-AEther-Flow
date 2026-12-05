import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace AEtherFlow.GRBenchmark.TTDispersion

noncomputable section

/-- Fourier symbol evaluated on a nonzero real amplitude component. The
signed real factors are supplied by differentiating the Fourier ansatz. -/
theorem dispersion_from_nonzero_amplitude {c omega kSquared amplitude : ℝ}
    (hamp : amplitude ≠ 0) (hmode : (-omega ^ 2 + c ^ 2 * kSquared) * amplitude = 0) :
    omega ^ 2 = c ^ 2 * kSquared := by
  have hs := (mul_eq_zero.mp hmode).resolve_right hamp
  linarith

theorem finite_wavenumber_frequency_nonzero {c omega kSquared : ℝ}
    (hc : 0 < c) (hk : 0 < kSquared) (hdisp : omega ^ 2 = c ^ 2 * kSquared) : omega ≠ 0 := by
  intro hz
  have hp := mul_pos (pow_pos hc 2) hk
  rw [← hdisp, hz] at hp
  norm_num at hp

/-- Both frequencies satisfy the Fourier condition in the flat reduced sector. -/
theorem real_frequency_pair (c kLength : ℝ) :
    (c * kLength) ^ 2 = c ^ 2 * kLength ^ 2 ∧
    (-(c * kLength)) ^ 2 = c ^ 2 * kLength ^ 2 := by
  constructor <;> ring

/-- One real oscillatory representative repeats after 2π/ω when ω > 0.
This verifies the finite-frequency period after the spatial reduction. -/
theorem cosine_mode_period (omega t : ℝ) (hω : 0 < omega) :
    0 < 2 * Real.pi / omega ∧
    Real.cos (omega * (t + 2 * Real.pi / omega)) = Real.cos (omega * t) := by
  refine ⟨div_pos (mul_pos (by norm_num) Real.pi_pos) hω, ?_⟩
  rw [show omega * (t + 2 * Real.pi / omega) = omega * t + 2 * Real.pi by
    field_simp [ne_of_gt hω]]
  exact Real.cos_add_two_pi _

theorem reduced_euler_lagrange (c A acceleration laplacian : ℝ) (hA : A ≠ 0) :
    2 * A * acceleration - 2 * A * c ^ 2 * laplacian = 0 ↔
      acceleration - c ^ 2 * laplacian = 0 := by
  have htwoA : (2 : ℝ) * A ≠ 0 := mul_ne_zero (by norm_num) hA
  rw [show 2 * A * acceleration - 2 * A * c ^ 2 * laplacian =
      (2 * A) * (acceleration - c ^ 2 * laplacian) by ring, mul_eq_zero]
  simp [htwoA]

end

end AEtherFlow.GRBenchmark.TTDispersion
