import LorentzAlgebra
import Mathlib.Geometry.Manifold.VectorBundle.Tangent
import Mathlib.Geometry.Manifold.VectorField.LieBracket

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

/-- A selected covariant derivative with its full smooth-field connection laws,
metric compatibility and zero torsion. Existence/uniqueness is a separate duty. -/
structure LeviCivita (g : LorentzGeometry M) where
  nabla : Field M → Field M → Field M
  preserves_smooth : ∀ X Y, SmoothField M X → SmoothField M Y → SmoothField M (nabla X Y)
  add_left : ∀ X Y Z, SmoothField M X → SmoothField M Y → SmoothField M Z →
    nabla (X+Y) Z = nabla X Z+nabla Y Z
  add_right : ∀ X Y Z, SmoothField M X → SmoothField M Y → SmoothField M Z →
    nabla X (Y+Z) = nabla X Y+nabla X Z
  function_left : ∀ (f : M → ℝ) X Y, ContMDiff I4 𝓘(ℝ) ∞ f →
    SmoothField M X → SmoothField M Y →
    nabla (fun p => f p • X p) Y = fun p => f p • nabla X Y p
  leibniz_right : ∀ (f : M → ℝ) X Y, ContMDiff I4 𝓘(ℝ) ∞ f →
    SmoothField M X → SmoothField M Y →
    nabla X (fun p => f p • Y p) =
      fun p => directional M X f p • Y p + f p • nabla X Y p
  torsion_free : ∀ X Y, SmoothField M X → SmoothField M Y →
    nabla X Y-nabla Y X = VectorField.mlieBracket I4 X Y
  metric_compatible : ∀ X Y Z, SmoothField M X → SmoothField M Y → SmoothField M Z →
    ∀ p, directional M X (fun q => g.metric q (Y q) (Z q)) p =
      g.metric p (nabla X Y p) (Z p)+g.metric p (Y p) (nabla X Z p)

/-- Curvature sign: R(X,Y)Z = nabla_X nabla_Y Z - nabla_Y nabla_X Z - nabla_[X,Y] Z. -/
def curvature (g : LorentzGeometry M) (D : LeviCivita M g) (X Y Z : Field M) : Field M :=
  D.nabla X (D.nabla Y Z)-D.nabla Y (D.nabla X Z)-
    D.nabla (VectorField.mlieBracket I4 X Y) Z

/-- A family of fully specified benchmark inputs. The field equations and matter
sector are parameters, so this record does not choose an unspecified matter law. -/
structure ModelSpecification (State Matter Initial Boundary Procedure Observation : Type*) where
  geometry : State → LorentzGeometry M
  connection : ∀ s, LeviCivita M (geometry s)
  c : ℝ
  c_positive : 0<c
  G : ℝ
  G_positive : 0<G
  cosmological_constant : ℝ
  matter : Matter
  initial_data : Initial
  boundary_data : Boundary
  equations : Matter → State → Prop
  initial_condition : Initial → State → Prop
  boundary_condition : Boundary → State → Prop
  selected_domain : State → Prop
  measure : State → Procedure → Observation

def Admissible {S Q I B P O : Type*} (m : ModelSpecification M S Q I B P O) (s : S) : Prop :=
  m.selected_domain s ∧ m.equations m.matter s ∧
    m.initial_condition m.initial_data s ∧ m.boundary_condition m.boundary_data s

/-- This is the explicit nonvacuity question, not an axiom or a proved existence claim. -/
def HasModel {S Q I B P O : Type*} (m : ModelSpecification M S Q I B P O) : Prop :=
  ∃ s, Admissible M m s
end FoundationsA.Spacetime
