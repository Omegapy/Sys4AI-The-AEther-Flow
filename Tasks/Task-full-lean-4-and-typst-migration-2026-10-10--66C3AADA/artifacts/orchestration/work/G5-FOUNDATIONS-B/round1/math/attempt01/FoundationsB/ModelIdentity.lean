import Mathlib.Logic.Equiv.Defs
import Mathlib.Data.Set.Basic

/-! Conditional identity of specified models and measurement rules.
Parameter includes matter, constants, initial/boundary data and chosen experimental conditions.
This does not derive a physical model from a displayed equation. -/
namespace FoundationsB.ModelIdentity
universe u v w z
structure Model (S : Type u) (Parameter : Type v) (Measurement : Type w) (Observable : Type z) where
  admissible : Parameter → S → Prop
  evaluate : Parameter → S → Measurement → Observable

variable {S : Type u} {T : Type u} {D : Type v} {P : Type w} {O : Type z}

theorem identical_model_evaluation (a b : Model S D P O) (hab : a = b)
    (d : D) (s : S) (p : P) : a.evaluate d s p = b.evaluate d s p := by
  subst b
  rfl

structure Correspondence (a : Model S D P O) (b : Model T D P O) where
  states : S ≃ T
  admissible_iff : ∀ d s, a.admissible d s ↔ b.admissible d (states s)
  measurement_equal : ∀ d s p, a.evaluate d s p = b.evaluate d (states s) p

/-- The explicit two-sided state equivalence rules out unrepresented allowed alternatives. -/
theorem observable_ranges_equal (a : Model S D P O) (b : Model T D P O)
    (e : Correspondence a b) (d : D) (p : P) :
    {o | ∃ s, a.admissible d s ∧ a.evaluate d s p = o} =
    {o | ∃ t, b.admissible d t ∧ b.evaluate d t p = o} := by
  ext o
  constructor
  · rintro ⟨s, hs, ho⟩
    exact ⟨e.states s, (e.admissible_iff d s).1 hs, (e.measurement_equal d s p).symm.trans ho⟩
  · rintro ⟨t, ht, ho⟩
    let s := e.states.symm t
    have he : e.states s = t := e.states.apply_symm_apply t
    refine ⟨s, (e.admissible_iff d s).2 ?_, ?_⟩
    · simpa only [he] using ht
    · rw [e.measurement_equal d s p, he]
      exact ho

end FoundationsB.ModelIdentity
