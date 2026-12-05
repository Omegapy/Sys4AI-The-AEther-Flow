import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.BilinearForm.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace AEtherFlow.GRBenchmark.PerfectFluid

noncomputable section

variable {V : Type*} [AddCommMonoid V] [Module ℝ V]

/-- The covariant stress of the specified perfect fluid at a point. -/
def stress (g : LinearMap.BilinForm ℝ V) (u : V)
    (c density pressure : ℝ) (x y : V) : ℝ :=
  (density + pressure / c ^ 2) * g u x * g u y + pressure * g x y

theorem measured_energy_density (g : LinearMap.BilinForm ℝ V) (u : V)
    (c density pressure : ℝ) (hc : c ≠ 0) (normalized : g u u = -(c ^ 2)) :
    stress g u c density pressure u u / c ^ 2 = density * c ^ 2 := by
  unfold stress
  rw [normalized]
  field_simp [hc]
  <;> ring

end

end AEtherFlow.GRBenchmark.PerfectFluid
