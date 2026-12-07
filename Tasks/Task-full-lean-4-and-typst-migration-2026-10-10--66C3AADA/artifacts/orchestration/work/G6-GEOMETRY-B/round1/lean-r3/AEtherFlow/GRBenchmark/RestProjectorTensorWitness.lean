import AEtherFlow.GRBenchmark.RestProjectorTensor
import Mathlib.Tactic.FinCases

namespace AEtherFlow.GRBenchmark.RestProjectorTensorWitness

open RestProjectorTensor
abbrev Tangent := Fin 4 → ℝ

def coordinate (j : Fin 4) : Tangent := fun i => if i = j then 1 else 0

/-- The Lorentz form diag(-1,1,1,1) in these four coordinates. -/
noncomputable def eta : LinearMap.BilinForm ℝ Tangent :=
  LinearMap.mk₂ ℝ (fun x y => -x 0 * y 0 + x 1 * y 1 + x 2 * y 2 + x 3 * y 3)
    (by intro x z y; simp only [Pi.add_apply]; ring)
    (by intro a x y; simp only [Pi.smul_apply, smul_eq_mul]; ring)
    (by intro x y z; simp only [Pi.add_apply]; ring)
    (by intro a x y; simp only [Pi.smul_apply, smul_eq_mul]; ring)

theorem eta_symmetric (x y : Tangent) : eta x y = eta y x := by
  simp only [eta, LinearMap.mk₂_apply]
  ring

theorem eta_coordinate (x : Tangent) (i : Fin 4) :
    eta (coordinate i) x = if i = 0 then -x i else x i := by
  fin_cases i <;> norm_num [eta, LinearMap.mk₂_apply, coordinate]

noncomputable def inverse (f : Tangent →ₗ[ℝ] ℝ) : Tangent :=
  fun i => if i = 0 then -f (coordinate i) else f (coordinate i)

/-- Lower with eta and invert by evaluating the covector on the signed
coordinate vectors. This supplies both inverses without a library isometry. -/
noncomputable def flat : Tangent ≃ₗ[ℝ] (Tangent →ₗ[ℝ] ℝ) where
  toLinearMap := eta.flip
  invFun := inverse
  left_inv := by
    intro x
    funext i
    change (if i = 0 then -eta (coordinate i) x else eta (coordinate i) x) = x i
    rw [eta_coordinate x i]
    split_ifs <;> simp
  right_inv := by
    intro f
    ext x
    change eta x (inverse f) = f x
    have expand : x = x 0 • coordinate 0 + x 1 • coordinate 1 +
        x 2 • coordinate 2 + x 3 • coordinate 3 := by
      funext i
      fin_cases i <;> norm_num [coordinate, Pi.add_apply, Pi.smul_apply, smul_eq_mul]
    conv_rhs => rw [expand]
    simp only [map_add, map_smul, smul_eq_mul, eta, LinearMap.mk₂_apply, inverse]
    norm_num
    <;> ring

theorem coordinate_witness :
    eta (coordinate 0) (coordinate 0) = -((1 : ℝ) ^ 2) ∧
    eta (coordinate 1) (coordinate 1) = 1 ∧
    coordinate 1 ≠ 0 ∧
    flat.symm ((covariant eta 1 (coordinate 0)).flip (coordinate 1)) = coordinate 1 := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · norm_num [eta, LinearMap.mk₂_apply, coordinate]
  · norm_num [eta, LinearMap.mk₂_apply, coordinate]
  · intro h
    have h1 := congrFun h (1 : Fin 4)
    norm_num [coordinate] at h1
  · rw [raise_first eta 1 (coordinate 0) (coordinate 1) flat (fun _ _ => rfl) eta_symmetric, mixed_apply]
    have h : eta (coordinate 0) (coordinate 1) = 0 := by
      norm_num [eta, LinearMap.mk₂_apply, coordinate]
    simp [restProjector, h]

end AEtherFlow.GRBenchmark.RestProjectorTensorWitness
