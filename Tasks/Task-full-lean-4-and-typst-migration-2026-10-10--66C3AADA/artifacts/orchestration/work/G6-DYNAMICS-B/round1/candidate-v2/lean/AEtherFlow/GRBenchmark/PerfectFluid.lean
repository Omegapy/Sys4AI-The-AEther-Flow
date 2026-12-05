import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace AEtherFlow.GRBenchmark.PerfectFluid

noncomputable section

/-- Stress pairing at one event in the specified fluid model. The physical
metric is symmetric and the normalized velocity is supplied by the model. -/
def stressAt {V : Type*} (g : V → V → ℝ) (u : V) (c rho p : ℝ) (x y : V) : ℝ :=
  (rho + p / c ^ 2) * g u x * g u y + p * g x y

theorem comoving_energy_density {V : Type*} (g : V → V → ℝ) (u : V)
    (c rho p : ℝ) (hc : c ≠ 0) (normalized : g u u = -(c ^ 2)) :
    stressAt g u c rho p u u / c ^ 2 = rho * c ^ 2 := by
  unfold stressAt
  rw [normalized]
  field_simp [hc] <;> ring

theorem stress_of_zero_enthalpy {V : Type*} (g : V → V → ℝ) (u : V)
    (c rho p : ℝ) (h : rho + p / c ^ 2 = 0) (x y : V) :
    stressAt g u c rho p x y = p * g x y := by
  simp [stressAt, h]

end

end AEtherFlow.GRBenchmark.PerfectFluid
