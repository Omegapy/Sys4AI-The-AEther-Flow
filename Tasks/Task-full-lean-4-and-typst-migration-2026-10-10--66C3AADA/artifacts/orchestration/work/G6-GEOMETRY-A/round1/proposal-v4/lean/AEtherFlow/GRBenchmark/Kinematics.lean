import AEtherFlow.GRBenchmark.ProjectedDerivative

/-!
The following identities concern one real tangent space. The covariant gradient
is supplied as a bilinear form D. The premise D x u = 0 represents differentiation
of the normalization with a metric-compatible connection. The field and connection
construction and equality of the projected and full traces have separate obligations.
-/

namespace AEtherFlow.GRBenchmark.GeometryKinematics

open RestSpaceDimension GeometryProjectedDerivative

variable {V : Type*} [AddCommGroup V] [Module ℝ V]

/-- Project both free covariant indices of the gradient. -/
noncomputable def spatialGradient (g : LinearMap.BilinForm ℝ V) (c : ℝ)
    (u : V) (D : LinearMap.BilinForm ℝ V) : LinearMap.BilinForm ℝ V :=
  D.compl₁₂ (projection g c u) (projection g c u)

theorem spatial_gradient_annihilates_observer (g : LinearMap.BilinForm ℝ V)
    (c : ℝ) (u x : V) (hc : 0 < c) (hu : g u u = -(c ^ 2))
    (D : LinearMap.BilinForm ℝ V) :
    spatialGradient g c u D u x = 0 ∧ spatialGradient g c u D x u = 0 := by
  simp [spatialGradient, projection_observer g c u hc hu]

theorem acceleration_annihilates_observer (u : V) (D : LinearMap.BilinForm ℝ V)
    (normalized_gradient : ∀ x, D x u = 0) : D u u = 0 :=
  normalized_gradient u

theorem full_gradient (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u x y : V)
    (D : LinearMap.BilinForm ℝ V) (normalized_gradient : ∀ z, D z u = 0) :
    D x y = spatialGradient g c u D x y - g u x * D u y / c ^ 2 := by
  simp only [spatialGradient, LinearMap.compl₁₂_apply, projection_apply, restProjector,
    map_add, LinearMap.add_apply, map_smul, LinearMap.smul_apply, smul_eq_mul,
    normalized_gradient, mul_zero, add_zero]
  ring

noncomputable def shear (B h : LinearMap.BilinForm ℝ V) (theta : ℝ) :
    LinearMap.BilinForm ℝ V := (1 / 2 : ℝ) • (B + B.flip) - (theta / 3) • h

noncomputable def vorticity (B : LinearMap.BilinForm ℝ V) : LinearMap.BilinForm ℝ V :=
  (1 / 2 : ℝ) • (B - B.flip)

theorem shear_spatial (B h : LinearMap.BilinForm ℝ V) (theta : ℝ) (u x : V)
    (Bleft : B u x = 0) (Bright : B x u = 0) (hleft : h u x = 0) (hright : h x u = 0) :
    shear B h theta u x = 0 ∧ shear B h theta x u = 0 := by
  simp [shear, Bleft, Bright, hleft, hright]

theorem vorticity_spatial (B : LinearMap.BilinForm ℝ V) (u x : V)
    (Bleft : B u x = 0) (Bright : B x u = 0) :
    vorticity B u x = 0 ∧ vorticity B x u = 0 := by
  simp [vorticity, Bleft, Bright]

theorem full_split (g h : LinearMap.BilinForm ℝ V) (c theta : ℝ) (u x y : V)
    (D : LinearMap.BilinForm ℝ V) (normalized_gradient : ∀ z, D z u = 0) :
    D x y = (theta / 3) * h x y +
      shear (spatialGradient g c u D) h theta x y +
      vorticity (spatialGradient g c u D) x y - g u x * D u y / c ^ 2 := by
  calc
    D x y = spatialGradient g c u D x y - g u x * D u y / c ^ 2 :=
      full_gradient g c u x y D normalized_gradient
    _ = _ := by
      simp only [shear, vorticity, LinearMap.sub_apply, LinearMap.smul_apply,
        LinearMap.add_apply, LinearMap.flip_apply, smul_eq_mul]
      ring

theorem acceleration_term_sign (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u : V)
    (hc : 0 < c) (hu : g u u = -(c ^ 2)) (a : ℝ) :
    0 - g u u * a / c ^ 2 = a := by
  rw [hu]
  field_simp [ne_of_gt hc]
  <;> ring

end AEtherFlow.GRBenchmark.GeometryKinematics
