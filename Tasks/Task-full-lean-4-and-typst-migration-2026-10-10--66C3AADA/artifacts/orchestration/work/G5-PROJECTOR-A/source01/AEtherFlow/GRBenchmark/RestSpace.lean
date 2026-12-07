import AEtherFlow.GRBenchmark.RestProjectorModel
import Mathlib.Data.Fin.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-!
Exact local algebra for the separately adopted GR benchmark. The two target
signatures retain the independently frozen hypotheses. The concrete real-line
example below establishes consistency of those algebraic hypotheses only;
it is not a four-dimensional spacetime model or a source-to-GR construction.
-/

namespace AEtherFlow.GRBenchmark

universe v

variable {V : Type v} [AddCommGroup V] [Module ℝ V]

theorem restProjector_orthogonal (g : LinearMap.BilinForm ℝ V)
    (c : ℝ) (u v : V) (hc : 0 < c) (hu : g u u = -(c ^ 2)) :
    g u (restProjector g c u v) = 0 := by
  unfold restProjector
  rw [map_add, map_smul]
  simp only [smul_eq_mul, hu]
  rw [mul_neg, div_mul_cancel₀ _ (pow_ne_zero 2 (ne_of_gt hc)), add_neg_cancel]

theorem restProjector_idempotent (g : LinearMap.BilinForm ℝ V)
    (c : ℝ) (u v : V) (hc : 0 < c) (hu : g u u = -(c ^ 2)) :
    restProjector g c u (restProjector g c u v) = restProjector g c u v := by
  change restProjector g c u v +
    (g u (restProjector g c u v) / c ^ 2) • u = restProjector g c u v
  rw [restProjector_orthogonal g c u v hc hu]
  simp

/-- A concrete bilinear form on the real line, for algebraic nonvacuity. -/
noncomputable def projectorWitnessForm : LinearMap.BilinForm ℝ ℝ :=
  LinearMap.mk₂ ℝ (fun x y : ℝ => -(x * y))
    (by intro x y z; simp only [add_mul, neg_add])
    (by intro a x y; simp only [smul_eq_mul, mul_assoc, mul_neg])
    (by intro x y z; simp only [mul_add, neg_add])
    (by intro a x y; simp only [smul_eq_mul, mul_assoc, mul_left_comm, mul_neg])

theorem projectorWitness_hypotheses :
    (0 : ℝ) < 1 ∧ projectorWitnessForm 1 1 = -((1 : ℝ) ^ 2) := by
  constructor
  · exact zero_lt_one
  · change -((1 : ℝ) * 1) = -((1 : ℝ) ^ 2)
    simp

theorem projectorWitness_exists :
    ∃ (g : LinearMap.BilinForm ℝ ℝ) (c u : ℝ), 0 < c ∧ g u u = -(c ^ 2) := by
  exact ⟨projectorWitnessForm, 1, 1, projectorWitness_hypotheses⟩

end AEtherFlow.GRBenchmark
