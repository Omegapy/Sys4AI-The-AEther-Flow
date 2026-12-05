import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Module.LinearMap.Basic
import Mathlib.Data.Real.Basic

namespace AEtherFlow.GRBenchmark.Conservation

open scoped BigOperators

variable {Tensor Covector : Type*}
  [AddCommGroup Tensor] [Module ℝ Tensor] [AddCommGroup Covector] [Module ℝ Covector]

/-- A linear divergence acts on the selected tensor fields. The contracted
Bianchi identity and metric compatibility enter as separate geometric
premises, with constants pulled through divergence. -/
theorem total_from_field_equation (D : Tensor →ₗ[ℝ] Covector)
    (einstein metric stress : Tensor) (Λ κ : ℝ) (hk : κ ≠ 0)
    (bianchi : D einstein = 0) (compatible : D metric = 0)
    (field : einstein + Λ • metric = κ • stress) :
    D stress = 0 := by
  have scaled : κ • D stress = 0 := by
    have h := congrArg (fun t => D t) field
    simpa [map_add, map_smul, bianchi, compatible] using h.symm
  calc
    D stress = κ⁻¹ • (κ • D stress) := (inv_smul_smul₀ hk _).symm
    _ = 0 := by rw [scaled, smul_zero]

theorem exchanges_sum_to_zero {Component : Type*} [Fintype Component]
    (D : Tensor →ₗ[ℝ] Covector) (T : Component → Tensor) (Q : Component → Covector)
    (component : ∀ a, D (T a) = Q a) (total : D (∑ a, T a) = 0) :
    (∑ a, Q a) = 0 := by
  calc
    (∑ a, Q a) = ∑ a, D (T a) := Finset.sum_congr rfl (fun i _ => (component i).symm)
    _ = D (∑ a, T a) := (map_sum D T Finset.univ).symm
    _ = 0 := total

theorem separate_conservation_iff_no_exchange {Component : Type*}
    (D : Tensor →ₗ[ℝ] Covector) (T : Component → Tensor) (Q : Component → Covector)
    (component : ∀ a, D (T a) = Q a) :
    (∀ a, D (T a) = 0) ↔ (∀ a, Q a = 0) := by
  constructor
  · intro h a
    rw [← component a, h a]
  · intro h a
    rw [component a, h a]

end AEtherFlow.GRBenchmark.Conservation
