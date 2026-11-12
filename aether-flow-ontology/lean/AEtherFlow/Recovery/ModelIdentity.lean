import AEtherFlow.Recovery.LogicalScope
import Mathlib.Data.Set.Basic

namespace AEtherFlow.Recovery.ModelIdentity

/-- Fixed data for an effective-model comparison. Admissible states and
observations can depend on every component. -/
structure ParameterBundle (Matter Constants Initial Boundary Experiment : Type*) where
  matter : Matter
  constants : Constants
  initial : Initial
  boundary : Boundary
  experiment : Experiment

structure Model (Parameter State Probe Observation : Type*) where
  admissible : Parameter → State → Prop
  evaluate : Parameter → State → Probe → Observation

variable {P A B Probe Obs : Type*}

/-- Transport both functions along the same state equivalence at each
parameter. This defines the compared presentation; it assumes no physical
correspondence from a source model. -/
def transport (a : Model P A Probe Obs) (e : A ≃ B) : Model P B Probe Obs where
  admissible d t := a.admissible d (e.symm t)
  evaluate d t p := a.evaluate d (e.symm t) p

theorem transport_left_inverse (e : A ≃ B) (s : A) : e.symm (e s) = s :=
  e.symm_apply_apply s

theorem transport_right_inverse (e : A ≃ B) (t : B) : e (e.symm t) = t :=
  e.apply_symm_apply t

theorem transport_admissible_iff (a : Model P A Probe Obs) (e : A ≃ B) (d : P) (s : A) :
    (transport a e).admissible d (e s) ↔ a.admissible d s := by
  simp [transport]

theorem transport_back_admissible_iff (a : Model P A Probe Obs) (e : A ≃ B) (d : P) (t : B) :
    a.admissible d (e.symm t) ↔ (transport a e).admissible d t :=
  Iff.rfl

theorem transport_covers (a : Model P A Probe Obs) (e : A ≃ B) (d : P) (t : B)
    (ht : (transport a e).admissible d t) :
    ∃ s, a.admissible d s ∧ e s = t :=
  ⟨e.symm t, ht, e.apply_symm_apply t⟩

theorem transport_same_observation (a : Model P A Probe Obs) (e : A ≃ B)
    (d : P) (s : A) (p : Probe) :
    (transport a e).evaluate d (e s) p = a.evaluate d s p := by
  simp [transport]

theorem transport_back_observation (a : Model P A Probe Obs) (e : A ≃ B)
    (d : P) (t : B) (p : Probe) :
    a.evaluate d (e.symm t) p = (transport a e).evaluate d t p :=
  rfl

theorem identical_model_evaluation {a b : Model P A Probe Obs} (h : a = b)
    (d : P) (s : A) (p : Probe) : a.evaluate d s p = b.evaluate d s p :=
  congrArg (fun m : Model P A Probe Obs => m.evaluate d s p) h

/-- Two-sided comparison at the same parameter and probe. The interface can
be used for comparisons beyond the transport construction once its hypotheses
are supplied. -/
structure Correspondence (a : Model P A Probe Obs) (b : Model P B Probe Obs) where
  forward : A → B
  backward : B → A
  forward_admissible : ∀ d s, a.admissible d s → b.admissible d (forward s)
  backward_admissible : ∀ d t, b.admissible d t → a.admissible d (backward t)
  forward_observation :
    ∀ d s, a.admissible d s → ∀ p, b.evaluate d (forward s) p = a.evaluate d s p
  backward_observation :
    ∀ d t, b.admissible d t → ∀ p, a.evaluate d (backward t) p = b.evaluate d t p

def transportCorrespondence (a : Model P A Probe Obs) (e : A ≃ B) :
    Correspondence a (transport a e) where
  forward := e
  backward := e.symm
  forward_admissible d s := (transport_admissible_iff a e d s).mpr
  backward_admissible d t := (transport_back_admissible_iff a e d t).mpr
  forward_observation d s _ p := transport_same_observation a e d s p
  backward_observation d t _ p := transport_back_observation a e d t p

def observableRange (a : Model P A Probe Obs) (d : P) (p : Probe) : Set Obs :=
  {o | ∃ s, a.admissible d s ∧ a.evaluate d s p = o}

theorem observable_attained_iff_compatible (a : Model P A Probe Obs)
    (d : P) (p : Probe) (o : Obs) :
    o ∈ observableRange a d p ↔
      LogicalScope.Compatible (a.admissible d) (fun s => a.evaluate d s p = o) :=
  Iff.rfl

theorem observable_ranges_equal {a : Model P A Probe Obs} {b : Model P B Probe Obs}
    (comparison : Correspondence a b) (d : P) (p : Probe) :
    observableRange a d p = observableRange b d p := by
  ext o
  constructor
  · rintro ⟨s, hs, hvalue⟩
    exact ⟨comparison.forward s, comparison.forward_admissible d s hs,
      (comparison.forward_observation d s hs p).trans hvalue⟩
  · rintro ⟨t, ht, hvalue⟩
    exact ⟨comparison.backward t, comparison.backward_admissible d t ht,
      (comparison.backward_observation d t ht p).trans hvalue⟩

theorem transport_preserves_observable_range (a : Model P A Probe Obs)
    (e : A ≃ B) (d : P) (p : Probe) :
    observableRange a d p = observableRange (transport a e) d p :=
  observable_ranges_equal (transportCorrespondence a e) d p

abbrev SampleParameter := ParameterBundle Bool Unit Unit Unit Unit

def sampleParameter (m : Bool) : SampleParameter :=
  ⟨m, (), (), (), ()⟩

def sampleModel : Model SampleParameter Bool Bool Bool where
  admissible d s := s = d.matter
  evaluate _ s p := if p then !s else s

def boolFlip : Bool ≃ Bool where
  toFun := Bool.not
  invFun := Bool.not
  left_inv := by intro b; cases b <;> rfl
  right_inv := by intro b; cases b <;> rfl

/-- The two parameters admit different states, and the same probes have
matching observations on the corresponding admissible states. -/
theorem two_parameter_transport_check :
    (sampleModel.admissible (sampleParameter false) false ∧
      ¬ sampleModel.admissible (sampleParameter false) true ∧
      (transport sampleModel boolFlip).admissible (sampleParameter false) true ∧
      ¬ (transport sampleModel boolFlip).admissible (sampleParameter false) false) ∧
    (sampleModel.admissible (sampleParameter true) true ∧
      ¬ sampleModel.admissible (sampleParameter true) false ∧
      (transport sampleModel boolFlip).admissible (sampleParameter true) false ∧
      ¬ (transport sampleModel boolFlip).admissible (sampleParameter true) true) ∧
    (sampleModel.evaluate (sampleParameter false) false false = false ∧
      (transport sampleModel boolFlip).evaluate (sampleParameter false) true false = false ∧
      sampleModel.evaluate (sampleParameter true) true false = true ∧
      (transport sampleModel boolFlip).evaluate (sampleParameter true) false false = true) := by
  simp [sampleModel, sampleParameter, transport, boolFlip]

end AEtherFlow.Recovery.ModelIdentity
