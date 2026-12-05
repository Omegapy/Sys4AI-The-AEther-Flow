import AEtherFlow.GRBenchmark.RestProjectorTensor
import Mathlib.LinearAlgebra.BilinearForm.Properties
import Mathlib.LinearAlgebra.StdBasis
import Mathlib.Tactic.FinCases

namespace AEtherFlow.GRBenchmark.RestProjectorTensorWitness

open RestProjectorTensor

/-- Use Mathlib's finite-dimensional inverse metric to raise the first index. -/
theorem inverse_metric {V : Type*} [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V]
    (g : LinearMap.BilinForm ℝ V) (hg : g.Nondegenerate)
    (symmetric : ∀ a b : V, g a b = g b a) (c : ℝ) (u y : V) :
    (g.toDual hg).symm ((covariant g c u).flip y) = mixed g c u y :=
  raise_first g c u y (g.toDual hg) (fun a b => symmetric b a) symmetric

abbrev Tangent := Fin 4 → ℝ

def coordinate (j : Fin 4) : Tangent := fun i => if i = j then 1 else 0

/-- Diagonal (-1,1,1,1) in the displayed four-coordinate basis. -/
noncomputable def eta : LinearMap.BilinForm ℝ Tangent :=
  LinearMap.mk₂ ℝ (fun x y => -x 0 * y 0 + x 1 * y 1 + x 2 * y 2 + x 3 * y 3)
    (by intro x z y; simp only [Pi.add_apply]; ring)
    (by intro a x y; simp only [Pi.smul_apply, smul_eq_mul]; ring)
    (by intro x y z; simp only [Pi.add_apply]; ring)
    (by intro a x y; simp only [Pi.smul_apply, smul_eq_mul]; ring)

theorem eta_symmetric (x y : Tangent) : eta x y = eta y x := by
  simp only [eta, LinearMap.mk₂_apply]
  ring

theorem eta_separates (x : Tangent) (h : ∀ y, eta x y = 0) : x = 0 := by
  funext i
  fin_cases i
  all_goals
    first
    | simpa [eta, LinearMap.mk₂_apply, coordinate] using h (coordinate 0)
    | simpa [eta, LinearMap.mk₂_apply, coordinate] using h (coordinate 1)
    | simpa [eta, LinearMap.mk₂_apply, coordinate] using h (coordinate 2)
    | simpa [eta, LinearMap.mk₂_apply, coordinate] using h (coordinate 3)

theorem eta_nondegenerate : eta.Nondegenerate := by
  constructor
  · exact eta_separates
  · intro y hy
    apply eta_separates
    intro x
    rw [eta_symmetric y x]
    exact hy x

theorem coordinate_witness :
    eta (coordinate 0) (coordinate 0) = -((1 : ℝ) ^ 2) ∧
    eta (coordinate 1) (coordinate 1) = 1 ∧
    coordinate 1 ≠ 0 ∧
    (eta.toDual eta_nondegenerate).symm ((covariant eta 1 (coordinate 0)).flip (coordinate 1)) =
      coordinate 1 := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · norm_num [eta, LinearMap.mk₂_apply, coordinate]
  · norm_num [eta, LinearMap.mk₂_apply, coordinate]
  · intro h
    have h1 := congrFun h (1 : Fin 4)
    norm_num [coordinate] at h1
  · rw [inverse_metric eta eta_nondegenerate eta_symmetric, mixed_apply]
    have h : eta (coordinate 0) (coordinate 1) = 0 := by
      norm_num [eta, LinearMap.mk₂_apply, coordinate]
    simp [restProjector, h]

end AEtherFlow.GRBenchmark.RestProjectorTensorWitness
