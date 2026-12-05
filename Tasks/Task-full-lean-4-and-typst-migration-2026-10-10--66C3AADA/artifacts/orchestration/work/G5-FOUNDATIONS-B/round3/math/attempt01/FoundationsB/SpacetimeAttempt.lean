import FoundationsB.LorentzSignature
import Mathlib.Geometry.Manifold.Instances.Real
import Mathlib.Geometry.Manifold.VectorBundle.CovariantDerivative.Torsion

/-! Full curved-spacetime interface attempt. The geometric metric is indefinite;
no Riemannian metric instance is substituted. This file is not claimed elaborated
until the actual prepared connection interface and subsequent typechecking pass. -/
noncomputable section
open Bundle
open scoped Manifold ContDiff
namespace FoundationsB.SpacetimeAttempt
open FoundationsB.LorentzSignature
abbrev E := EuclideanSpace ℝ (Fin 4)
abbrev I := 𝓘(ℝ, E)
variable (M : Type*) [TopologicalSpace M] [ChartedSpace E M] [IsManifold I ∞ M]

structure Geometry where
  metric : ∀ p : M, LinearMap.BilinForm ℝ (TangentSpace I p)
  signature : ∀ p, Signature (metric p)
  metric_smooth : ∀ X Y : (p : M) → TangentSpace I p,
    ContMDiff I (I.prod 𝓘(ℝ, E)) ∞ (T% X) →
    ContMDiff I (I.prod 𝓘(ℝ, E)) ∞ (T% Y) →
    ContMDiff I (𝓘(ℝ, ℝ)) ∞ (fun p => metric p (X p) (Y p))
  orientation : (p : M) → TangentSpace I p
  orientation_smooth : ContMDiff I (I.prod 𝓘(ℝ, E)) ∞ (T% orientation)
  orientation_timelike : ∀ p, metric p (orientation p) (orientation p) < 0
  connection : CovariantDerivative I E (TangentSpace I : M → Type _)
  connection_smooth : CovariantDerivative.ContMDiffCovariantDerivative connection ∞
  torsion_free : ∀ p, connection.torsion p = 0
  metric_compatible : ∀ (X Y Z : (p : M) → TangentSpace I p) (p : M),
    MDifferentiableAt I (I.prod 𝓘(ℝ, E)) (T% Y) p →
    MDifferentiableAt I (I.prod 𝓘(ℝ, E)) (T% Z) p →
    (mfderiv I 𝓘(ℝ, ℝ) (fun q => metric q (Y q) (Z q)) p) (X p) =
      metric p (connection Y p (X p)) (Z p) +
      metric p (Y p) (connection Z p (X p))

structure ModelFamily (Matter Data Boundary Solution Measurement Observable : Type*) where
  geometry : Geometry M
  c : ℝ
  positive_c : 0 < c
  G : ℝ
  positive_G : 0 < G
  Lambda : ℝ
  matter : Matter
  initial_data : Data
  boundary_data : Boundary
  admissible : Set Solution
  evaluate : Solution → Measurement → Observable

/- The auxiliary orientation witnesses one cone; it is not a claimed preferred
physical congruence. Solution existence, field equations and exact matter dynamics
are separate obligations. In particular ModelFamily has no unproved nonemptiness
field that could silently supply a GR solution or a source reconstruction. -/
end FoundationsB.SpacetimeAttempt
