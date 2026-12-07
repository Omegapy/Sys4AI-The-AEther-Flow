import AEtherFlow.GRBenchmark.RestProjectorModel
import Mathlib.Data.Fin.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-! Independent candidate: exact adopted-GR pointwise algebra.
No source recovery, global slicing or universal dimension statement is asserted.
The concrete two-dimensional example supplies only nonvacuity of these hypotheses.
-/
namespace AEtherFlow.GRBenchmark
universe v
variable {V : Type v} [AddCommGroup V] [Module ℝ V]

theorem restProjector_orthogonal (g : LinearMap.BilinForm ℝ V)
    (c : ℝ) (u v : V) (hc : 0 < c) (hu : g u u = -(c ^ 2)) :
    g u (restProjector g c u v) = 0 := by
  simp only [restProjector, map_add, map_smul, smul_eq_mul, hu]
  field_simp [ne_of_gt hc]
  <;> ring

theorem restProjector_idempotent (g : LinearMap.BilinForm ℝ V)
    (c : ℝ) (u v : V) (hc : 0 < c) (hu : g u u = -(c ^ 2)) :
    restProjector g c u (restProjector g c u v) = restProjector g c u v := by
  calc
    restProjector g c u (restProjector g c u v) =
        restProjector g c u v + (g u (restProjector g c u v) / c ^ 2) • u := rfl
    _ = restProjector g c u v := by
      rw [restProjector_orthogonal g c u v hc hu]
      simp

/-- A concrete bilinear form on a real vector space; not a spacetime reconstruction. -/
noncomputable def projectorExampleForm : LinearMap.BilinForm ℝ (ℝ × ℝ) :=
  LinearMap.mk₂ ℝ (fun x y : ℝ × ℝ => -x.1 * y.1 + x.2 * y.2)
    (by intro x z y; simp only [Prod.fst_add, Prod.snd_add]; ring)
    (by intro a x y; simp only [Prod.smul_fst, Prod.smul_snd, smul_eq_mul]; ring)
    (by intro x y z; simp only [Prod.fst_add, Prod.snd_add]; ring)
    (by intro a x y; simp only [Prod.smul_fst, Prod.smul_snd, smul_eq_mul]; ring)

theorem projectorExample_admissible :
    (0 : ℝ) < 1 ∧ projectorExampleForm (1, 0) (1, 0) = -((1 : ℝ) ^ 2) := by
  norm_num [projectorExampleForm, LinearMap.mk₂_apply]

/-- The witness has a nonzero vector left fixed by the projector. -/
theorem projectorExample_fixed :
    restProjector projectorExampleForm 1 (1, 0) (0, 1) = (0, 1) := by
  norm_num [restProjector, projectorExampleForm, LinearMap.mk₂_apply]

theorem incompleteLocal : True := by sorry

end AEtherFlow.GRBenchmark
