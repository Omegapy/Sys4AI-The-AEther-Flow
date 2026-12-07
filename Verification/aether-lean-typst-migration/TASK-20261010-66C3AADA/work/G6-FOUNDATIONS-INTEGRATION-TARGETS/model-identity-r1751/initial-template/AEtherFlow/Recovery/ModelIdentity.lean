import AEtherFlow.Recovery.LogicalScope

/-! Independent statement carrier for conditional state transport at fixed
parameter data and probe. The nine placeholders mark formal targets. -/

namespace AEtherFlow.Recovery.ModelIdentity

universe u v w x y

structure ParameterBundle (Matter : Type u) (Constants : Type v) (Initial : Type w)
    (Boundary : Type x) (Experimental : Type y) where
  matter : Matter
  constants : Constants
  initial : Initial
  boundary : Boundary
  experimental : Experimental

structure Model (State : Type u) (Parameters : Type v) (Probe : Type w) (Observation : Type x) where
  admissible : Parameters → State → Prop
  evaluate : Parameters → State → Probe → Observation

variable {S : Type u} {D : Type v} {P : Type w} {O : Type x} {T : Type y}

def transport (A : Model S D P O) (e : S ≃ T) : Model T D P O where
  admissible d t := A.admissible d (e.symm t)
  evaluate d t p := A.evaluate d (e.symm t) p

def observableRange (A : Model S D P O) (d : D) (p : P) : Set O :=
  { o | ∃ s, A.admissible d s ∧ A.evaluate d s p = o }

theorem transport_left_inverse (e : S ≃ T) (s : S) :
    e.symm (e s) = s := by sorry

theorem transport_right_inverse (e : S ≃ T) (t : T) :
    e (e.symm t) = t := by sorry

theorem transport_admissible_iff (A : Model S D P O) (e : S ≃ T) (d : D) (s : S) :
    (transport A e).admissible d (e s) ↔ A.admissible d s := by sorry

theorem transport_back_admissible_iff (A : Model S D P O) (e : S ≃ T) (d : D) (t : T) :
    A.admissible d (e.symm t) ↔ (transport A e).admissible d t := by sorry

theorem transport_same_observation (A : Model S D P O) (e : S ≃ T) (d : D) (s : S) (p : P) :
    (transport A e).evaluate d (e s) p = A.evaluate d s p := by sorry

theorem transport_back_observation (A : Model S D P O) (e : S ≃ T) (d : D) (t : T) (p : P) :
    A.evaluate d (e.symm t) p = (transport A e).evaluate d t p := by sorry

theorem observable_attained_iff_compatible (A : Model S D P O) (d : D) (p : P) (o : O) :
    o ∈ observableRange A d p ↔
      LogicalScope.Compatible (A.admissible d) (fun s => A.evaluate d s p = o) := by sorry

theorem transport_preserves_observable_range (A : Model S D P O) (e : S ≃ T) (d : D) (p : P) :
    observableRange A d p = observableRange (transport A e) d p := by sorry

theorem two_parameter_transport_check (A : Model S D P O) (e : S ≃ T)
    (d₀ d₁ : D) (s₀ s₁ : S) (p : P) :
    ((transport A e).admissible d₀ (e s₀) ↔ A.admissible d₀ s₀) ∧
    ((transport A e).admissible d₁ (e s₁) ↔ A.admissible d₁ s₁) ∧
    (transport A e).evaluate d₀ (e s₀) p = A.evaluate d₀ s₀ p ∧
    (transport A e).evaluate d₁ (e s₁) p = A.evaluate d₁ s₁ p := by sorry

end AEtherFlow.Recovery.ModelIdentity
