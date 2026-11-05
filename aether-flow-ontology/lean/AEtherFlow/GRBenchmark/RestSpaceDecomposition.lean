import AEtherFlow.GRBenchmark.RestSpace

/-! Integrated proofs extending the protected ordered projector, pending independent
review. No symmetry, nondegeneracy, dimension, geometry or source law is added. -/
namespace AEtherFlow.GRBenchmark.RestDecomposition
open AEtherFlow.GRBenchmark
universe v
variable {V : Type v} [AddCommGroup V] [Module ℝ V]

theorem decomposition (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u x : V) :
    x = (-(g u x / c ^ 2)) • u + restProjector g c u x := by
  simp [restProjector, neg_smul, add_comm, add_left_comm]

theorem unique_decomposition (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u : V)
    (hc : 0 < c) (hu : g u u = -(c ^ 2))
    (a b : ℝ) (s t : V) (hs : g u s = 0) (ht : g u t = 0)
    (heq : a • u + s = b • u + t) : a = b ∧ s = t := by
  have h := congrArg (g u) heq
  simp only [map_add, map_smul, smul_eq_mul, hu, hs, ht, add_zero] at h
  have hab : a = b := mul_right_cancel₀ (neg_ne_zero.mpr (pow_ne_zero 2 (ne_of_gt hc))) h
  constructor
  · exact hab
  · subst b
    exact add_left_cancel heq

theorem projected_fixed_of_orthogonal (g : LinearMap.BilinForm ℝ V)
    (c : ℝ) (u x : V) (hx : g u x = 0) : restProjector g c u x = x := by
  simp only [restProjector, hx, zero_div, zero_smul, add_zero]

theorem image_iff_orthogonal (g : LinearMap.BilinForm ℝ V)
    (c : ℝ) (u x : V) (hc : 0 < c) (hu : g u u = -(c ^ 2)) :
    (∃ y, restProjector g c u y = x) ↔ g u x = 0 := by
  constructor
  · rintro ⟨y, rfl⟩
    exact restProjector_orthogonal g c u y hc hu
  · intro hx
    exact ⟨x, projected_fixed_of_orthogonal g c u x hx⟩

end AEtherFlow.GRBenchmark.RestDecomposition
