import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.Field.Basic

set_option autoImplicit false

namespace AEtherFlow.GRBenchmark.MagneticEchoRatio

/-- A nonempty closed band of strictly positive increments. -/
def positiveBand (lo hi : ℝ) : Prop := 0 < lo ∧ lo ≤ hi

/-- Endpoints are included, so an adverse corner is admissible in the box. -/
def inside (lo hi x : ℝ) : Prop := lo ≤ x ∧ x ≤ hi

/-- Phase and scalar increments at B (index 1) and 2B (index 2).
With positive inputs this equals (phase2 / scalar2) / (phase1 / scalar1). -/
noncomputable def echoRatio (phase1 scalar1 phase2 scalar2 : ℝ) : ℝ :=
  (phase2 * scalar1) / (scalar2 * phase1)

/-- All readouts in four supplied positive bands exceed the specified threshold
exactly when the least numerator beats the largest scaled denominator. -/
theorem robust_threshold_iff_corner
    (aLo aHi sLo sHi bLo bHi tLo tHi cut : ℝ)
    (ha : positiveBand aLo aHi) (hs : positiveBand sLo sHi)
    (hb : positiveBand bLo bHi) (ht : positiveBand tLo tHi) (hc : 0 ≤ cut) :
    (∀ (a s b t : ℝ), inside aLo aHi a → inside sLo sHi s →
      inside bLo bHi b → inside tLo tHi t → cut < echoRatio a s b t) ↔
    cut * (tHi * aHi) < bLo * sLo := by
  -- This independent specification reserves the proof for its assigned author.
  sorry

end AEtherFlow.GRBenchmark.MagneticEchoRatio
