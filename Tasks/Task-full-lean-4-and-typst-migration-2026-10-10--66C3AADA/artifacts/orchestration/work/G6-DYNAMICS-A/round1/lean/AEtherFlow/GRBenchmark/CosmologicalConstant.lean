import AEtherFlow.GRBenchmark.EinsteinEquation
import AEtherFlow.GRBenchmark.PerfectFluid
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace AEtherFlow.GRBenchmark.CosmologicalConstant

noncomputable section

open EinsteinEquation

def vacuumDensity (c grav Λ : ℝ) : ℝ := Λ * c ^ 2 / (8 * Real.pi * grav)

def vacuumPressure (c grav Λ : ℝ) : ℝ := -(vacuumDensity c grav Λ * c ^ 2)

def vacuumStressComponent (c grav Λ metric : ℝ) : ℝ := -(Λ / coupling c grav) * metric

theorem geometric_or_matter_side (c grav Λ einstein metric stress : ℝ)
    (hc : c ≠ 0) (hG : grav ≠ 0) :
    einstein + Λ * metric = coupling c grav * stress ↔
      einstein = coupling c grav * (stress + vacuumStressComponent c grav Λ metric) := by
  have hκ := coupling_ne_zero c grav hc hG
  have vacuum : coupling c grav * vacuumStressComponent c grav Λ metric = -(Λ * metric) := by
    unfold vacuumStressComponent
    field_simp [hκ]
    <;> ring
  rw [mul_add, vacuum]
  constructor
  · intro h
    rw [← h]
    ring
  · intro h
    rw [h]
    ring

theorem vacuum_as_perfect_fluid {V : Type*} [AddCommMonoid V] [Module ℝ V]
    (g : LinearMap.BilinForm ℝ V) (u x y : V)
    (c grav Λ : ℝ) (hc : c ≠ 0) (hG : grav ≠ 0) :
    PerfectFluid.stress g u c (vacuumDensity c grav Λ) (vacuumPressure c grav Λ) x y =
      vacuumStressComponent c grav Λ (g x y) := by
  have cancel :
      vacuumDensity c grav Λ + vacuumPressure c grav Λ / c ^ 2 = 0 := by
    unfold vacuumPressure
    field_simp [hc]
    <;> ring
  have pressure : vacuumPressure c grav Λ = -(Λ / coupling c grav) := by
    unfold vacuumPressure vacuumDensity coupling
    field_simp [hc, hG, Real.pi_ne_zero]
    <;> ring
  unfold PerfectFluid.stress vacuumStressComponent
  rw [cancel, pressure]
  ring

/-- A real-linear covariant derivative of tensor fields annihilates a
constant multiple of a metric field in its kernel. -/
theorem constant_metric_multiple {Tensor Derivative : Type*}
    [AddCommMonoid Tensor] [Module ℝ Tensor] [AddCommMonoid Derivative] [Module ℝ Derivative]
    (covariant : Tensor →ₗ[ℝ] Derivative) (metric : Tensor) (coefficient : ℝ)
    (compatible : covariant metric = 0) :
    covariant (coefficient • metric) = 0 := by
  simp [compatible]

end

end AEtherFlow.GRBenchmark.CosmologicalConstant
