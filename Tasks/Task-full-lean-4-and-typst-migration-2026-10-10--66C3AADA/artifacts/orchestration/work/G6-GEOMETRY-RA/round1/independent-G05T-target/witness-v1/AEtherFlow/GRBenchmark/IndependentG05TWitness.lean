import AEtherFlow.GRBenchmark.RestProjectorTensor
import AEtherFlow.GRBenchmark.RestSpaceSignature
import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.LinearAlgebra.Dual.Basis

/-! Admissible Lorentzian model and ordered finite-basis correspondence for G05T. -/
namespace AEtherFlow.GRBenchmark.IndependentG05TWitness

open RestProjectorTensor LorentzSignature
open scoped BigOperators

noncomputable def spatialUnit (i : Fin 3) : Space :=
  WithLp.toLp 2 (fun j : Fin 3 => if j = i then (1 : ℝ) else 0)

theorem etaLowerInjective : Function.Injective eta := by
  intro x y h
  have evaluated (z : Frame) : eta x z = eta y z :=
    congrArg (fun covector : Frame →ₗ[ℝ] ℝ => covector z) h
  apply Prod.ext
  · have htime := evaluated (1, 0)
    simpa [eta_apply, spatialPair] using htime
  · ext i
    have hspace := evaluated (0, spatialUnit i)
    fin_cases i <;> simpa [eta_apply, spatialPair, spatialUnit] using hspace

noncomputable def etaLower : Frame ≃ₗ[ℝ] (Frame →ₗ[ℝ] ℝ) :=
  eta.linearEquivOfInjective etaLowerInjective Subspace.dual_finrank_eq.symm

theorem etaLower_apply (a b : Frame) : etaLower b a = eta a b := by
  change eta b a = eta a b
  exact eta_symmetric b a

theorem admissible_and_nonzero_image :
    (0 : ℝ) < 1 ∧
    eta (resting 1) (resting 1) = -((1 : ℝ) ^ 2) ∧
    Future eta standardSignature (resting 1) ∧
    (∀ x y : Frame, etaLower y x = eta x y) ∧
    eta (0, spatialUnit 0) (0, spatialUnit 0) = 1 ∧
    ((0, spatialUnit 0) : Frame) ≠ 0 ∧
    mixed eta 1 (resting 1) (2, spatialUnit 0) = (0, spatialUnit 0) ∧
    etaLower.symm ((covariant eta 1 (resting 1)).flip (2, spatialUnit 0)) =
      (0, spatialUnit 0) := by
  have nonzero : ((0, spatialUnit 0) : Frame) ≠ 0 := by
    intro h
    have hfirst := congrArg (fun x : Frame => x.2 (0 : Fin 3)) h
    norm_num [spatialUnit] at hfirst
  have projected : mixed eta 1 (resting 1) (2, spatialUnit 0) = (0, spatialUnit 0) := by
    have pair : eta (resting 1) (2, spatialUnit 0) = -2 := by
      norm_num [eta_apply, spatialPair, resting]
    rw [mixed_apply, restProjector, pair]
    apply Prod.ext
    · change (2 : ℝ) + (-2 / (1 : ℝ) ^ 2) * 1 = 0
      norm_num
    · change spatialUnit 0 + (-2 / (1 : ℝ) ^ 2) • (0 : Space) = spatialUnit 0
      simp
  refine ⟨by norm_num, resting_normalized 1, resting_future 1 (by norm_num),
    etaLower_apply, ?_, nonzero, projected, ?_⟩
  · norm_num [eta_apply, spatialPair, spatialUnit]
  · rw [raise_first eta 1 (resting 1) (2, spatialUnit 0) etaLower etaLower_apply eta_symmetric]
    exact projected

universe v i
variable {V : Type v} [AddCommGroup V] [Module ℝ V]

/-- The coefficients of the inverse dual map raise the first covariant index. -/
theorem inverse_metric_components {I : Type i} [Fintype I] (b : Module.Basis I ℝ V)
    (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u : V)
    (flat : V ≃ₗ[ℝ] (V →ₗ[ℝ] ℝ))
    (metric_dual : ∀ a z : V, flat z a = g a z)
    (symmetric : ∀ a z : V, g a z = g z a) (i j : I) :
    b.repr (mixed g c u (b j)) i =
      ∑ k, b.repr (flat.symm (b.coord k)) i * covariant g c u (b k) (b j) := by
  classical
  have coordinates : (∑ k, covariant g c u (b k) (b j) • b.coord k) =
      (covariant g c u).flip (b j) := by
    ext x
    simp only [LinearMap.sum_apply, LinearMap.smul_apply, smul_eq_mul, Module.Basis.coord_apply]
    calc
      (∑ k, covariant g c u (b k) (b j) * b.repr x k) =
          ∑ k, (covariant g c u).flip (b j) (b.repr x k • b k) := by
        apply Finset.sum_congr rfl
        intro k _
        simp [mul_comm]
      _ = (covariant g c u).flip (b j) (∑ k, b.repr x k • b k) := (map_sum _ _ _).symm
      _ = covariant g c u x (b j) := by rw [b.sum_repr]; rfl
  rw [← raise_first g c u (b j) flat metric_dual symmetric, ← coordinates]
  change b.coord i (flat.symm (∑ k, covariant g c u (b k) (b j) • b.coord k)) = _
  simp only [map_sum, map_smul, smul_eq_mul]
  apply Finset.sum_congr rfl
  intro k _
  rw [Module.Basis.coord_apply, mul_comm]

/-- Lowering the inverse-coordinate column recovers the corresponding dual basis covector. -/
theorem inverse_metric_column {I : Type i} [Fintype I] (b : Module.Basis I ℝ V)
    (g : LinearMap.BilinForm ℝ V) (flat : V ≃ₗ[ℝ] (V →ₗ[ℝ] ℝ))
    (metric_dual : ∀ a z : V, flat z a = g a z) (a k : I) :
    (∑ i, g (b a) (b i) * b.repr (flat.symm (b.coord k)) i) = b.coord k (b a) := by
  classical
  calc
    _ = ∑ i, g (b a) (b.repr (flat.symm (b.coord k)) i • b i) := by
      apply Finset.sum_congr rfl
      intro i _
      simp [mul_comm]
    _ = g (b a) (∑ i, b.repr (flat.symm (b.coord k)) i • b i) := (map_sum _ _ _).symm
    _ = g (b a) (flat.symm (b.coord k)) := by rw [b.sum_repr]
    _ = b.coord k (b a) := by rw [← metric_dual, LinearEquiv.apply_symm_apply]

end AEtherFlow.GRBenchmark.IndependentG05TWitness
