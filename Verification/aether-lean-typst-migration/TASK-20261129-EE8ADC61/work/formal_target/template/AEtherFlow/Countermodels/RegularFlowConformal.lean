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
  -- This isolated target template supplies the type only.
  sorry

end AEtherFlow.Countermodels.RegularFlowConformal
