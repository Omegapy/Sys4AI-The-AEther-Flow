import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

namespace AEtherFlow.GRBenchmark.WeylTides

open scoped BigOperators

noncomputable def electric {V : Type*} (C : V → V → V → V → ℝ)
    (c : ℝ) (u x y : V) : ℝ :=
  C x u y u / c ^ 2

theorem spatial_and_symmetric {V : Type*} (C : V → V → V → V → ℝ)
    (c : ℝ) (u x y : V)
    (lastPair : ∀ a b p q, C a b p q = -C a b q p)
    (exchange : ∀ a b p q, C a b p q = C p q a b) :
    electric C c u x u = 0 ∧ electric C c u x y = electric C c u y x := by
  have h := lastPair x u u u
  have zero : C x u u u = 0 := by linarith
  constructor
  · simp [electric, zero]
  · unfold electric
    rw [exchange x u y u]

/-- The metric-dual index supplies the contraction in an arbitrary finite
frame. The trace-free Weyl identity is an independent tensor premise. -/
theorem contraction_zero {V I : Type*} [Fintype I]
    (C : V → V → V → V → ℝ) (c : ℝ) (u : V) (frame dualFrame : I → V)
    (traceFree : ∑ i, C (frame i) u (dualFrame i) u = 0) :
    ∑ i, electric C c u (frame i) (dualFrame i) = 0 := by
  simp only [electric, div_eq_mul_inv, ← Finset.sum_mul, traceFree, zero_mul]

theorem ricci_flat_scale {V : Type*} (C : V → V → V → V → ℝ)
    (c : ℝ) (u x y : V) (hc : c ≠ 0) :
    -(c ^ 2) * electric C c u x y = -C x u y u := by
  unfold electric
  field_simp [hc]

end AEtherFlow.GRBenchmark.WeylTides
