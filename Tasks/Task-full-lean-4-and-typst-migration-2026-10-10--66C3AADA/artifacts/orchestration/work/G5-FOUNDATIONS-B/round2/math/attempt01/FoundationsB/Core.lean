import Mathlib.Data.Bool.Basic
import Mathlib.Basic.ExistsUnique
import Mathlib.Logic.Equiv.Defs
import Mathlib.Data.Set.Basic
import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.BilinearForm.Basic
import AEtherFlow.GRBenchmark.RestSpace

/-! Exact retained logical, conditional-model, causal-sign and decomposition bodies,
assembled under the changed qualified runtime. Historical executions remain separate. -/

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

/-! Sign classification in a real tangent vector space. Its algebraic trichotomy
is weaker than the separate Lorentzian signature and time-orientation construction. -/
namespace FoundationsB.Causality
universe v
variable {V : Type v} [AddCommGroup V] [Module ℝ V]

def Timelike (g : LinearMap.BilinForm ℝ V) (x : V) : Prop := g x x < 0
def Null (g : LinearMap.BilinForm ℝ V) (x : V) : Prop := x ≠ 0 ∧ g x x = 0
def Spacelike (g : LinearMap.BilinForm ℝ V) (x : V) : Prop := 0 < g x x

theorem classify_nonzero (g : LinearMap.BilinForm ℝ V) (x : V) (hx : x ≠ 0) :
    Timelike g x ∨ Null g x ∨ Spacelike g x := by
  rcases lt_trichotomy (g x x) 0 with h | h | h
  · exact Or.inl h
  · exact Or.inr (Or.inl ⟨hx, h⟩)
  · exact Or.inr (Or.inr h)

theorem zero_not_null (g : LinearMap.BilinForm ℝ V) : ¬ Null g 0 := by
  intro h
  exact h.1 rfl

theorem timelike_nonzero (g : LinearMap.BilinForm ℝ V) (x : V)
    (hx : Timelike g x) : x ≠ 0 := by
  intro h
  subst x
  simpa [Timelike] using hx

theorem timelike_not_null (g : LinearMap.BilinForm ℝ V) (x : V)
    (ht : Timelike g x) : ¬ Null g x := by
  intro hn
  exact (ne_of_lt ht) hn.2

theorem timelike_not_spacelike (g : LinearMap.BilinForm ℝ V) (x : V)
    (ht : Timelike g x) : ¬ Spacelike g x := by
  intro hs
  exact (not_lt_of_ge (le_of_lt ht)) hs

theorem null_not_spacelike (g : LinearMap.BilinForm ℝ V) (x : V)
    (hn : Null g x) : ¬ Spacelike g x := by
  intro hs
  exact (ne_of_gt hs) hn.2

end FoundationsB.Causality

/-! Candidate extension of the unchanged generic ordered projector.
Decomposition does not require symmetry, signature or dimension. -/
namespace FoundationsB.RestDecomposition
open AEtherFlow.GRBenchmark
universe v
variable {V : Type v} [AddCommGroup V] [Module ℝ V]

theorem decomposition (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u x : V) :
    x = (-(g u x / c ^ 2)) • u + restProjector g c u x := by
  simp [restProjector, neg_smul, add_comm, add_left_comm]

theorem unique_decomposition (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u : V)
    (hc : 0 < c) (hu : g u u = -(c ^ 2))
    (a b : ℝ) (s t : V) (hs : g u s = 0) (ht : g u t = 0)
    (heq : a • u + s = b • u + t) : a = b ∧ s = t := by
  have h := congrArg (g u) heq
  simp only [map_add, map_smul, smul_eq_mul, hu, hs, ht, add_zero] at h
  have hab : a = b := mul_right_cancel₀ (neg_ne_zero.mpr (pow_ne_zero 2 (ne_of_gt hc))) h
  constructor
  · exact hab
  · subst b
    exact add_left_cancel heq

theorem projected_fixed_of_orthogonal (g : LinearMap.BilinForm ℝ V)
    (c : ℝ) (u x : V) (hx : g u x = 0) : restProjector g c u x = x := by
  simp only [restProjector, hx, zero_div, zero_smul, add_zero]

theorem image_iff_orthogonal (g : LinearMap.BilinForm ℝ V)
    (c : ℝ) (u x : V) (hc : 0 < c) (hu : g u u = -(c ^ 2)) :
    (∃ y, restProjector g c u y = x) ↔ g u x = 0 := by
  constructor
  · rintro ⟨y, rfl⟩
    exact restProjector_orthogonal g c u y hc hu
  · intro hx
    exact ⟨x, projected_fixed_of_orthogonal g c u x hx⟩

end FoundationsB.RestDecomposition
