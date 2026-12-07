import AEtherFlow.GRBenchmark.RestSpace
import Mathlib.LinearAlgebra.Dual.Lemmas

/-!
Pointwise real algebra in the adopted GR benchmark. The covariant tensor
takes its first slot before its second. The inverse of the nondegenerate
metric's duality map raises the first slot. The retained ordered projector
still uses `g u v` and retains its independent proof and definition home.
-/

namespace AEtherFlow.GRBenchmark.RestProjectorTensor

open Module
open scoped BigOperators

universe v i

variable {V : Type v} [AddCommGroup V] [Module ℝ V]

/-- The `(0,2)` tensor with components `gᵢⱼ + uᵢ uⱼ / c²`. -/
noncomputable def covariant (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u : V) :
    LinearMap.BilinForm ℝ V :=
  LinearMap.mk₂ ℝ (fun x y => g x y + g u x * g u y / c ^ 2)
    (by intro x z y; simp only [map_add, LinearMap.add_apply]; ring)
    (by intro a x y; simp only [map_smul, LinearMap.smul_apply, smul_eq_mul]; ring)
    (by intro x y z; simp only [map_add]; ring)
    (by intro a x y; simp only [map_smul, smul_eq_mul]; ring)

theorem covariant_apply (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u x y : V) :
    covariant g c u x y = g x y + g u x * g u y / c ^ 2 := rfl

variable [FiniteDimensional ℝ V]

/-- Nondegeneracy gives injectivity of lowering. Equality of finite dimensions supplies its inverse. -/
noncomputable def metricDual (g : LinearMap.BilinForm ℝ V) (hg : Function.Injective g) :
    V ≃ₗ[ℝ] Module.Dual ℝ V :=
  g.linearEquivOfInjective hg Subspace.dual_finrank_eq.symm

/-- At each second-slot vector, apply the inverse metric to the first-slot covector. -/
noncomputable def raiseFirst (g : LinearMap.BilinForm ℝ V) (hg : Function.Injective g)
    (h : LinearMap.BilinForm ℝ V) : V →ₗ[ℝ] V :=
  (metricDual g hg).symm.toLinearMap.comp h.flip

theorem lower_raised (g : LinearMap.BilinForm ℝ V) (hg : Function.Injective g)
    (h : LinearMap.BilinForm ℝ V) (x y : V) : g (raiseFirst g hg h y) x = h x y :=
  congrArg (fun f : Module.Dual ℝ V => f x) ((metricDual g hg).apply_symm_apply (h.flip y))

theorem raised_eq_ordered (g : LinearMap.BilinForm ℝ V) (hg : Function.Injective g)
    (hs : ∀ x y : V, g x y = g y x) (c : ℝ) (u y : V) :
    raiseFirst g hg (covariant g c u) y = restProjector g c u y := by
  apply (metricDual g hg).injective
  ext x
  change g (raiseFirst g hg (covariant g c u) y) x = g (restProjector g c u y) x
  rw [lower_raised, covariant_apply]
  simp only [restProjector, map_add, LinearMap.add_apply, map_smul,
    LinearMap.smul_apply, smul_eq_mul, hs x y]
  ring

theorem covariant_observer_left (g : LinearMap.BilinForm ℝ V) (hg : Function.Injective g)
    (hs : ∀ x y : V, g x y = g y x) (c : ℝ) (u y : V)
    (hc : 0 < c) (hu : g u u = -(c ^ 2)) : covariant g c u u y = 0 := by
  rw [← lower_raised g hg (covariant g c u), raised_eq_ordered g hg hs, hs]
  exact restProjector_orthogonal g c u y hc hu

theorem covariant_observer_right (g : LinearMap.BilinForm ℝ V) (hg : Function.Injective g)
    (hs : ∀ x y : V, g x y = g y x) (c : ℝ) (u x : V)
    (hc : 0 < c) (hu : g u u = -(c ^ 2)) : covariant g c u x u = 0 := by
  calc
    covariant g c u x u = covariant g c u u x := by
      rw [covariant_apply, covariant_apply, hs x u, mul_comm (g u x) (g u u)]
    _ = 0 := covariant_observer_left g hg hs c u x hc hu

theorem mixed_composition (g : LinearMap.BilinForm ℝ V) (hg : Function.Injective g)
    (hs : ∀ x y : V, g x y = g y x) (c : ℝ) (u : V)
    (hc : 0 < c) (hu : g u u = -(c ^ 2)) :
    (raiseFirst g hg (covariant g c u)).comp (raiseFirst g hg (covariant g c u)) =
      raiseFirst g hg (covariant g c u) := by
  ext v
  simp only [LinearMap.comp_apply, raised_eq_ordered g hg hs]
  exact restProjector_idempotent g c u v hc hu

variable {ι : Type i}

theorem raised_components [DecidableEq ι] (b : Basis ι ℝ V) (g : LinearMap.BilinForm ℝ V)
    (hg : Function.Injective g) (hs : ∀ x y : V, g x y = g y x)
    (c : ℝ) (u : V) (i j : ι) :
    b.repr (raiseFirst g hg (covariant g c u) (b j)) i =
      (if j = i then 1 else 0) + (g u (b j) / c ^ 2) * b.repr u i := by
  rw [raised_eq_ordered g hg hs]
  simp only [restProjector, map_add, map_smul, Finsupp.add_apply, Finsupp.smul_apply,
    Basis.repr_self_apply, smul_eq_mul]

theorem raised_components_inverse_metric [Fintype ι] (b : Basis ι ℝ V)
    (g : LinearMap.BilinForm ℝ V) (hg : Function.Injective g)
    (h : LinearMap.BilinForm ℝ V) (i j : ι) :
    b.repr (raiseFirst g hg h (b j)) i =
      ∑ k, b.repr ((metricDual g hg).symm (b.coord k)) i * h (b k) (b j) := by
  classical
  have coordinates : (∑ k, h (b k) (b j) • b.coord k) = h.flip (b j) := by
    ext x
    simp only [LinearMap.sum_apply, LinearMap.smul_apply, smul_eq_mul,
      Basis.coord_apply]
    calc
      (∑ k, h (b k) (b j) * b.repr x k) = ∑ k, h.flip (b j) (b.repr x k • b k) := by
        apply Finset.sum_congr rfl
        intro k _
        simp [mul_comm]
      _ = h.flip (b j) (∑ k, b.repr x k • b k) := (map_sum _ _ _).symm
      _ = h x (b j) := by rw [b.sum_repr]; rfl
  change b.coord i ((metricDual g hg).symm (h.flip (b j))) = _
  rw [← coordinates]
  simp only [map_sum, map_smul, smul_eq_mul]
  apply Finset.sum_congr rfl
  intro k _
  rw [Basis.coord_apply, mul_comm]

end AEtherFlow.GRBenchmark.RestProjectorTensor
