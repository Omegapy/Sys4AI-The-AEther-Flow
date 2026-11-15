import AEtherFlow.GRBenchmark.RestProjectorModel
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace AEtherFlow.GRBenchmark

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

end AEtherFlow.GRBenchmark
