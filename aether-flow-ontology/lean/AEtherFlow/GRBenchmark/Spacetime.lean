import AEtherFlow.GRBenchmark.RestSpaceSignature
import Mathlib.Analysis.Calculus.ContDiff.Comp
import Mathlib.Geometry.Manifold.Instances.Real
import Mathlib.Geometry.Manifold.VectorBundle.CovariantDerivative.Basic
import Mathlib.Geometry.Manifold.VectorField.LieBracket
import Mathlib.LinearAlgebra.BilinearForm.Basic

open scoped Manifold ContDiff RealInnerProductSpace
open Bundle

namespace AEtherFlow.GRBenchmark.Spacetime

abbrev Model4 := EuclideanSpace ℝ (Fin 4)

/-- In the standard flat coordinates, ordinary differentiation evaluates the
Fréchet derivative of the second field on the first. The open-set premise
identifies the derivative on the domain with the ambient derivative. -/
theorem flat_open_coordinate_regularity
    (k : ℕ∞ω) (X Y : Model4 → Model4) (s : Set Model4) (hs : IsOpen s)
    (hX : ContDiffOn ℝ k X s) (hY : ContDiffOn ℝ (k + 1) Y s) :
    ContDiffOn ℝ k (fun x => fderiv ℝ Y x (X x)) s := by
  have hD : ContDiffOn ℝ k (fderiv ℝ Y) s :=
    hY.fderiv_of_isOpen hs le_rfl
  exact hD.clm_apply hX

theorem flat_identity_directional_derivative (x u : Model4) :
    fderiv ℝ (id : Model4 → Model4) x u = u := by
  simp [fderiv_id]

section Benchmark

variable (M : Type*) [TopologicalSpace M] [ChartedSpace Model4 M]
  [T2Space M] [SecondCountableTopology M] [IsManifold (𝓡 4) ∞ M]

abbrev Tangent4 (x : M) := TangentSpace (𝓡 4) x

def tangentSection (X : (x : M) → Tangent4 M x) : M → TangentBundle (𝓡 4) M :=
  fun x => ⟨x, X x⟩

abbrev TangentSectionContMDiffOn (k : ℕ∞ω) (X : (x : M) → Tangent4 M x) (s : Set M) : Prop :=
  ContMDiffOn (𝓡 4) ((𝓡 4).prod (𝓡 4)) k (tangentSection M X) s

abbrev TangentSectionDifferentiableAt (X : (x : M) → Tangent4 M x) (x : M) : Prop :=
  MDifferentiableAt (𝓡 4) ((𝓡 4).prod (𝓡 4)) (tangentSection M X) x

/-- The structure is for an adopted spacetime. The metric is an indefinite
bilinear field. One time orientation may be represented by a timelike field;
choosing that field does not add dynamics or select a measuring observer. -/
structure LorentzGeometry (metricOrder connectionOrder : ℕ∞ω) where
  metric : (x : M) → LinearMap.BilinForm ℝ (Tangent4 M x)
  symmetric : ∀ x v w, metric x v w = metric x w v
  nondegenerate : ∀ x v, (∀ w, metric x v w = 0) → v = 0
  smoothPairings :
    ∀ (X Y : (x : M) → Tangent4 M x) (s : Set M),
      TangentSectionContMDiffOn M metricOrder X s → TangentSectionContMDiffOn M metricOrder Y s →
      ContMDiffOn (𝓡 4) (𝓘(ℝ)) metricOrder (fun x => metric x (X x) (Y x)) s
  orientation : (x : M) → Tangent4 M x
  orientationSmooth : TangentSectionContMDiffOn M metricOrder orientation Set.univ
  orientationTimelike : ∀ x, metric x (orientation x) (orientation x) < 0
  signatureInCompatibleFrame :
    ∀ x, ∃ frame : LorentzSignature.Signature (metric x),
      0 < (frame.frame (orientation x)).1
  connection : CovariantDerivative (𝓡 4) Model4 (Tangent4 M)
  /-- Ambient differentiation requires genuine regularity on an open domain.
  Within-set smoothness on a thin set alone gives no control of transverse
  derivatives. -/
  connectionSmooth :
    ∀ (X Y : (x : M) → Tangent4 M x) (s : Set M),
      IsOpen s →
      TangentSectionContMDiffOn M connectionOrder X s →
      TangentSectionContMDiffOn M (connectionOrder + 1) Y s →
      TangentSectionContMDiffOn M connectionOrder (fun x => connection Y x (X x)) s
  torsionFree :
    ∀ (X Y : (x : M) → Tangent4 M x) (x : M),
      TangentSectionDifferentiableAt M X x → TangentSectionDifferentiableAt M Y x →
      connection Y x (X x) - connection X x (Y x) = VectorField.mlieBracket (𝓡 4) X Y x
  metricCompatible :
    ∀ (X Y : (x : M) → Tangent4 M x) (x : M),
      TangentSectionDifferentiableAt M X x → TangentSectionDifferentiableAt M Y x →
      let pairing := fun p => metric p (X p) (Y p)
      MDifferentiableAt (𝓡 4) (𝓘(ℝ)) pairing x ∧
        ∀ z : Tangent4 M x,
          (mfderiv (𝓡 4) (𝓘(ℝ)) pairing x z : ℝ) =
            metric x (connection X x z) (Y x) +
            metric x (X x) (connection Y x z)

def FutureTimelike {k l : ℕ∞ω} (geometry : LorentzGeometry M k l)
    (x : M) (v : Tangent4 M x) : Prop :=
  geometry.metric x v v < 0 ∧ geometry.metric x (geometry.orientation x) v < 0

theorem orientation_is_future_timelike {k l : ℕ∞ω} (geometry : LorentzGeometry M k l)
    (x : M) : FutureTimelike M geometry x (geometry.orientation x) :=
  ⟨geometry.orientationTimelike x, geometry.orientationTimelike x⟩

/-- Models may have different metric fields. The dynamics and actual
matter or boundary equations are inputs to the admissible state predicate. -/
structure BenchmarkFamily (State Matter Data Observation : Type*) (k l : ℕ∞ω) where
  spacetime : State → LorentzGeometry M k l
  matter : State → Matter
  data : State → Data
  c : ℝ
  c_positive : 0 < c
  gravitationalConstant : ℝ
  gravitationalConstant_positive : 0 < gravitationalConstant
  cosmologicalConstant : ℝ
  selectedDomain : State → Set M
  equations : State → Prop
  initialConditions : State → Prop
  boundaryConditions : State → Prop
  observe : State → M → Observation
  admissible : State → Prop
  admissible_conditions : ∀ s, admissible s →
    equations s ∧ initialConditions s ∧ boundaryConditions s

end Benchmark

end AEtherFlow.GRBenchmark.Spacetime
