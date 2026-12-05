import AEtherFlow.GRBenchmark.RestProjectorModel
import Mathlib.LinearAlgebra.Pi
import Mathlib.Data.Fin.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity

/-!
Independent statement-only template for the adopted-GR local projector algebra.
The two explicit `sorry` bodies are unaccepted type carriers. They supply no
proof, model-existence evidence, source recovery, global foliation, or dimension
claim. This template must never be imported into the accepted root.
-/

namespace AEtherFlow.GRBenchmark

universe v

variable {V : Type v} [AddCommGroup V] [Module ℝ V]

theorem restProjector_orthogonal (g : LinearMap.BilinForm ℝ V)
    (c : ℝ) (u v : V) (hc : 0 < c) (hu : g u u = -(c ^ 2)) :
    g u (restProjector g c u v) = 0 := by
  sorry

theorem restProjector_idempotent (g : LinearMap.BilinForm ℝ V)
    (c : ℝ) (u v : V) (hc : 0 < c) (hu : g u u = -(c ^ 2)) :
    restProjector g c u (restProjector g c u v) = restProjector g c u v := by
  sorry

end AEtherFlow.GRBenchmark
