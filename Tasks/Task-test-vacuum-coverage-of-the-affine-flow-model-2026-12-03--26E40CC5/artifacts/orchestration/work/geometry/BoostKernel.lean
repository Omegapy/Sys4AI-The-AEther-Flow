/- A component lemma for the curvature test on a pointed Kasner spacetime.
   No geometric premise appears in Lean by implication. The paper derives
   the three boost identities from the actual curvature and compatibility.
   The scalar rules hold in the additive group of the real numbers. -/
prelude
import Init

namespace AffineVacuumGeometry

inductive Axis | t | x | y | z
inductive Boost | x | y | z

def image : Boost → Axis → Option Axis
  | .x, .t => some .x
  | .x, .x => some .t
  | .y, .t => some .y
  | .y, .y => some .t
  | .z, .t => some .z
  | .z, .z => some .t
  | _, _ => none

structure ScalarRules (S : Type u) where
  zero : S
  add : S → S → S
  neg : S → S
  cutRight : ∀ a, add a zero = zero → a = zero
  cutLeft : ∀ b, add zero b = zero → b = zero
  inverse : ∀ a b, add a b = zero → a = neg b

def leftSlot {S : Type u} (R : ScalarRules S) (h : Axis → Axis → S)
    (i : Boost) (a b : Axis) : S :=
  match image i a with | some j => h j b | none => R.zero

def rightSlot {S : Type u} (R : ScalarRules S) (h : Axis → Axis → S)
    (i : Boost) (a b : Axis) : S :=
  match image i b with | some j => h a j | none => R.zero

def diagonalForm {S : Type u} (R : ScalarRules S) (tt : S) : Axis → Axis → S
  | .t, .t => tt
  | .x, .x | .y, .y | .z, .z => R.neg tt
  | _, _ => R.zero

theorem three_boosts_fix_form_up_to_scale {S : Type u} (R : ScalarRules S)
    (h : Axis → Axis → S)
    (invariant : ∀ (i : Boost) (a b : Axis),
      R.add (leftSlot R h i a b) (rightSlot R h i a b) = R.zero) :
    ∀ a b, h a b = diagonalForm R (h .t .t) a b := by
  intro a b
  cases a <;> cases b
  · rfl
  · exact R.cutRight _ (invariant .y .y .x)
  · exact R.cutRight _ (invariant .z .z .y)
  · exact R.cutRight _ (invariant .x .x .z)
  · exact R.cutLeft _ (invariant .y .x .y)
  · exact R.inverse _ _ (invariant .x .t .x)
  · exact R.cutRight _ (invariant .x .t .y)
  · exact R.cutRight _ (invariant .x .t .z)
  · exact R.cutLeft _ (invariant .z .y .z)
  · exact R.cutRight _ (invariant .y .t .x)
  · exact R.inverse _ _ (invariant .y .t .y)
  · exact R.cutRight _ (invariant .y .t .z)
  · exact R.cutLeft _ (invariant .x .z .x)
  · exact R.cutRight _ (invariant .z .t .x)
  · exact R.cutRight _ (invariant .z .t .y)
  · exact R.inverse _ _ (invariant .z .t .z)

#print axioms three_boosts_fix_form_up_to_scale

end AffineVacuumGeometry
