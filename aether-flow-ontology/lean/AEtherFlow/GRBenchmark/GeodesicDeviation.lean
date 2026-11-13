import AEtherFlow.GRBenchmark.Curvature
import Mathlib.Algebra.Group.Basic

namespace AEtherFlow.GRBenchmark.GeodesicDeviation

/-- Along a geodesic, torsion-freeness with commuting directions identifies
the second derivative of the connecting vector with R(u,ξ)u. This order
equals -R(ξ,u)u under the stated curvature convention. -/
theorem ordered_identity {V : Type*} [AddGroup V] (n bracket : V → V → V)
    (u xi : V) (geodesic : n u u = 0) (commute : bracket u xi = 0)
    (torsionFreeAlong : n xi u = n u xi)
    (zeroVector : n xi 0 = 0) (zeroDirection : n 0 u = 0) :
    n u (n u xi) = Curvature.ordered n bracket u xi u := by
  simp only [Curvature.ordered, torsionFreeAlong, geodesic, commute,
    zeroVector, zeroDirection, sub_zero]

end AEtherFlow.GRBenchmark.GeodesicDeviation
