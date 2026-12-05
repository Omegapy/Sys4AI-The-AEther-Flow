import Mathlib.Logic.Equiv.Defs

/-! Candidate for the abstract logical parts of F10 and D29.
The logical domains below do not represent an unspecified physical source.
The D29 comparison presupposes a common typed observation domain.
-/

namespace FoundationsA.Logic

universe u v w

def Entails {S : Type u} (admissible target : S → Prop) : Prop :=
  ∀ s, admissible s → target s

def Compatible {S : Type u} (admissible target : S → Prop) : Prop :=
  ∃ s, admissible s ∧ target s

def Counterexample {S : Type u} (admissible target : S → Prop) : Prop :=
  ∃ s, admissible s ∧ ¬ target s

theorem counterexample_refutes {S : Type u} {C P : S → Prop}
    (h : Counterexample C P) : ¬ Entails C P := by
  intro all
  obtain ⟨s, hs, hnot⟩ := h
  exact hnot (all s hs)

theorem not_entails_iff_counterexample {S : Type u} (C P : S → Prop) :
    ¬ Entails C P ↔ Counterexample C P := by
  classical
  constructor
  · intro h
    by_contra noCounterexample
    apply h
    intro s hs
    by_contra hnot
    exact noCounterexample ⟨s, hs, hnot⟩
  · exact counterexample_refutes

theorem compatible_and_nonentailing :
    Compatible (fun _ : Bool => True) (· = true) ∧
      ¬ Entails (fun _ : Bool => True) (· = true) := by
  exact ⟨⟨true, True.intro, rfl⟩,
    counterexample_refutes ⟨false, True.intro, Bool.false_ne_true⟩⟩

theorem compatible_and_multiple :
    Compatible (fun _ : Bool => True) (fun _ => True) ∧
      ∃ x y : Bool, x ≠ y ∧ True ∧ True := by
  exact ⟨⟨true, True.intro, True.intro⟩,
    false, true, Bool.false_ne_true, True.intro, True.intro⟩

theorem obstruction_excludes_allowed_reconstruction {S : Type u} {R : Type v}
    (C : S → Prop) (allowed : R → Prop) (target : R → S → Prop)
    (h : ∀ r, allowed r → ¬ Entails C (target r)) :
    ¬ ∃ r, allowed r ∧ Entails C (target r) := by
  rintro ⟨r, hr, ht⟩
  exact h r hr ht

theorem empty_premise_vacuity {S : Type u} (P : S → Prop) :
    Entails (fun _ => False) P := by
  intro s hs
  exact hs.elim

/-- Indices include the shared model, matter, constants, data and measurement selection. -/
structure Evaluation (I : Type u) (S : Type v) (O : Type w) where
  admitted : I → S → Prop
  observe : I → S → O

theorem observation_identity {I : Type u} {S : Type v} {O : Type w}
    (left right : Evaluation I S O) (i : I)
    (same_admissible : ∀ s, left.admitted i s ↔ right.admitted i s)
    (same_rule : left.observe i = right.observe i) :
    (∀ s, left.admitted i s → right.admitted i s ∧
      left.observe i s = right.observe i s) ∧
    (∀ s, right.admitted i s → left.admitted i s) := by
  exact ⟨fun s hs => ⟨(same_admissible s).mp hs, congrFun same_rule s⟩,
    fun s hs => (same_admissible s).mpr hs⟩

theorem observation_identity_has_model {I : Type u} {S : Type v} {O : Type w}
    (left right : Evaluation I S O) (i : I)
    (same_admissible : ∀ s, left.admitted i s ↔ right.admitted i s)
    (same_rule : left.observe i = right.observe i) (s : S) (hs : left.admitted i s) :
    ∃ t, left.admitted i t ∧ right.admitted i t ∧ left.observe i t = right.observe i t :=
  ⟨s, hs, (observation_identity left right i same_admissible same_rule).1 s hs⟩

end FoundationsA.Logic
