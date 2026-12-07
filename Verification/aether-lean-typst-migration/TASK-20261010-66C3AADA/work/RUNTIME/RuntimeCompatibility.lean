/- Runtime compatibility probe only. This is not an accepted project proof. -/
import Mathlib.LinearAlgebra.BilinearForm.Basic
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace RuntimeCompatibility

noncomputable def projector {V : Type*} [AddCommGroup V] [Module ℝ V]
    (g : LinearMap.BilinForm ℝ V) (u : V) (c : ℝ) (v : V) : V :=
  v + (g u v / c ^ 2) • u

theorem orthogonal {V : Type*} [AddCommGroup V] [Module ℝ V]
    (g : LinearMap.BilinForm ℝ V) (u : V) (c : ℝ)
    (hc : 0 < c) (hn : g u u = -(c ^ 2)) (v : V) :
    g u (projector g u c v) = 0 := by
  unfold projector
  rw [g.add_right, g.smul_right, hn]
  field_simp
  ring

theorem idempotent {V : Type*} [AddCommGroup V] [Module ℝ V]
    (g : LinearMap.BilinForm ℝ V) (u : V) (c : ℝ)
    (hc : 0 < c) (hn : g u u = -(c ^ 2)) (v : V) :
    projector g u c (projector g u c v) = projector g u c v := by
  change projector g u c v + (g u (projector g u c v) / c ^ 2) • u = _
  rw [orthogonal g u c hc hn v]
  simp

noncomputable def modelMetric : LinearMap.BilinForm ℝ (Fin 4 → ℝ) where
  toFun x := {
    toFun := fun y => -(x 0 * y 0) + x 1 * y 1 + x 2 * y 2 + x 3 * y 3
    map_add' := by intros; simp; ring
    map_smul' := by intros; simp; ring }
  map_add' := by intros; ext; simp; ring
  map_smul' := by intros; ext; simp; ring

def modelObserver : Fin 4 → ℝ := fun i => if i = 0 then 1 else 0

theorem modelNormalization : modelMetric modelObserver modelObserver = -((1 : ℝ) ^ 2) := by
  norm_num [modelMetric, modelObserver]

#check modelMetric
#check modelNormalization
#check orthogonal
#check idempotent
#print axioms orthogonal
#print axioms idempotent
#print axioms modelNormalization
end RuntimeCompatibility
