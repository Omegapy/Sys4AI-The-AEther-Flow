import Mathlib.Data.Set.Basic

namespace FoundationsB

/-- Inputs to evaluation in an explicitly selected effective model. -/
structure EvaluationInputs (Geometry Matter Constants Data Procedure : Type*) where
  geometry : Geometry
  matter : Matter
  constants : Constants
  data : Data
  procedure : Procedure

theorem model_inputs_agree {G M C D P : Type*} (effective reference : EvaluationInputs G M C D P)
    (geometry : effective.geometry = reference.geometry)
    (matter : effective.matter = reference.matter)
    (constants : effective.constants = reference.constants)
    (data : effective.data = reference.data)
    (procedure : effective.procedure = reference.procedure) :
    effective = reference := by
  cases effective
  cases reference
  simp_all

/-- Matching admissible states requires reference coverage and absence of
unwanted effective alternatives. The map need not be injective. -/
theorem admissible_image_eq {A B : Type*} (correspond : A → B)
    (effective : Set A) (reference : Set B)
    (coverage : ∀ y ∈ reference, ∃ x ∈ effective, correspond x = y)
    (noExtras : ∀ x ∈ effective, correspond x ∈ reference) :
    correspond '' effective = reference := by
  ext y
  constructor
  · rintro ⟨x, hx, rfl⟩
    exact noExtras x hx
  · intro hy
    exact coverage y hy

/-- The observation equality follows from the identical adopted inputs,
the common evaluation rule, and correspondence of the compared state. -/
theorem observable_identity {A B G M C D P O : Type*}
    (evaluation : EvaluationInputs G M C D P → B → O)
    (effective reference : EvaluationInputs G M C D P)
    (correspond : A → B) (eff : Set A) (refStates : Set B)
    (sameInputs : effective = reference)
    (noExtras : ∀ x ∈ eff, correspond x ∈ refStates)
    (x : A) (hx : x ∈ eff) :
    correspond x ∈ refStates ∧
      evaluation effective (correspond x) = evaluation reference (correspond x) := by
  exact ⟨noExtras x hx, congrArg (fun inputs => evaluation inputs (correspond x)) sameInputs⟩

theorem coverage_and_observable_identity {A B G M C D P O : Type*}
    (evaluation : EvaluationInputs G M C D P → B → O)
    (effective reference : EvaluationInputs G M C D P)
    (correspond : A → B) (eff : Set A) (refStates : Set B)
    (sameInputs : effective = reference)
    (coverage : ∀ y ∈ refStates, ∃ x ∈ eff, correspond x = y)
    (noExtras : ∀ x ∈ eff, correspond x ∈ refStates) :
    correspond '' eff = refStates ∧
      ∀ x ∈ eff, evaluation effective (correspond x) = evaluation reference (correspond x) := by
  refine ⟨admissible_image_eq correspond eff refStates coverage noExtras, ?_⟩
  intro x hx
  exact (observable_identity evaluation effective reference correspond eff refStates sameInputs noExtras x hx).2

/-- A counterexample can coexist with a compatible member. Both witnesses
are about the already declared class and target. -/
theorem mixed_class_refutes_universal {S : Type*} (admissible target : S → Prop)
    (bad : ∃ x, admissible x ∧ ¬ target x)
    (good : ∃ x, admissible x ∧ target x) :
    (¬ ∀ x, admissible x → target x) ∧ (∃ x, admissible x ∧ target x) := by
  refine ⟨?_, good⟩
  intro all
  obtain ⟨x, hx, hn⟩ := bad
  exact hn (all x hx)

/-- Class-wide obstruction requires the quantifier over every allowed
reconstructor. This predicate does not assign a type to the source placeholder. -/
theorem scoped_obstruction_excludes_success {S R : Type*}
    (admissible : S → Prop) (allowed : R → Prop) (recovers : R → S → Prop)
    (h : ∀ r, allowed r → ¬ ∀ x, admissible x → recovers r x) :
    ¬ ∃ r, allowed r ∧ ∀ x, admissible x → recovers r x := by
  rintro ⟨r, hr, hall⟩
  exact h r hr hall

end FoundationsB
