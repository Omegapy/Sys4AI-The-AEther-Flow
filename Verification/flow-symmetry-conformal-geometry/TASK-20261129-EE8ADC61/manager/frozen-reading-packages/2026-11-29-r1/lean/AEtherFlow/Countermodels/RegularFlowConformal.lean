import Init

set_option autoImplicit false

namespace AEtherFlow.Countermodels.RegularFlowConformal

/-- The four coordinate basis vectors used to write the diagonal map. -/
inductive Axis where
  | t | x | y | z

/-- Four times the corresponding entry of diag(1, 2, 2, 1/4). -/
def fourTimesDiagonal : Axis → Nat
  | .t => 4
  | .x => 8
  | .y => 8
  | .z => 1

/-- The scaled entrywise pullback is incompatible with four nonzero rows.
The scalar type, its zero, and its multiplication are explicit parameters.
For real scalars take the usual operations, the natural-number embedding,
and a scaled multiplier equal to sixteen times the conformal multiplier. -/
theorem noConformalNonzeroRows
    (R : Type) (zero : R) (mul : R → R → R) (natEmbedding : Nat → R)
    (injective : ∀ a b : Nat, natEmbedding a = natEmbedding b → a = b)
    (cancelRight : ∀ a b v : R, v ≠ zero → mul a v = mul b v → a = b)
    (entries : Axis → Axis → R) (scaledMultiplier : R)
    (nonzeroRows : ∀ i : Axis, ∃ j : Axis, entries i j ≠ zero)
    (conformal : ∀ i j : Axis,
      mul (natEmbedding (fourTimesDiagonal i * fourTimesDiagonal j)) (entries i j) =
      mul scaledMultiplier (entries i j)) : False := by
  have sameWeight (i j : Axis) (nonzero : entries i j ≠ zero) :
      natEmbedding (fourTimesDiagonal i * fourTimesDiagonal j) = scaledMultiplier :=
    cancelRight _ _ (entries i j) nonzero (conformal i j)
  refine (nonzeroRows .t).elim ?_
  intro a ha
  refine (nonzeroRows .x).elim ?_
  intro b hb
  refine (nonzeroRows .z).elim ?_
  intro c hc
  have tx := injective _ _ ((sameWeight .t a ha).trans (sameWeight .x b hb).symm)
  have tz := injective _ _ ((sameWeight .t a ha).trans (sameWeight .z c hc).symm)
  have different {m n : Nat} (eq : m = n) (test : decide (m = n) = false) : False :=
    of_decide_eq_false test eq
  -- Row t has weight 16 or 32 in its first three columns; row z has neither.
  -- In its last column row t has weight 4, which row x cannot have.
  cases a with
  | t => cases c <;> exact different tz rfl
  | x => cases c <;> exact different tz rfl
  | y => cases c <;> exact different tz rfl
  | z => cases b <;> exact different tx rfl

end AEtherFlow.Countermodels.RegularFlowConformal
