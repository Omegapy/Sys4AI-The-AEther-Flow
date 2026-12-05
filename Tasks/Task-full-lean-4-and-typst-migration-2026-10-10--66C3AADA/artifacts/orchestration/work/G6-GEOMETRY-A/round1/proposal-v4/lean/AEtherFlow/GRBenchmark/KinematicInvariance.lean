import AEtherFlow.GRBenchmark.RestSpaceDimension

/-! Transport at one tangent space. Chart and connection naturality remain
    necessary to apply these identities to the full kinematic fields. -/

namespace AEtherFlow.GRBenchmark.GeometryKinematicInvariance

variable {V W : Type*} [AddCommGroup V] [Module ℝ V] [AddCommGroup W] [Module ℝ W]

theorem ordered_projector_natural (e : V ≃ₗ[ℝ] W)
    (g : LinearMap.BilinForm ℝ V) (g' : LinearMap.BilinForm ℝ W)
    (transport : ∀ x y, g' (e x) (e y) = g x y) (c : ℝ) (u v : V) :
    e (restProjector g c u v) = restProjector g' c (e u) (e v) := by
  simp only [restProjector, map_add, map_smul, transport]

theorem mixed_trace_natural (e : V ≃ₗ[ℝ] W) (A : V →ₗ[ℝ] V) :
    LinearMap.trace ℝ W (e.conj A) = LinearMap.trace ℝ V A :=
  LinearMap.trace_conj' A e

end AEtherFlow.GRBenchmark.GeometryKinematicInvariance
