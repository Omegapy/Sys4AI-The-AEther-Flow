import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.Field.Basic

set_option autoImplicit false

namespace AEtherFlow.GRBenchmark.EchoOrderLibrary

/-- Generic facts about ordered real multiplication; no clock or band definitions. -/
theorem products (a b c d : ℝ) (hab : a ≤ b) (hcd : c ≤ d)
    (hc : 0 ≤ c) (hb : 0 ≤ b) : a*c ≤ b*d := mul_le_mul hab hcd hc hb

theorem factor (k a b : ℝ) (hk : 0 ≤ k) (h : a ≤ b) : k*a ≤ k*b :=
  mul_le_mul_of_nonneg_left h hk

theorem signs (a b c : ℝ) (ha : 0 < a) (hb : 0 < b) (hc : b ≤ c) :
    0 < a*b ∧ 0 ≤ a ∧ 0 < c ∧ 0 ≤ c :=
  ⟨mul_pos ha hb, le_of_lt ha, lt_of_lt_of_le hb hc, le_trans (le_of_lt hb) hc⟩

theorem quotient (k a b : ℝ) (hb : 0 < b) : k < a/b ↔ k*b < a :=
  lt_div_iff₀ hb

theorem orderChain (a b c d : ℝ) (hab : a ≤ b) (hbc : b < c) (hcd : c ≤ d) :
    a < c ∧ b < d ∧ a < d := ⟨lt_of_le_of_lt hab hbc, lt_of_lt_of_le hbc hcd,
    lt_of_le_of_lt hab (lt_of_lt_of_le hbc hcd)⟩

theorem ends (a b : ℝ) (h : a ≤ b) : (a ≤ a ∧ a ≤ b) ∧ (a ≤ b ∧ b ≤ b) :=
  ⟨⟨le_rfl, h⟩, ⟨h, le_refl b⟩⟩

end AEtherFlow.GRBenchmark.EchoOrderLibrary
