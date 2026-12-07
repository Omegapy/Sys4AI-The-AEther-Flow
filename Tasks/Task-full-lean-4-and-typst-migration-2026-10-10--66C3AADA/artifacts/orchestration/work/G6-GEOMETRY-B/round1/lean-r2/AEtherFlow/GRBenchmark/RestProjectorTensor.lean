import AEtherFlow.GRBenchmark.RestSpace
import Mathlib.LinearAlgebra.Basis.Defs

/-! Pointwise covariant and mixed observer rest tensors for the adopted GR metric. -/
namespace AEtherFlow.GRBenchmark.RestProjectorTensor

universe v i
variable {V : Type v} [AddCommGroup V] [Module ℝ V]

/-- The covariant tensor, with the first argument in the slot to be raised. -/
noncomputable def covariant (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u : V) :
    LinearMap.BilinForm ℝ V :=
  g + ((c ^ 2)⁻¹ : ℝ) • (g u).smulRight (g u)

/-- The mixed tensor viewed as a real-linear endomorphism. -/
noncomputable def mixed (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u : V) :
    V →ₗ[ℝ] V :=
  LinearMap.id + ((c ^ 2)⁻¹ : ℝ) • (g u).smulRight u

theorem covariant_apply (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u x y : V) :
    covariant g c u x y = g x y + g u x * g u y / c ^ 2 := by
  simp only [covariant, LinearMap.add_apply, LinearMap.smul_apply,
    LinearMap.smulRight_apply, smul_eq_mul, div_eq_mul_inv]
  ring

theorem mixed_apply (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u y : V) :
    mixed g c u y = restProjector g c u y := by
  simp only [mixed, LinearMap.add_apply, LinearMap.id_apply, LinearMap.smul_apply,
    LinearMap.smulRight_apply, restProjector, div_eq_mul_inv, smul_smul]
  rw [mul_comm ((c ^ 2)⁻¹) (g u y)]

theorem lower_mixed (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u x y : V)
    (symmetric : ∀ a b : V, g a b = g b a) :
    g x (mixed g c u y) = covariant g c u x y := by
  rw [mixed_apply, covariant_apply]
  simp only [restProjector, map_add, map_smul, smul_eq_mul]
  rw [symmetric x u]
  ring

/-- The inverse metric raises the covariant first slot. The forward metric
duality is fixed pointwise by the named equation, including its slot order. -/
theorem raise_first (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u y : V)
    (flat : V ≃ₗ[ℝ] (V →ₗ[ℝ] ℝ))
    (metric_dual : ∀ a b : V, flat b a = g a b)
    (symmetric : ∀ a b : V, g a b = g b a) :
    flat.symm ((covariant g c u).flip y) = mixed g c u y := by
  apply flat.injective
  rw [LinearEquiv.apply_symm_apply]
  ext x
  change covariant g c u x y = flat (mixed g c u y) x
  rw [metric_dual, lower_mixed g c u x y symmetric]

/-- In one basis, the output index is `i` and the input index is `j`. -/
theorem mixed_components {I : Type i} [DecidableEq I] (b : Module.Basis I ℝ V)
    (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u : V) (i j : I) :
    b.repr (mixed g c u (b j)) i =
      (if i = j then 1 else 0) + b.repr u i * g u (b j) / c ^ 2 := by
  rw [mixed_apply]
  simp only [restProjector, map_add, map_smul, Finsupp.add_apply, Finsupp.smul_apply,
    smul_eq_mul, b.repr_self_apply, div_eq_mul_inv]
  have delta : (if j = i then (1 : ℝ) else 0) = (if i = j then 1 else 0) := by
    by_cases same : i = j
    · subst j
      simp
    · simp [same, Ne.symm same]
  rw [delta]
  ring

/-- In symmetric metric duality, the lower tensor annihilates the observer. -/
theorem covariant_contract (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u x : V)
    (hc : 0 < c) (hu : g u u = -(c ^ 2))
    (symmetric : ∀ a b : V, g a b = g b a) :
    covariant g c u x u = 0 := by
  calc
    covariant g c u x u = covariant g c u u x := by
      simp only [covariant_apply]
      rw [symmetric x u]
      ring
    _ = g u (restProjector g c u x) := by
      rw [← lower_mixed g c u u x symmetric, mixed_apply]
    _ = 0 := restProjector_orthogonal g c u x hc hu

theorem mixed_comp (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u : V)
    (hc : 0 < c) (hu : g u u = -(c ^ 2)) :
    (mixed g c u).comp (mixed g c u) = mixed g c u := by
  ext y
  simp only [LinearMap.comp_apply, mixed_apply]
  exact restProjector_idempotent g c u y hc hu

end AEtherFlow.GRBenchmark.RestProjectorTensor
