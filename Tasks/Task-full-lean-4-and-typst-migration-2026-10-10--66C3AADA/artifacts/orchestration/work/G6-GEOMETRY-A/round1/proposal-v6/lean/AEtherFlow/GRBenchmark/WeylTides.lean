import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/-! The electric contraction at a tangent space, with the pair symmetries
    and trace identity of the lowered Weyl tensor as explicit premises. -/

namespace AEtherFlow.GRBenchmark.GeometryWeylTides

open scoped BigOperators

noncomputable def electric {V : Type*} (C : V → V → V → V → ℝ)
    (c : ℝ) (u x y : V) : ℝ := C x u y u / c ^ 2

theorem electric_symmetric {V : Type*} (C : V → V → V → V → ℝ)
    (pair_exchange : ∀ x z y w, C x z y w = C y w x z)
    (c : ℝ) (u x y : V) : electric C c u x y = electric C c u y x := by
  exact congrArg (fun t : ℝ => t / c ^ 2) (pair_exchange x u y u)

theorem electric_spatial {V : Type*} (C : V → V → V → V → ℝ)
    (first_pair : ∀ x z y w, C x z y w = -C z x y w)
    (second_pair : ∀ x z y w, C x z y w = -C x z w y)
    (c : ℝ) (u x : V) : electric C c u u x = 0 ∧ electric C c u x u = 0 := by
  have left : C u u x u = 0 := by linarith only [first_pair u u x u]
  have right : C x u u u = 0 := by linarith only [second_pair x u u u]
  simp [electric, left, right]

theorem electric_trace_free {V ι : Type*} [Fintype ι] (C : V → V → V → V → ℝ)
    (basis : ι → V) (inverse : ι → ι → ℝ) (c : ℝ) (u : V)
    (weyl_trace : ∑ i, ∑ j, inverse i j * C (basis i) u (basis j) u = 0) :
    ∑ i, ∑ j, inverse i j * electric C c u (basis i) (basis j) = 0 := by
  simp only [electric, div_eq_mul_inv, ← mul_assoc, ← Finset.sum_mul, weyl_trace, zero_mul]

end AEtherFlow.GRBenchmark.GeometryWeylTides
