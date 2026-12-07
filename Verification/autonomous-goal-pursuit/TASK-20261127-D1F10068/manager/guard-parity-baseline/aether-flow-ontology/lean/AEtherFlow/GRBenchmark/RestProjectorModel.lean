import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.BilinearForm.Basic

/-!
# Observer rest-projector definition

This is local algebra for the separately adopted GR benchmark. It specifies no
source-to-GR reconstruction, global foliation, or dimension of the image.

The ambient object is a real vector space `V`; `g` is real bilinear. The intended
theorem hypotheses are `0 < c` and `g u u = -(c ^ 2)`. No symmetry,
nondegeneracy, finite dimension, connection, or spacetime field equation is used
as a hypothesis of these two algebraic targets. Physical units are represented
by the retained normalization convention, not by a dimensional type system.

An admissible example must instantiate the real vector space and bilinear form
and establish both hypotheses. Model existence remains unresolved in this
target-preparation handoff; this definition is not an existence proof.
-/

namespace AEtherFlow.GRBenchmark

universe v

variable {V : Type v} [AddCommGroup V] [Module ℝ V]

/-- The fixed projector expression `P(v) = v + (g(u,v) / c²) u`. -/
noncomputable def restProjector (g : LinearMap.BilinForm ℝ V)
    (c : ℝ) (u v : V) : V :=
  v + (g u v / c ^ 2) • u

end AEtherFlow.GRBenchmark
