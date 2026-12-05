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
  let _ : CommMonoid ℝ := @CommSemiring.toCommMonoid ℝ Real.instCommSemiring
  let _ : CommSemigroup ℝ := @CommMonoid.toCommSemigroup ℝ inferInstance
  let _ : Semigroup ℝ := @Monoid.toSemigroup ℝ Real.instMonoid
  let _ : AddCommGroup ℝ := @Ring.toAddCommGroup ℝ Real.instRing
  let _ : AddGroup ℝ := @AddCommGroup.toAddGroup ℝ inferInstance
  let _ : AddCommSemigroup ℝ := @AddCommMonoid.toAddCommSemigroup ℝ Real.instAddCommMonoid
  let _ : AddSemigroup ℝ := @AddMonoid.toAddSemigroup ℝ (@AddCommMonoid.toAddMonoid ℝ Real.instAddCommMonoid)
  have fourHalf (a : ℝ) : 4 * (a / 2) = 2 * a := by ring
  have fourQuarter (a : ℝ) : 4 * (a / 4) = a := by ring
  have twiceTwo : (2 : ℝ) * 2 = 4 := by ring
  have parallelogram (a b : ℝ) : (a + b)^2 + (a - b)^2 = 2 * (a^2 + b^2) := by ring
  have stiffness : ω^2 + 4 * spring ω δ = ((2 + δ) * ω)^2 := by
    unfold spring
    rw [fourQuarter, sub_mul, one_mul, add_comm, sub_add_cancel, mul_pow]
  have forceSum (a b z : ℝ) : (-a - z) + (-b + z) = -(a + b) := by
    rw [sub_eq_add_neg, add_add_add_comm, neg_add_cancel, add_zero, neg_add]
  have forceDiff (a b z : ℝ) : (-a - z) - (-b + z) = -((a - b) + 2*z) := by ring
  have dial (a b : ℝ) : (a + b) - (a - b) = 2*b := by
    rw [sub_eq_add_neg a b, add_comm a b, add_comm a (-b),
      add_sub_add_right_eq_sub, sub_neg_eq_add, mul_comm, mul_two]
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · unfold energy modalEnergy4
    rw [mul_add, mul_add, fourHalf, fourHalf, mul_left_comm 2 (ω^2),
      ← parallelogram q Q, mul_add (ω^2) ((q + Q)^2) ((q - Q)^2), ← mul_assoc 4 (spring ω δ),
      parallelogram p P, ← stiffness, add_mul]
    simp only [add_assoc]
  · unfold carrierForce displayForce
    rw [forceSum, mul_add]
  · unfold carrierForce displayForce
    rw [forceDiff, ← mul_sub, ← mul_assoc 2 (2 * spring ω δ),
      ← mul_assoc 2 2, twiceTwo, ← add_mul, stiffness]
  · rw [dial, mul_sub]
  · exact (dial p P).symm

end AEtherFlow.GRBenchmark.AffineClockDisplay
