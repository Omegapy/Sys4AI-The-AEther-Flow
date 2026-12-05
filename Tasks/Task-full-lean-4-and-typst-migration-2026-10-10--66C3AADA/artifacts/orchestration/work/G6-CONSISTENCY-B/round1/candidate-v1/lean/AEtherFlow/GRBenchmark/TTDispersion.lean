import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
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

/-- A real oscillatory representative has second time derivative -ω² cos(ωt).
This checks the oscillator after reducing the spatial derivatives to their
Fourier symbol. It makes no initial-value or zero-mode assertion. -/
theorem cosine_mode_derivatives (omega t : ℝ) :
    HasDerivAt (fun s : ℝ => Real.cos (omega * s)) (-Real.sin (omega * t) * omega) t ∧
    HasDerivAt (fun s : ℝ => -Real.sin (omega * s) * omega)
      (-omega ^ 2 * Real.cos (omega * t)) t := by
  have harg := (hasDerivAt_id t).const_mul omega
  refine ⟨?_, ?_⟩
  · simpa only [id_eq] using (Real.hasDerivAt_cos (omega * t)).comp t harg
  · have hs := ((Real.hasDerivAt_sin (omega * t)).comp t harg).neg.mul_const omega
    convert hs using 1 <;> simp <;> ring

theorem reduced_euler_lagrange (c A acceleration laplacian : ℝ) (hA : A ≠ 0) :
    2 * A * acceleration - 2 * A * c ^ 2 * laplacian = 0 ↔
      acceleration - c ^ 2 * laplacian = 0 := by
  have htwoA : (2 : ℝ) * A ≠ 0 := mul_ne_zero (by norm_num) hA
  rw [show 2 * A * acceleration - 2 * A * c ^ 2 * laplacian =
      (2 * A) * (acceleration - c ^ 2 * laplacian) by ring, mul_eq_zero]
  simp [htwoA]

end

end AEtherFlow.GRBenchmark.TTDispersion
