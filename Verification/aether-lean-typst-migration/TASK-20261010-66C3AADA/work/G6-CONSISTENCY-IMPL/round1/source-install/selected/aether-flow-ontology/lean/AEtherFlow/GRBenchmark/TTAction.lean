import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace AEtherFlow.GRBenchmark.TTAction

open scoped BigOperators

noncomputable section

def lengthCoefficient (c pi G : ℝ) : ℝ := c ^ 3 / (64 * pi * G)

def timeCoefficient (c pi G : ℝ) : ℝ := c ^ 2 / (64 * pi * G)

def lengthDensity (c pi G kinetic gradient : ℝ) : ℝ :=
  lengthCoefficient c pi G * (kinetic / c ^ 2 - gradient)

def timeDensity (c pi G kinetic gradient : ℝ) : ℝ :=
  timeCoefficient c pi G * (kinetic - c ^ 2 * gradient)

theorem coordinate_measure (c pi G kinetic gradient : ℝ)
    (hc : c ≠ 0) (hpi : pi ≠ 0) (hG : G ≠ 0) :
    c * lengthDensity c pi G kinetic gradient = timeDensity c pi G kinetic gradient := by
  unfold lengthDensity timeDensity lengthCoefficient timeCoefficient
  field_simp [hc, hpi, hG] <;> ring

def momentum (c pi G velocity : ℝ) : ℝ := 2 * timeCoefficient c pi G * velocity

def energyDensity (c pi G kinetic gradient : ℝ) : ℝ :=
  timeCoefficient c pi G * (kinetic + c ^ 2 * gradient)

theorem legendre_density (c pi G kinetic gradient : ℝ) :
    2 * timeCoefficient c pi G * kinetic - timeDensity c pi G kinetic gradient =
      energyDensity c pi G kinetic gradient := by
  unfold timeDensity energyDensity
  ring

theorem momentum_contraction (c pi G velocity : ℝ) :
    momentum c pi G velocity * velocity = 2 * timeCoefficient c pi G * velocity ^ 2 := by
  unfold momentum
  ring

def squaredNorm {ι : Type*} [Fintype ι] (v : ι → ℝ) : ℝ := ∑ i, v i ^ 2

theorem squared_norm_nonnegative {ι : Type*} [Fintype ι] (v : ι → ℝ) :
    0 ≤ squaredNorm v := by
  exact Finset.sum_nonneg (fun i _ => sq_nonneg (v i))

theorem time_coefficient_positive (c pi G : ℝ) (hc : c > 0) (hpi : pi > 0) (hG : G > 0) :
    timeCoefficient c pi G > 0 := by
  unfold timeCoefficient
  positivity

theorem nonnegative_components {ι κ : Type*} [Fintype ι] [Fintype κ]
    (c pi G : ℝ) (velocity : ι → ℝ) (derivative : κ → ℝ)
    (hc : c > 0) (hpi : pi > 0) (hG : G > 0) :
    0 ≤ timeCoefficient c pi G * squaredNorm velocity ∧
    0 ≤ timeCoefficient c pi G * (c ^ 2 * squaredNorm derivative) := by
  have hA := le_of_lt (time_coefficient_positive c pi G hc hpi hG)
  exact ⟨mul_nonneg hA (squared_norm_nonnegative velocity),
    mul_nonneg hA (mul_nonneg (sq_nonneg c) (squared_norm_nonnegative derivative))⟩

theorem nonnegative_energy {ι κ : Type*} [Fintype ι] [Fintype κ]
    (c pi G : ℝ) (velocity : ι → ℝ) (derivative : κ → ℝ)
    (hc : c > 0) (hpi : pi > 0) (hG : G > 0) :
    0 ≤ energyDensity c pi G (squaredNorm velocity) (squaredNorm derivative) := by
  obtain ⟨hK, hD⟩ := nonnegative_components c pi G velocity derivative hc hpi hG
  unfold energyDensity
  rw [mul_add]
  exact add_nonneg hK hD

end

end AEtherFlow.GRBenchmark.TTAction
