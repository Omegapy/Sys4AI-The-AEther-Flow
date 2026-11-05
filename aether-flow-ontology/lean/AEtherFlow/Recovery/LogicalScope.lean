import Mathlib.Logic.Equiv.Defs

/-! Integrated abstract logical definitions and proofs, pending independent review.
The Bool examples are logical tests only. They neither type Phi_src nor supply
a physical source model, source law, or source-to-GR reconstruction. -/
namespace AEtherFlow.Recovery.LogicalScope
universe u v

def Entails {S : Type u} (admissible target : S → Prop) : Prop :=
  ∀ s, admissible s → target s

def Compatible {S : Type u} (admissible target : S → Prop) : Prop :=
  ∃ s, admissible s ∧ target s

def Counterexample {S : Type u} (admissible target : S → Prop) : Prop :=
  ∃ s, admissible s ∧ ¬ target s

theorem counterexample_refutes {S : Type u} (C P : S → Prop)
    (h : Counterexample C P) : ¬ Entails C P := by
  intro hall
  obtain ⟨s, hs, hn⟩ := h
  exact hn (hall s hs)

theorem nonentailment_has_counterexample {S : Type u} (C P : S → Prop)
    (h : ¬ Entails C P) : Counterexample C P := by
  classical
  by_contra hn
  apply h
  intro s hs
  by_contra hp
  exact hn ⟨s, hs, hp⟩

theorem mixed_example :
    Compatible (fun _ : Bool => True) (fun b => b = true) ∧
    Counterexample (fun _ : Bool => True) (fun b => b = true) := by
  constructor
  · exact ⟨true, True.intro, rfl⟩
  · exact ⟨false, True.intro, Bool.false_ne_true⟩

theorem compatibility_not_entailment :
    Compatible (fun _ : Bool => True) (fun b => b = true) ∧
    ¬ Entails (fun _ : Bool => True) (fun b => b = true) := 
  ⟨mixed_example.1, counterexample_refutes _ _ mixed_example.2⟩

theorem compatibility_not_uniqueness :
    Compatible (fun _ : Bool => True) (fun _ => True) ∧
    ∃ a b : Bool, a ≠ b ∧ True ∧ True := by
  exact ⟨⟨true, True.intro, True.intro⟩,
    false, true, Bool.false_ne_true, True.intro, True.intro⟩

def Obstruction {S : Type u} {R : Type v} (C : S → Prop) (allowed : R → Prop)
    (target : R → S → Prop) : Prop :=
  ∀ r, allowed r → ¬ Entails C (target r)

theorem obstruction_excludes_success {S : Type u} {R : Type v}
    (C : S → Prop) (allowed : R → Prop) (P : R → S → Prop)
    (h : Obstruction C allowed P) :
    ¬ ∃ r, allowed r ∧ Entails C (P r) := by
  rintro ⟨r, hr, hp⟩
  exact h r hr hp

theorem empty_class_entails {S : Type u} (P : S → Prop) :
    Entails (fun _ : S => False) P := by
  intro s hs
  exact hs.elim

theorem compatible_has_model {S : Type u} {C P : S → Prop}
    (h : Compatible C P) : ∃ s, C s := by
  rcases h with ⟨s, hs, _⟩
  exact ⟨s, hs⟩

end AEtherFlow.Recovery.LogicalScope
