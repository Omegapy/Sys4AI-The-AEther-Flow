import AEtherFlow.GRBenchmark.Causality
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Relative velocity for two normalized future tangents in one fiber. -/

namespace AEtherFlow.GRBenchmark.RelativeVelocity

variable {V : Type*} [AddCommGroup V] [Module ℝ V]

noncomputable def lorentzFactor (g : LinearMap.BilinForm ℝ V) (c : ℝ)
    (u w : V) : ℝ := -g u w / c ^ 2

noncomputable def velocityInFrame (u w : V) (γ : ℝ) : V :=
  γ⁻¹ • w - u

theorem factor_positive (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u w : V)
    (hc : 0 < c) (hf : g u w < 0) :
    0 < lorentzFactor g c u w := by
  exact div_pos (neg_pos.mpr hf) (pow_pos hc _)

theorem factor_pairing (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u w : V)
    (hc : 0 < c) : g u w = -(lorentzFactor g c u w * c ^ 2) := by
  unfold lorentzFactor
  rw [div_mul_cancel₀ _ (pow_ne_zero _ (ne_of_gt hc)), neg_neg]

theorem relative_split (u w : V) (γ : ℝ) (hγ : γ ≠ 0) :
    w = γ • (u + velocityInFrame u w γ) := by
  rw [velocityInFrame, add_comm u, sub_add_cancel, smul_smul, mul_inv_cancel₀ hγ, one_smul]

theorem relative_orthogonal (g : LinearMap.BilinForm ℝ V) (c γ : ℝ) (u w : V)
    (hγ : γ ≠ 0) (hu : g u u = -(c ^ 2)) (huw : g u w = -(γ * c ^ 2)) :
    g u (velocityInFrame u w γ) = 0 := by
  simp only [velocityInFrame, map_sub, map_smul, smul_eq_mul, hu, huw]
  field_simp [hγ] <;> ring

theorem relative_norm_square (g : LinearMap.BilinForm ℝ V) (c γ : ℝ) (u w : V)
    (hγ : γ ≠ 0) (hu : g u u = -(c ^ 2)) (hw : g w w = -(c ^ 2))
    (huw : g u w = -(γ * c ^ 2)) (hwu : g w u = g u w) :
    g (velocityInFrame u w γ) (velocityInFrame u w γ) =
      c ^ 2 * (1 - (γ⁻¹) ^ 2) := by
  simp only [velocityInFrame, map_sub, map_smul, LinearMap.sub_apply, LinearMap.smul_apply,
    smul_eq_mul, hwu, huw, hu, hw]
  field_simp [hγ] <;> ring

theorem positive_gamma_branch (c γ s : ℝ) (hc : 0 < c) (hγ : 0 < γ)
    (hs : s = c ^ 2 * (1 - (γ⁻¹) ^ 2)) :
    s < c ^ 2 ∧ γ = (Real.sqrt (1 - s / c ^ 2))⁻¹ := by
  have hq : 1 - s / c ^ 2 = (γ⁻¹) ^ 2 := by
    rw [hs]
    field_simp [ne_of_gt hc] <;> ring
  constructor
  · rw [hs]
    calc
      c ^ 2 * (1 - (γ⁻¹) ^ 2) < c ^ 2 * 1 := by
        apply mul_lt_mul_of_pos_left _ (pow_pos hc _)
        linarith [pow_pos (inv_pos.mpr hγ) 2]
      _ = c ^ 2 := mul_one _
  · rw [hq, Real.sqrt_sq_eq_abs, abs_of_pos (inv_pos.mpr hγ), inv_inv]

section GeometricRelativeVelocity

open scoped Manifold ContDiff
open Spacetime LorentzSignature

variable (M : Type*) [TopologicalSpace M] [ChartedSpace Model4 M]
  [T2Space M] [SecondCountableTopology M] [IsManifold (𝓡 4) ∞ M]

/-- The local boost, including the zero-relative-velocity case, follows in the
same tangent fiber from future orientation and normalized timelike tangents. -/
theorem same_fiber_relative_velocity {k l : ℕ∞ω} (geometry : LorentzGeometry M k l)
    (x : M) (c : ℝ) (hc : 0 < c) (u w : Tangent4 M x)
    (fu : FutureTimelike M geometry x u) (fw : FutureTimelike M geometry x w)
    (hu : geometry.metric x u u = -(c ^ 2)) (hw : geometry.metric x w w = -(c ^ 2)) :
    let g := geometry.metric x
    let γ := lorentzFactor g c u w
    let v := velocityInFrame u w γ
    0 < γ ∧ g u v = 0 ∧ w = γ • (u + v) ∧
      0 ≤ g v v ∧ g v v < c ^ 2 ∧ γ = (Real.sqrt (1 - g v v / c ^ 2))⁻¹ := by
  let g := geometry.metric x
  let γ := lorentzFactor g c u w
  let v := velocityInFrame u w γ
  change 0 < γ ∧ g u v = 0 ∧ w = γ • (u + v) ∧
    0 ≤ g v v ∧ g v v < c ^ 2 ∧ γ = (Real.sqrt (1 - g v v / c ^ 2))⁻¹
  have hγ : 0 < γ := factor_positive g c u w hc (Causality.future_pairing_negative M geometry x u w fu fw)
  have hp : g u w = -(γ * c ^ 2) := factor_pairing g c u w hc
  have hv : g u v = 0 := relative_orthogonal g c γ u w (ne_of_gt hγ) hu hp
  have hn : g v v = c ^ 2 * (1 - (γ⁻¹) ^ 2) :=
    relative_norm_square g c γ u w (ne_of_gt hγ) hu hw hp (geometry.symmetric x w u)
  have hnonnegative : 0 ≤ g v v := by
    by_cases hz : v = 0
    · simp [hz]
    · obtain ⟨sig, _⟩ := geometry.signatureInCompatibleFrame x
      exact (signature_rest_positive g sig u v fu.1 hv hz).le
  exact ⟨hγ, hv, relative_split u w γ (ne_of_gt hγ), hnonnegative,
    positive_gamma_branch c γ (g v v) hc hγ hn⟩

end GeometricRelativeVelocity

end AEtherFlow.GRBenchmark.RelativeVelocity
