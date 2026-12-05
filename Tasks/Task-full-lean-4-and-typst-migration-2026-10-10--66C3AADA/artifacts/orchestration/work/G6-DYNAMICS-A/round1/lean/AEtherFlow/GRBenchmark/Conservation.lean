import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Module.LinearMap.Basic
import Mathlib.Data.Real.Basic

namespace AEtherFlow.GRBenchmark.Conservation

open scoped BigOperators

variable {Tensor Current : Type*}
  [AddCommMonoid Tensor] [Module ℝ Tensor] [AddCommMonoid Current] [Module ℝ Current]

/-- Apply local divergence to the adopted field equation. The contracted
Bianchi and metric-compatibility identities are geometric premises. -/
theorem total_on_shell (divergence : Tensor →ₗ[ℝ] Current)
    (einstein metric stress : Tensor) (Λ κ : ℝ) (hκ : κ ≠ 0)
    (bianchi : divergence einstein = 0) (compatible : divergence metric = 0)
    (fieldEquation : einstein + Λ • metric = κ • stress) :
    divergence stress = 0 := by
  have zero : κ • divergence stress = 0 := by
    simpa [bianchi, compatible] using (congrArg divergence fieldEquation).symm
  calc
    divergence stress = κ⁻¹ • (κ • divergence stress) := by
      rw [smul_smul, inv_mul_cancel₀ hκ, one_smul]
    _ = 0 := by rw [zero, smul_zero]

theorem finite_exchange_sum {Sector : Type*} [Fintype Sector]
    (divergence : Tensor →ₗ[ℝ] Current) (component : Sector → Tensor)
    (exchange : Sector → Current) (componentLaw : ∀ i, divergence (component i) = exchange i)
    (total : divergence (∑ i, component i) = 0) :
    ∑ i, exchange i = 0 := by
  calc
    (∑ i, exchange i) = ∑ i, divergence (component i) :=
      Finset.sum_congr rfl fun i _ => (componentLaw i).symm
    _ = divergence (∑ i, component i) := (map_sum divergence component Finset.univ).symm
    _ = 0 := total

theorem separate_iff_no_exchange {Sector : Type*}
    (divergence : Tensor →ₗ[ℝ] Current) (component : Sector → Tensor)
    (exchange : Sector → Current) (componentLaw : ∀ i, divergence (component i) = exchange i) :
    (∀ i, divergence (component i) = 0) ↔ (∀ i, exchange i = 0) := by
  constructor
  · intro conserved i
    exact (componentLaw i).symm.trans (conserved i)
  · intro noExchange i
    exact (componentLaw i).trans (noExchange i)

end AEtherFlow.GRBenchmark.Conservation
