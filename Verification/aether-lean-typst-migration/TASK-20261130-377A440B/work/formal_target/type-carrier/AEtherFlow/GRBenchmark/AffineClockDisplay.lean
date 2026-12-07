import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring

set_option autoImplicit false

namespace AEtherFlow.GRBenchmark.AffineClockDisplay

/-- Coefficient of the squared separation in the unit-mass, detuned clock energy. -/
noncomputable def spring (ω δ : ℝ) : ℝ :=
  (((2 + δ) ^ 2 - 1) * ω ^ 2) / 4

/-- Hamiltonian in the physical carrier and display coordinates with conjugate momenta. -/
noncomputable def energy (ω δ q Q p P : ℝ) : ℝ :=
  (p ^ 2 + P ^ 2) / 2 + ω ^ 2 * (q ^ 2 + Q ^ 2) / 2 + spring ω δ * (q - Q) ^ 2

/-- Negative carrier-coordinate derivative of the Hamiltonian. -/
noncomputable def carrierForce (ω δ q Q : ℝ) : ℝ :=
  -(ω ^ 2 * q) - 2 * spring ω δ * (q - Q)

/-- Negative display-coordinate derivative of the same Hamiltonian. -/
noncomputable def displayForce (ω δ q Q : ℝ) : ℝ :=
  -(ω ^ 2 * Q) + 2 * spring ω δ * (q - Q)

/-- Four times the energy written in the unnormalized sum and difference modes. -/
noncomputable def modalEnergy4 (ω δ x y u v : ℝ) : ℝ :=
  u ^ 2 + v ^ 2 + ω ^ 2 * x ^ 2 + ((2 + δ) * ω) ^ 2 * y ^ 2

/-- The energy and both forces separate into two modes. Reconstructing the signed
dial offset and velocity in those modes keeps the same physical crossing criterion. -/
theorem detuned_energy_forces_and_readout (ω δ q Q p P h : ℝ) :
    4 * energy ω δ q Q p P = modalEnergy4 ω δ (q + Q) (q - Q) (p + P) (p - P) ∧
    carrierForce ω δ q Q + displayForce ω δ q Q = -(ω ^ 2 * (q + Q)) ∧
    carrierForce ω δ q Q - displayForce ω δ q Q = -(((2 + δ) * ω) ^ 2 * (q - Q)) ∧
    2 * (Q - h) = (q + Q) - (q - Q) - 2 * h ∧
    2 * P = (p + P) - (p - P) := by
  -- This carrier freezes only the statement. A distinct author supplies the proof.
  sorry

end AEtherFlow.GRBenchmark.AffineClockDisplay
