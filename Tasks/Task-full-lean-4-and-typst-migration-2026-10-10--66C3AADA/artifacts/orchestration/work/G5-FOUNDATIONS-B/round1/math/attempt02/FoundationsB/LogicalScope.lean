import Mathlib.Data.Bool.Basic
import Mathlib.Basic.ExistsUnique

/-! Candidate formalization of the manuscript's abstract quantifiers only.
No source-flow type, physical source theory or source recovery is defined. -/
namespace FoundationsB.LogicalScope
universe u v w

def Entails {S : Type u} (C P : S → Prop) : Prop := ∀ s, C s → P s
def Counterexample {S : Type u} (C P : S → Prop) : Prop := ∃ s, C s ∧ ¬ P s
def Compatible {S : Type u} (C P : S → Prop) : Prop := ∃ s, C s ∧ P s

theorem counterexample_refutes {S : Type u} {C P : S → Prop}
    (h : Counterexample C P) : ¬ Entails C P := by
  rcases h with ⟨s, hs, hn⟩
  exact fun hp => hn (hp s hs)

theorem compatible_has_model {S : Type u} {C P : S → Prop}
    (h : Compatible C P) : ∃ s, C s := by
  rcases h with ⟨s, hs, _⟩
  exact ⟨s, hs⟩

/-- A purely logical witness admits both successful and unsuccessful completions. -/
theorem compatible_and_counterexample :
    Compatible (fun _ : Bool => True) (fun b => b = true) ∧
    Counterexample (fun _ : Bool => True) (fun b => b = true) := by
  constructor
  · exact ⟨true, trivial, rfl⟩
  · exact ⟨false, trivial, Bool.false_ne_true⟩

theorem one_compatible_does_not_force_entailment :
    Compatible (fun _ : Bool => True) (fun b => b = true) ∧
    ¬ Entails (fun _ : Bool => True) (fun b => b = true) :=
  ⟨compatible_and_counterexample.1,
   counterexample_refutes compatible_and_counterexample.2⟩

theorem compatible_need_not_be_unique :
    Compatible (fun _ : Bool => True) (fun _ => True) ∧
    ¬ ∃! b : Bool, True := by
  refine ⟨⟨true, trivial, trivial⟩, ?_⟩
  rintro ⟨b, _, unique⟩
  have ht := unique true trivial
  have hf := unique false trivial
  exact Bool.false_ne_true (hf.trans ht.symm)

def Recovers {S : Type u} {T : Type v} (C : S → Prop)
    (target : T → Prop) (r : S → T) : Prop := ∀ s, C s → target (r s)

def Obstruction {S : Type u} {T : Type v} (C : S → Prop)
    (target : T → Prop) (allowed : (S → T) → Prop) : Prop :=
  ∀ r, allowed r → ¬ Recovers C target r

theorem obstruction_excludes_selected_recovery {S : Type u} {T : Type v}
    {C : S → Prop} {P : T → Prop} {allowed : (S → T) → Prop}
    (h : Obstruction C P allowed) : ¬ ∃ r, allowed r ∧ Recovers C P r := by
  rintro ⟨r, hr, hp⟩
  exact h r hr hp

/-- Explicit nonvacuity is independent of the implication's syntax. -/
theorem empty_class_entails {S : Type u} (P : S → Prop) :
    Entails (fun _ => False) P := by
  intro s hs
  exact hs.elim

end FoundationsB.LogicalScope
