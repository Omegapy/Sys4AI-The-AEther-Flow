import FoundationsB.LorentzSignature
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.FieldSimp

noncomputable section
namespace FoundationsB.RelativeVelocity
open FoundationsB.LorentzSignature
universe v
variable {V : Type v} [AddCommGroup V] [Module ℝ V]

def gamma (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u w : V) : ℝ := -g u w / c ^ 2
def velocity (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u w : V) : V :=
  (gamma g c u w)⁻¹ • w - u

theorem gamma_positive (g : LinearMap.BilinForm ℝ V) (sig : Signature g)
    (c : ℝ) (hc : 0 < c) (u w : V) (fu : Future g sig u) (fw : Future g sig w) :
    0 < gamma g c u w :=
  div_pos (neg_pos.mpr (future_inner_negative g sig u w fu fw)) (sq_pos_of_pos hc)

theorem relative_decomposition (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u w : V)
    (hγ : 0 < gamma g c u w) : w = gamma g c u w • (u + velocity g c u w) := by
  simp [velocity, add_sub_cancel_left, smul_sub, smul_smul, ne_of_gt hγ]

theorem relative_orthogonal (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u w : V)
    (hc : 0 < c) (hu : g u u = -(c ^ 2)) (hγ : 0 < gamma g c u w) :
    g u (velocity g c u w) = 0 := by
  have hg : g u w = -gamma g c u w * c ^ 2 := by
    dsimp [gamma]
    field_simp [ne_of_gt hc]
  simp only [velocity, map_sub, map_smul, smul_eq_mul, hu, hg]
  field_simp [ne_of_gt hγ]
  <;> ring

theorem relative_norm_identity (g : LinearMap.BilinForm ℝ V) (sig : Signature g)
    (c : ℝ) (u w : V) (hc : 0 < c) (hu : g u u = -(c ^ 2))
    (hw : g w w = -(c ^ 2)) (hγ : 0 < gamma g c u w) :
    gamma g c u w ^ 2 * (c ^ 2 - g (velocity g c u w) (velocity g c u w)) = c ^ 2 := by
  have horth := relative_orthogonal g c u w hc hu hγ
  have hrev : g (velocity g c u w) u = 0 := by rw [symmetric g sig, horth]
  have he := congrArg (fun z => g z z) (relative_decomposition g c u w hγ)
  simp only [map_smul, map_add, LinearMap.smul_apply, LinearMap.add_apply,
    smul_eq_mul, hu, hw, horth, hrev] at he
  nlinarith

theorem speed_sq_lt (g : LinearMap.BilinForm ℝ V) (sig : Signature g)
    (c : ℝ) (u w : V) (hc : 0 < c) (hu : g u u = -(c ^ 2))
    (hw : g w w = -(c ^ 2)) (hγ : 0 < gamma g c u w) :
    g (velocity g c u w) (velocity g c u w) < c ^ 2 := by
  have h := relative_norm_identity g sig c u w hc hu hw hγ
  by_contra hn
  have hnon := mul_nonpos_of_nonneg_of_nonpos (sq_nonneg (gamma g c u w))
    (sub_nonpos.mpr (le_of_not_gt hn))
  nlinarith [sq_pos_of_pos hc]

theorem gamma_formula (g : LinearMap.BilinForm ℝ V) (sig : Signature g)
    (c : ℝ) (u w : V) (hc : 0 < c) (hu : g u u = -(c ^ 2))
    (hw : g w w = -(c ^ 2)) (hγ : 0 < gamma g c u w) :
    gamma g c u w = 1 / Real.sqrt (1 - g (velocity g c u w) (velocity g c u w) / c ^ 2) := by
  have h := relative_norm_identity g sig c u w hc hu hw hγ
  have hrad : 1 - g (velocity g c u w) (velocity g c u w) / c ^ 2 =
      ((gamma g c u w)⁻¹) ^ 2 := by
    field_simp [ne_of_gt hc, ne_of_gt hγ]
    nlinarith
  rw [hrad, Real.sqrt_sq (inv_nonneg.mpr (le_of_lt hγ))]
  simp

theorem relative_speed_bound (g : LinearMap.BilinForm ℝ V) (sig : Signature g)
    (c : ℝ) (u w : V) (hc : 0 < c) (hu : g u u = -(c ^ 2))
    (hw : g w w = -(c ^ 2)) (hγ : 0 < gamma g c u w) :
    Real.sqrt (g (velocity g c u w) (velocity g c u w)) < c := by
  exact (Real.sqrt_lt' hc).mpr (speed_sq_lt g sig c u w hc hu hw hγ)

end FoundationsB.RelativeVelocity
