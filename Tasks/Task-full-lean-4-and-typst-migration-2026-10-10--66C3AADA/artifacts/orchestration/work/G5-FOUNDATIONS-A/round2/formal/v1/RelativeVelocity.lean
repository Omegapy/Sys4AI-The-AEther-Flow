import AEtherFlow.GRBenchmark.RestSpace
import LorentzAlgebra
import Mathlib.Analysis.Real.Sqrt

/-! Candidate additions in a separate home. The accepted ordered projector and
its two identities are imported unchanged. Range and splitting use only the
ordered bilinear assumptions. Trace and finite dimension remain separate modules. The additional theorems
below derive the future sign and positive root from an explicit Lorentz frame.
Smooth-field and tensor/index bridges remain separate obligations.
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

/-- Symmetry follows from the explicit diagonal signature presentation. -/
theorem lorentz_symmetric (g : LinearMap.BilinForm ℝ V)
    (F : FoundationsA.LorentzAlgebra.LorentzFrame g) (x y : V) : g x y = g y x := by
  rw [F.pairing x y,F.pairing y x]
  unfold FoundationsA.LorentzAlgebra.eta
  ring

theorem rest_norm_nonneg (g : LinearMap.BilinForm ℝ V)
    (F : FoundationsA.LorentzAlgebra.LorentzFrame g) (c : ℝ) (u v : V)
    (hc : 0<c) (hu : g u u = -(c^2)) (hv : g u v = 0) : 0≤g v v := by
  by_cases hz : v=0
  · simp [hz]
  · exact le_of_lt (FoundationsA.LorentzAlgebra.rest_positive g F c u v hc hu hv hz)

/-- The positive branch and speed bound use both the norm identity and positivity. -/
theorem positive_gamma_branch (c Γ q : ℝ) (hc : 0<c) (hΓ : 0<Γ) (hq : 0≤q)
    (h : Γ^2*(c^2-q)=c^2) :
    q<c^2 ∧ Real.sqrt q<c ∧ Γ=1/Real.sqrt (1-q/c^2) := by
  have hgap : 0<c^2-q :=
    (mul_pos_iff_of_pos_left (sq_pos_of_pos hΓ)).mp (by rw [h]; exact sq_pos_of_pos hc)
  have hq' : q<c^2 := sub_pos.mp hgap
  have hspeed : Real.sqrt q<c := by
    have hs := Real.sq_sqrt hq
    have hn := Real.sqrt_nonneg q
    nlinarith
  have hroot : 1-q/c^2=(Γ⁻¹)^2 := by
    field_simp [ne_of_gt hc,ne_of_gt hΓ]
    nlinarith [h]
  have hsqrt : Real.sqrt (1-q/c^2)=Γ⁻¹ := by
    rw [hroot,Real.sqrt_sq_eq_abs,abs_of_pos (inv_pos.mpr hΓ)]
  refine ⟨hq',hspeed,?_⟩
  rw [hsqrt]
  simp

/-- Full pointwise relative-velocity result for two future normalized velocities.
The frame is arbitrary; no observer alignment or field equation is assumed. -/
theorem relative_geometry (g : LinearMap.BilinForm ℝ V)
    (F : FoundationsA.LorentzAlgebra.LorentzFrame g) (c : ℝ) (u w : V)
    (hc : 0<c) (hu : g u u = -(c^2)) (hw : g w w = -(c^2))
    (hu0 : 0<F.coordinates u 0) (hw0 : 0<F.coordinates w 0) :
    let Γ := gamma g c u w
    let v := relativeVelocity g c u w
    0<Γ ∧ w=Γ • (u+v) ∧ g u v=0 ∧ 0≤g v v ∧
      Real.sqrt (g v v)<c ∧ Γ=1/Real.sqrt (1-g v v/c^2) := by
  have hut : g u u<0 := by rw [hu]; exact neg_neg_of_pos (sq_pos_of_pos hc)
  have hwt : g w w<0 := by rw [hw]; exact neg_neg_of_pos (sq_pos_of_pos hc)
  have hp := FoundationsA.LorentzAlgebra.future_pairing g F u w hut hwt hu0 hw0
  have hΓ := gamma_pos g c u w hc hp
  have hdec := relative_decomposition g c u w hc hp
  have huv := relative_orthogonal g c u w hc hu hp
  have hvu : g (relativeVelocity g c u w) u=0 :=
    (lorentz_symmetric g F _ _).trans huv
  have hq := rest_norm_nonneg g F c u _ hc hu huv
  have hnorm := relative_norm_identity g c u w _ _ hu hw huv hvu hdec
  have hbranch := positive_gamma_branch c _ _ hc hΓ hq hnorm
  exact ⟨hΓ,hdec,huv,hq,hbranch.2.1,hbranch.2.2⟩

/-- The induced rest quadratic form equals the metric norm on an orthogonal vector. -/
theorem spatial_norm_eq (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u v : V)
    (hv : g u v=0) : g v v+(g u v)^2/c^2=g v v := by simp [hv]

end FoundationsA.RestAlgebra
