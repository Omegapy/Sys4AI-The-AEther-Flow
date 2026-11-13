import AEtherFlow.GRBenchmark.RestProjectorTensor

namespace AEtherFlow.GRBenchmark.Kinematics

open RestProjectorTensor
universe v
variable {V : Type v} [AddCommGroup V] [Module ℝ V]

/-- D is the covariant velocity derivative in the adopted tangent space.
Its first slot is the differentiation direction. -/
def acceleration (D : LinearMap.BilinForm ℝ V) (u : V) : V →ₗ[ℝ] ℝ := D u

noncomputable def velocityGradient (g D : LinearMap.BilinForm ℝ V) (c : ℝ)
    (u x y : V) : ℝ :=
  D (mixed g c u x) (mixed g c u y)

noncomputable def shear (g D : LinearMap.BilinForm ℝ V) (c theta : ℝ)
    (u x y : V) : ℝ :=
  (velocityGradient g D c u x y + velocityGradient g D c u y x) / 2 -
    (theta / 3) * covariant g c u x y

noncomputable def vorticity (g D : LinearMap.BilinForm ℝ V) (c : ℝ)
    (u x y : V) : ℝ :=
  (velocityGradient g D c u x y - velocityGradient g D c u y x) / 2

/-- The normalized tangent velocity is killed by the fixed mixed map. -/
theorem mixed_observer (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u : V)
    (hc : 0 < c) (normalized : g u u = -(c ^ 2)) :
    mixed g c u u = 0 := by
  rw [mixed_apply, restProjector, normalized]
  have quotient : -(c ^ 2) / c ^ 2 = (-1 : ℝ) := by
    field_simp [ne_of_gt hc]
  rw [quotient, neg_one_smul, add_neg_cancel]

theorem orthogonal_kinematics (g D : LinearMap.BilinForm ℝ V) (c theta : ℝ)
    (u x : V) (hc : 0 < c) (normalized : g u u = -(c ^ 2))
    (symmetric : ∀ a b : V, g a b = g b a)
    (constantNormDerivative : ∀ a, D a u = 0) :
    acceleration D u u = 0 ∧ shear g D c theta u x u = 0 ∧ vorticity g D c u x u = 0 := by
  have hP := mixed_observer g c u hc normalized
  have hC := covariant_contract g c u x hc normalized symmetric
  simp [acceleration, shear, vorticity, velocityGradient, hP, hC, constantNormDerivative]

/-- Pointwise velocity-gradient decomposition with the ordered acceleration
term. Constant norm and metric compatibility supply the right-slot premise. -/
theorem derivative_split (g D : LinearMap.BilinForm ℝ V) (c theta : ℝ)
    (u x y : V) (constantNormDerivative : ∀ a, D a u = 0) :
    D x y = (theta / 3) * covariant g c u x y + shear g D c theta u x y +
      vorticity g D c u x y - (g u x / c ^ 2) * acceleration D u y := by
  have split : velocityGradient g D c u x y = D x y + (g u x / c ^ 2) * D u y := by
    simp only [velocityGradient, mixed_apply, restProjector, map_add, map_smul,
      LinearMap.add_apply, LinearMap.smul_apply, smul_eq_mul, constantNormDerivative,
      mul_zero, add_zero]
  simp only [shear, vorticity, acceleration]
  rw [split]
  ring

end AEtherFlow.GRBenchmark.Kinematics
