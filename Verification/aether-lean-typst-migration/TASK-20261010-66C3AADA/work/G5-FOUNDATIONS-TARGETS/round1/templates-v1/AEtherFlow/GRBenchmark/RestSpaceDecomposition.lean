import AEtherFlow.GRBenchmark.RestSpace

/-! Independent unaccepted statement carriers extending the protected ordered
projector. No symmetry, nondegeneracy, dimension, geometry or source law is
added. No theorem body here may supply operative proof or model support. -/
namespace AEtherFlow.GRBenchmark.RestDecomposition
open AEtherFlow.GRBenchmark
universe v
variable {V : Type v} [AddCommGroup V] [Module ℝ V]

theorem decomposition (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u x : V) :
    x = (-(g u x / c ^ 2)) • u + restProjector g c u x := by sorry

theorem unique_decomposition (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u : V)
    (hc : 0 < c) (hu : g u u = -(c ^ 2))
    (a b : ℝ) (s t : V) (hs : g u s = 0) (ht : g u t = 0)
    (heq : a • u + s = b • u + t) : a = b ∧ s = t := by sorry

theorem projected_fixed_of_orthogonal (g : LinearMap.BilinForm ℝ V)
    (c : ℝ) (u x : V) (hx : g u x = 0) : restProjector g c u x = x := by sorry

theorem image_iff_orthogonal (g : LinearMap.BilinForm ℝ V)
    (c : ℝ) (u x : V) (hc : 0 < c) (hu : g u u = -(c ^ 2)) :
    (∃ y, restProjector g c u y = x) ↔ g u x = 0 := by sorry

end AEtherFlow.GRBenchmark.RestDecomposition
