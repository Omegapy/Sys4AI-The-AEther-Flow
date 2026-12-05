import AEtherFlow.GRBenchmark.RestSpace

/-! Candidate additions in a separate home. The accepted ordered projector and
its two identities are imported unchanged. Range and splitting use only the
ordered bilinear assumptions. Lorentzian signature, trace, finite dimension,
positive rest geometry, and future-cone geometry are separate obligations.
-/
namespace FoundationsA.RestAlgebra
open AEtherFlow.GRBenchmark
universe v
variable {V : Type v} [AddCommGroup V] [Module ℝ V]

theorem fixed_of_orthogonal (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u x : V)
    (hx : g u x = 0) : restProjector g c u x = x := by
  simp [restProjector, hx]

theorem range_eq_orthogonal (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u : V)
    (hc : 0 < c) (hu : g u u = -(c ^ 2)) :
    Set.range (restProjector g c u) = {x | g u x = 0} := by
  ext x
  constructor
  · rintro ⟨y, rfl⟩
    exact restProjector_orthogonal g c u y hc hu
  · intro hx
    exact ⟨x, fixed_of_orthogonal g c u x hx⟩

theorem split (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u x : V) :
    (-(g u x / c ^ 2)) • u + restProjector g c u x = x := by
  simp only [restProjector, neg_smul]
  rw [add_left_comm, neg_add_cancel, add_zero]

theorem normalized_pairing_ne_zero (g : LinearMap.BilinForm ℝ V)
    (c : ℝ) (u : V) (hc : 0 < c) (hu : g u u = -(c ^ 2)) : g u u ≠ 0 := by
  rw [hu]
  exact neg_ne_zero.mpr (pow_ne_zero 2 (ne_of_gt hc))

theorem split_unique (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u x y : V)
    (a b : ℝ) (hc : 0 < c) (hu : g u u = -(c ^ 2))
    (hx : g u x = 0) (hy : g u y = 0) (h : a • u + x = b • u + y) :
    a = b ∧ x = y := by
  have hab : a * g u u = b * g u u := by
    simpa only [map_add, map_smul, smul_eq_mul, hx, hy, add_zero]
      using congrArg (g u) h
  have eqab : a = b := mul_right_cancel₀ (normalized_pairing_ne_zero g c u hc hu) hab
  refine ⟨eqab, ?_⟩
  subst b
  exact add_left_cancel h

noncomputable def gamma (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u w : V) : ℝ :=
  -(g u w) / c ^ 2

/-- The negative pairing is an explicit premise here; its Lorentzian future-cone
justification is not hidden inside this algebraic theorem. -/
theorem gamma_pos (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u w : V)
    (hc : 0 < c) (huw : g u w < 0) : 0 < gamma g c u w := by
  exact div_pos (neg_pos.mpr huw) (pow_pos hc 2)

noncomputable def relativeVelocity (g : LinearMap.BilinForm ℝ V)
    (c : ℝ) (u w : V) : V := (gamma g c u w)⁻¹ • w - u

theorem relative_decomposition (g : LinearMap.BilinForm ℝ V)
    (c : ℝ) (u w : V) (hc : 0 < c) (huw : g u w < 0) :
    w = gamma g c u w • (u + relativeVelocity g c u w) := by
  have hn : gamma g c u w ≠ 0 := ne_of_gt (gamma_pos g c u w hc huw)
  simp only [relativeVelocity]
  rw [← add_sub_assoc, add_sub_cancel_left, smul_smul, mul_inv_cancel₀ hn, one_smul]

theorem relative_orthogonal (g : LinearMap.BilinForm ℝ V)
    (c : ℝ) (u w : V) (hc : 0 < c) (hu : g u u = -(c ^ 2))
    (huw : g u w < 0) : g u (relativeVelocity g c u w) = 0 := by
  simp only [relativeVelocity, map_sub, map_smul, smul_eq_mul, gamma, hu]
  field_simp [ne_of_gt hc, ne_of_lt huw]
  <;> ring

/-- Both velocity normalizations and symmetry are explicit. This identity alone
claims neither positive rest geometry nor a source-recovery result. -/
theorem relative_norm_identity (g : LinearMap.BilinForm ℝ V)
    (c : ℝ) (u w v : V) (Γ : ℝ)
    (hu : g u u = -(c ^ 2)) (hw : g w w = -(c ^ 2))
    (huv : g u v = 0) (hvu : g v u = 0) (hdec : w = Γ • (u + v)) :
    Γ ^ 2 * (c ^ 2 - g v v) = c ^ 2 := by
  have expand : g w w = Γ ^ 2 * (-(c ^ 2) + g v v) := by
    rw [hdec]
    simp only [map_smul, LinearMap.smul_apply, map_add, LinearMap.add_apply,
      smul_eq_mul, hu, huv, hvu]
    ring
  calc
    Γ ^ 2 * (c ^ 2 - g v v) = -(Γ ^ 2 * (-(c ^ 2) + g v v)) := by ring
    _ = c ^ 2 := by rw [← expand, hw]; ring

end FoundationsA.RestAlgebra
