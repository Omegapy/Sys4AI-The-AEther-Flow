import AEtherFlow.Recovery.LogicalScope
import Mathlib.Data.Set.Basic

/-! Independent statement carrier for conditional state transport. The
statement-only edition follows the retained universe and binder conventions. -/

namespace AEtherFlow.Recovery.ModelIdentity

universe u_1 u_2 u_3 u_4 u_5

structure ParameterBundle (Matter : Type u_1) (Constants : Type u_2) (Initial : Type u_3)
    (Boundary : Type u_4) (Experiment : Type u_5) where
  matter : Matter
  constants : Constants
  initial : Initial
  boundary : Boundary
  experiment : Experiment

structure Model (Parameter : Type u_1) (State : Type u_2)
    (Probe : Type u_3) (Observation : Type u_4) where
  admissible : Parameter → State → Prop
  evaluate : Parameter → State → Probe → Observation

variable {P : Type u_1} {A : Type u_2} {B : Type u_3} {Probe : Type u_4} {Obs : Type u_5}

def transport (a : Model P A Probe Obs) (e : A ≃ B) : Model P B Probe Obs where
  admissible d t := a.admissible d (e.symm t)
  evaluate d t p := a.evaluate d (e.symm t) p

theorem transport_left_inverse (e : A ≃ B) (s : A) :
    e.symm (e s) = s := by sorry

theorem transport_right_inverse (e : A ≃ B) (t : B) :
    e (e.symm t) = t := by sorry

theorem transport_admissible_iff (a : Model P A Probe Obs) (e : A ≃ B) (d : P) (s : A) :
    (transport a e).admissible d (e s) ↔ a.admissible d s := by sorry

theorem transport_back_admissible_iff (a : Model P A Probe Obs) (e : A ≃ B) (d : P) (t : B) :
    a.admissible d (e.symm t) ↔ (transport a e).admissible d t := by sorry

theorem transport_same_observation (a : Model P A Probe Obs) (e : A ≃ B)
    (d : P) (s : A) (p : Probe) :
    (transport a e).evaluate d (e s) p = a.evaluate d s p := by sorry

theorem transport_back_observation (a : Model P A Probe Obs) (e : A ≃ B)
    (d : P) (t : B) (p : Probe) :
    a.evaluate d (e.symm t) p = (transport a e).evaluate d t p := by sorry

structure Correspondence (a : Model P A Probe Obs) (b : Model P B Probe Obs) where
  forward : A → B
  backward : B → A
  forward_admissible : ∀ d s, a.admissible d s → b.admissible d (forward s)
  backward_admissible : ∀ d t, b.admissible d t → a.admissible d (backward t)
  forward_observation :
    ∀ d s, a.admissible d s → ∀ p, b.evaluate d (forward s) p = a.evaluate d s p
  backward_observation :
    ∀ d t, b.admissible d t → ∀ p, a.evaluate d (backward t) p = b.evaluate d t p

def observableRange (a : Model P A Probe Obs) (d : P) (p : Probe) : Set Obs :=
  { o | ∃ s, a.admissible d s ∧ a.evaluate d s p = o }

theorem observable_attained_iff_compatible (a : Model P A Probe Obs) (d : P) (p : Probe) (o : Obs) :
    o ∈ observableRange a d p ↔
      LogicalScope.Compatible (a.admissible d) (fun s => a.evaluate d s p = o) := by sorry

theorem transport_preserves_observable_range (a : Model P A Probe Obs) (e : A ≃ B)
    (d : P) (p : Probe) :
    observableRange a d p = observableRange (transport a e) d p := by sorry

abbrev SampleParameter := ParameterBundle Bool Unit Unit Unit Unit

def sampleParameter (m : Bool) : SampleParameter := ⟨m, (), (), (), ()⟩

def sampleModel : Model SampleParameter Bool Bool Bool where
  admissible d s := s = d.matter
  evaluate _ s p := if p then !s else s

def boolFlip : Bool ≃ Bool where
  toFun := Bool.not
  invFun := Bool.not
  left_inv := by intro b; cases b <;> rfl
  right_inv := by intro b; cases b <;> rfl

theorem two_parameter_transport_check :
    (sampleModel.admissible (sampleParameter false) false ∧
      ¬ sampleModel.admissible (sampleParameter false) true ∧
      (transport sampleModel boolFlip).admissible (sampleParameter false) true ∧
      ¬ (transport sampleModel boolFlip).admissible (sampleParameter false) false) ∧
    (sampleModel.admissible (sampleParameter true) true ∧
      ¬ sampleModel.admissible (sampleParameter true) false ∧
      (transport sampleModel boolFlip).admissible (sampleParameter true) false ∧
      ¬ (transport sampleModel boolFlip).admissible (sampleParameter true) true) ∧
    sampleModel.evaluate (sampleParameter false) false false = false ∧
    (transport sampleModel boolFlip).evaluate (sampleParameter false) true false = false ∧
    sampleModel.evaluate (sampleParameter true) true false = true ∧
    (transport sampleModel boolFlip).evaluate (sampleParameter true) false false = true := by sorry

end AEtherFlow.Recovery.ModelIdentity
