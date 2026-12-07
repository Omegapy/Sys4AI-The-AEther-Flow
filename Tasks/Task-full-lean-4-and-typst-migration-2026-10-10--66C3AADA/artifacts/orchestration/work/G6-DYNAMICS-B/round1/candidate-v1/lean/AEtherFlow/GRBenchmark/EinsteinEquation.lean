import AEtherFlow.GRBenchmark.MetricVariation
import Mathlib.Tactic.NormNum

namespace AEtherFlow.GRBenchmark.EinsteinEquation

noncomputable section

/-- Pointwise benchmark coupling in length-valued coordinates. -/
def coupling (c pi G : ℝ) : ℝ := 8 * pi * G / c ^ 4

theorem coefficient_ratio (c pi G : ℝ) (hc : c ≠ 0) (hp : pi ≠ 0) (hG : G ≠ 0) :
    (1 / (2 * c)) / Action.gravitationalPrefactor c pi G = coupling c pi G := by
  unfold Action.gravitationalPrefactor coupling
  field_simp [hc, hp, hG] <;> ring

theorem coupling_nonzero (c pi G : ℝ) (hc : c ≠ 0) (hp : pi ≠ 0) (hG : G ≠ 0) :
    coupling c pi G ≠ 0 :=
  div_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num) hp) hG) (pow_ne_zero 4 hc)

/-- The fundamental lemma of the calculus of variations is upstream of
this algebraic equivalence. The bulk coefficient is already pointwise. -/
theorem pointwise_field_equation (c pi G Λ einstein metric stress : ℝ)
    (hc : c ≠ 0) (hp : pi ≠ 0) (hG : G ≠ 0) :
    MetricVariation.bulkCoefficient c pi G Λ einstein metric stress = 0 ↔
      einstein + Λ * metric = coupling c pi G * stress := by
  have hprefactor : Action.gravitationalPrefactor c pi G ≠ 0 :=
    div_ne_zero (pow_ne_zero 3 hc) (mul_ne_zero (mul_ne_zero (by norm_num) hp) hG)
  have factor :
      MetricVariation.bulkCoefficient c pi G Λ einstein metric stress =
        Action.gravitationalPrefactor c pi G *
          (einstein + Λ * metric - coupling c pi G * stress) := by
    unfold MetricVariation.bulkCoefficient Action.gravitationalPrefactor coupling
    field_simp [hc, hp, hG] <;> ring
  rw [factor]
  constructor
  · intro h
    exact sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_left hprefactor)
  · intro h
    rw [h, sub_self, mul_zero]

theorem zero_cosmological_constant (c pi G einstein metric stress : ℝ)
    (hc : c ≠ 0) (hp : pi ≠ 0) (hG : G ≠ 0) :
    MetricVariation.bulkCoefficient c pi G 0 einstein metric stress = 0 ↔
      einstein = coupling c pi G * stress := by
  simpa using pointwise_field_equation c pi G 0 einstein metric stress hc hp hG

end

end AEtherFlow.GRBenchmark.EinsteinEquation
