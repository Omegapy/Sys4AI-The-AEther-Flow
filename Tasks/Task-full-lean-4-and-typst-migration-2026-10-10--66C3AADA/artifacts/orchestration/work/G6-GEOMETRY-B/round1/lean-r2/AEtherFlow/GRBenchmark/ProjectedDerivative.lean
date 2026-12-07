import AEtherFlow.GRBenchmark.RestProjectorTensor

namespace AEtherFlow.GRBenchmark.ProjectedDerivative

universe v i
variable {V : Type v} [AddCommGroup V] [Module ℝ V]

/-- Pullback on the derivative covector for a scalar. -/
def scalar (P : V →ₗ[ℝ] V) (df : V →ₗ[ℝ] ℝ) : V →ₗ[ℝ] ℝ :=
  df.comp P

/-- Precompose the derivative slot and every covariant free slot with P.
This is a pointwise construction for the specified covariant tensor. -/
def covariantSlots {I : Type i} (P : V →ₗ[ℝ] V)
    (derivative : V → (I → V) → ℝ) (x : V) (arguments : I → V) : ℝ :=
  derivative (P x) (fun j => P (arguments j))

theorem scalar_spatial (P : V →ₗ[ℝ] V) (df : V →ₗ[ℝ] ℝ)
    (u : V) (killsObserver : P u = 0) :
    scalar P df u = 0 := by
  simp [scalar, killsObserver]

theorem spatial_derivative_slot {I : Type i} (P : V →ₗ[ℝ] V)
    (derivative : V → (I → V) → ℝ) (u : V) (arguments : I → V)
    (killsObserver : P u = 0) (zeroDerivative : ∀ slots, derivative 0 slots = 0) :
    covariantSlots P derivative u arguments = 0 := by
  simp [covariantSlots, killsObserver, zeroDerivative]

theorem spatial_free_slot {I : Type i} (P : V →ₗ[ℝ] V)
    (derivative : V → (I → V) → ℝ) (u x : V) (arguments : I → V) (j : I)
    (observerInSlot : arguments j = u) (killsObserver : P u = 0)
    (zeroSlot : ∀ x slots, slots j = 0 → derivative x slots = 0) :
    covariantSlots P derivative x arguments = 0 := by
  apply zeroSlot
  rw [observerInSlot, killsObserver]

end AEtherFlow.GRBenchmark.ProjectedDerivative
