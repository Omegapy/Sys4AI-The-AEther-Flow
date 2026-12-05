import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.BilinearForm.Basic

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
