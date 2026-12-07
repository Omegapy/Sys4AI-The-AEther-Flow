import Mathlib.Topology.Algebra.Support

namespace AEtherFlow.GRBenchmark.BoundaryVariation

open Filter Set Topology

/-- A variation whose closed support stays away from a boundary point
vanishes on a neighborhood of that point. A finite-boundary action with
variations that reach the boundary requires its own boundary analysis. -/
theorem zero_near_boundary {X E : Type*} [TopologicalSpace X] [Zero E]
    (variation : X → E) (x : X) (hx : x ∉ tsupport variation) :
    variation =ᶠ[𝓝 x] (fun _ => 0) := by
  have neighborhood : (tsupport variation)ᶜ ∈ 𝓝 x :=
    (isClosed_tsupport variation).isOpen_compl.mem_nhds hx
  filter_upwards [neighborhood] with y hy
  by_contra nonzero
  exact hy (subset_tsupport variation (show y ∈ Function.support variation from nonzero))

end AEtherFlow.GRBenchmark.BoundaryVariation
