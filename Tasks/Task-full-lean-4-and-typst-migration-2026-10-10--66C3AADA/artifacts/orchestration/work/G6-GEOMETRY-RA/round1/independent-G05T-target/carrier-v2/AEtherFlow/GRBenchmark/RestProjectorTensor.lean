import AEtherFlow.GRBenchmark.RestSpace
import Mathlib.LinearAlgebra.Basis.Defs

/-! Trusted carrier for the independently specified pointwise G05T target. -/
namespace AEtherFlow.GRBenchmark.RestProjectorTensor

universe v i
variable {V : Type v} [AddCommGroup V] [Module ℝ V]

/-- Put the same lowered observer covector in the two covariant slots. -/
noncomputable def covariant (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u : V) :
    LinearMap.BilinForm ℝ V :=
  g + ((c ^ 2)⁻¹ : ℝ) • (g u).smulRight (g u)

/-- Identity plus the observer rank-one endomorphism. -/
noncomputable def mixed (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u : V) :
    V →ₗ[ℝ] V :=
  LinearMap.id + ((c ^ 2)⁻¹ : ℝ) • (g u).smulRight u

theorem covariant_apply (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u x y : V) :
    covariant g c u x y = g x y + g u x * g u y / c ^ 2 := by
  simp only [covariant, LinearMap.add_apply, LinearMap.smul_apply,
    LinearMap.smulRight_apply, smul_eq_mul, div_eq_mul_inv]
  ac_rfl

theorem mixed_apply (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u y : V) :
    mixed g c u y = restProjector g c u y := by
  have rankOne : mixed g c u y = y + (((c ^ 2)⁻¹ : ℝ) * g u y) • u := by
    simp only [mixed, LinearMap.add_apply, LinearMap.id_apply, LinearMap.smul_apply,
      LinearMap.smulRight_apply, smul_smul]
  rw [rankOne, restProjector, div_eq_mul_inv, mul_comm (g u y)]

theorem lower_mixed (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u x y : V)
    (symmetric : ∀ a b : V, g a b = g b a) :
    g x (mixed g c u y) = covariant g c u x y := by
  rw [mixed_apply, covariant_apply]
  simp only [restProjector, map_add, map_smul, smul_eq_mul, symmetric x u]
  ring

theorem raise_first (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u y : V)
    (flat : V ≃ₗ[ℝ] (V →ₗ[ℝ] ℝ))
    (metric_dual : ∀ a b : V, flat b a = g a b)
    (symmetric : ∀ a b : V, g a b = g b a) :
    flat.symm ((covariant g c u).flip y) = mixed g c u y := by
  have lowered : (covariant g c u).flip y = flat (mixed g c u y) := by
    ext x
    change covariant g c u x y = flat (mixed g c u y) x
    rw [metric_dual x (mixed g c u y)]
    exact (lower_mixed g c u x y symmetric).symm
  rw [lowered, flat.symm_apply_apply]

theorem mixed_components {I : Type i} [DecidableEq I] (b : Module.Basis I ℝ V)
    (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u : V) (i j : I) :
    b.repr (mixed g c u (b j)) i =
      (if i = j then 1 else 0) + b.repr u i * g u (b j) / c ^ 2 := by
  rw [mixed_apply]
  simp only [restProjector, map_add, map_smul, Finsupp.add_apply, Finsupp.smul_apply,
    smul_eq_mul, b.repr_self_apply, div_eq_mul_inv]
  have delta : (if j = i then (1 : ℝ) else 0) =
      (if i = j then 1 else 0) := by
    by_cases same : i = j
    · rw [if_pos same, if_pos same.symm]
    · rw [if_neg same, if_neg (Ne.symm same)]
  rw [delta, mul_comm (g u (b j) * (c ^ 2)⁻¹) (b.repr u i)]
  rw [← mul_assoc (b.repr u i) (g u (b j)) ((c ^ 2)⁻¹)]

theorem covariant_contract (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u x : V)
    (hc : 0 < c) (hu : g u u = -(c ^ 2))
    (symmetric : ∀ a b : V, g a b = g b a) :
    covariant g c u x u = 0 := by
  calc
    covariant g c u x u = covariant g c u u x := by
      rw [covariant_apply g c u x u, covariant_apply g c u u x, symmetric x u,
        mul_comm (g u x) (g u u)]
    _ = g u (mixed g c u x) := (lower_mixed g c u u x symmetric).symm
    _ = 0 := by
      rw [mixed_apply, restProjector_orthogonal g c u x hc hu]

theorem mixed_comp (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u : V)
    (hc : 0 < c) (hu : g u u = -(c ^ 2)) :
    (mixed g c u).comp (mixed g c u) = mixed g c u := by
  ext y
  change mixed g c u (mixed g c u y) = mixed g c u y
  rw [mixed_apply g c u (mixed g c u y), mixed_apply g c u y]
  exact restProjector_idempotent g c u y hc hu

end AEtherFlow.GRBenchmark.RestProjectorTensor
