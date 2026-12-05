import AEtherFlow.GRBenchmark.EinsteinEquation
import AEtherFlow.GRBenchmark.PerfectFluid
import Mathlib.Algebra.Module.LinearMap.Basic

namespace AEtherFlow.GRBenchmark.CosmologicalConstant

noncomputable section

def vacuumDensity (c pi G Λ : ℝ) : ℝ := Λ * c ^ 2 / (8 * pi * G)

def vacuumPressure (c pi G Λ : ℝ) : ℝ := -(vacuumDensity c pi G Λ * c ^ 2)

def vacuumTensor {Tensor : Type*} [AddCommGroup Tensor] [Module ℝ Tensor]
    (κ Λ : ℝ) (metric : Tensor) : Tensor :=
  (-(Λ / κ)) • metric

theorem equivalent_placement {Tensor : Type*} [AddCommGroup Tensor] [Module ℝ Tensor]
    (κ Λ : ℝ) (einstein metric matter : Tensor) (hk : κ ≠ 0) :
    einstein + Λ • metric = κ • matter ↔
      einstein = κ • (matter + vacuumTensor κ Λ metric) := by
  have coefficient : κ * (-(Λ / κ)) = -Λ := by
    field_simp [hk] <;> ring
  rw [vacuumTensor, smul_add, smul_smul, coefficient, neg_smul, ← sub_eq_add_neg]
  exact eq_sub_iff_add_eq.symm

theorem physical_vacuum_pressure (c pi G Λ : ℝ)
    (hc : c ≠ 0) (hp : pi ≠ 0) (hG : G ≠ 0) :
    -(Λ / EinsteinEquation.coupling c pi G) = vacuumPressure c pi G Λ := by
  unfold EinsteinEquation.coupling vacuumPressure vacuumDensity
  field_simp [hc, hp, hG] <;> ring

theorem vacuum_fluid_stress {V : Type*} (g : V → V → ℝ) (u x y : V)
    (c pi G Λ : ℝ) (hc : c ≠ 0) :
    PerfectFluid.stressAt g u c (vacuumDensity c pi G Λ) (vacuumPressure c pi G Λ) x y =
      vacuumPressure c pi G Λ * g x y := by
  apply PerfectFluid.stress_of_zero_enthalpy
  unfold vacuumPressure
  field_simp [hc] <;> ring

theorem constant_vacuum_conserved {Tensor Covector : Type*}
    [AddCommGroup Tensor] [Module ℝ Tensor] [AddCommGroup Covector] [Module ℝ Covector]
    (D : Tensor →ₗ[ℝ] Covector) (κ Λ : ℝ) (metric : Tensor) (compatible : D metric = 0) :
    D (vacuumTensor κ Λ metric) = 0 := by
  simp [vacuumTensor, compatible]

end

end AEtherFlow.GRBenchmark.CosmologicalConstant
