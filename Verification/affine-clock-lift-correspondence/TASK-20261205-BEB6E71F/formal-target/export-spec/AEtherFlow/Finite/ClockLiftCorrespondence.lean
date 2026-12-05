import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

noncomputable section

namespace AEtherFlow.Finite.ClockLiftCorrespondence

/-- Components in one fixed oriented three-coordinate volume chart. -/
abbrev Triple := ℝ × ℝ × ℝ

def zeroTriple : Triple := (0, 0, 0)

def add (u v : Triple) : Triple :=
  (u.1 + v.1, u.2.1 + v.2.1, u.2.2 + v.2.2)

def scale (w : ℝ) (u : Triple) : Triple :=
  (w * u.1, w * u.2.1, w * u.2.2)

/-- Alternating coordinate product of the two covector component triples. -/
def cross (a b : Triple) : Triple :=
  (a.2.1 * b.2.2 - a.2.2 * b.2.1,
   a.2.2 * b.1 - a.1 * b.2.2,
   a.1 * b.2.1 - a.2.1 * b.1)

/-- One derivative column of w times the alternating product. -/
def jetColumn (w dw : ℝ) (a b da db : Triple) : Triple :=
  add (scale dw (cross a b))
      (scale w (add (cross da b) (cross a db)))

/-- Determinant with the arguments as columns in the chart's displayed order. -/
def detColumns (u v z : Triple) : ℝ :=
  u.1 * (v.2.1 * z.2.2 - v.2.2 * z.2.1)
  + u.2.1 * (v.2.2 * z.1 - v.1 * z.2.2)
  + u.2.2 * (v.1 * z.2.1 - v.2.1 * z.1)

/-- The full finite algebra statement, without a proof. -/
def weightedClebschStatement : Prop :=
  ∀ (w : ℝ) (a b dw da₁ da₂ da₃ db₁ db₂ db₃ : Triple),
    w ≠ 0 → scale w (cross a b) = zeroTriple →
    detColumns (jetColumn w dw.1 a b da₁ db₁)
               (jetColumn w dw.2.1 a b da₂ db₂)
               (jetColumn w dw.2.2 a b da₃ db₃) = 0

/-- Isolated export surrogate. Its body supplies no proof evidence. -/
theorem weighted_clebsch_singular_at_zero :
  ∀ (w : ℝ) (a b dw da₁ da₂ da₃ db₁ db₂ db₃ : Triple),
    w ≠ 0 → scale w (cross a b) = zeroTriple →
    detColumns (jetColumn w dw.1 a b da₁ db₁)
               (jetColumn w dw.2.1 a b da₂ db₂)
               (jetColumn w dw.2.2 a b da₃ db₃) = 0 := by
  sorry

end AEtherFlow.Finite.ClockLiftCorrespondence
