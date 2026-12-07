import LorentzAlgebra
import Mathlib.Geometry.Manifold.VectorBundle.Tangent

/-! Candidate D01 model interface. The metric is indefinite, with index one,
on the actual tangent bundle of a smooth four-manifold. Smoothness is imposed
on its quadratic function on that bundle; symmetry supplied by LorentzFrame
allows polarization. An auxiliary smooth timelike field fixes time orientation,
not a physically preferred observer. Connection axioms are explicit benchmark
premises, not derived source laws or a proof of model existence. Matter laws,
solutions, initial/boundary data and measurements remain selected parameters.
No Einstein equation, healthy arbitrary matter, or global Cauchy surface follows.
-/
noncomputable section
open scoped Manifold ContDiff
namespace FoundationsA.Spacetime
open FoundationsA.LorentzAlgebra
abbrev I4 := 𝓘(ℝ, R4)
variable (M : Type*) [TopologicalSpace M] [ChartedSpace R4 M] [IsManifold I4 ∞ M]

abbrev Field := ∀ p : M, TangentSpace I4 p

def SmoothField (X : Field M) : Prop :=
  ContMDiff I4 I4.tangent ∞ (fun p => (⟨p,X p⟩ : TangentBundle I4 M))

/-- Lorentzian smooth metric and orientation, without a positive-definite substitution. -/
structure LorentzGeometry where
  hausdorff : T2Space M
  second_countable : SecondCountableTopology M
  metric : ∀ p : M, LinearMap.BilinForm ℝ (TangentSpace I4 p)
  signature : ∀ p, LorentzFrame (metric p)
  metric_smooth : ContMDiff I4.tangent 𝓘(ℝ) ∞
    (fun v : TangentBundle I4 M => metric v.1 v.2 v.2)
  orientation : Field M
  orientation_smooth : SmoothField M orientation
  orientation_timelike : ∀ p, metric p (orientation p) (orientation p)<0

def Future (g : LorentzGeometry M) (p : M) (v : TangentSpace I4 p) : Prop :=
  g.metric p v v<0 ∧ g.metric p (g.orientation p) v<0

def directional (X : Field M) (f : M → ℝ) (p : M) : ℝ :=
  mfderiv I4 𝓘(ℝ) f p (X p)

/- The complete connection and model/data interface attempt is retained in
Spacetime.lean. This isolated file addresses only the geometry and orientation
portion, so its compilation cannot discharge the Levi-Civita/model-existence duty. -/
end FoundationsA.Spacetime
