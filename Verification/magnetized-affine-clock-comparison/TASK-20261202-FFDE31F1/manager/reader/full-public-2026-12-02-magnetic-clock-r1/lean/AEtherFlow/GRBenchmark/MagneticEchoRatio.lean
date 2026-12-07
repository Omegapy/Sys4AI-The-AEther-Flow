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
  constructor
  · intro every
    have thPos : 0 < tHi := lt_of_lt_of_le ht.1 ht.2
    have ahPos : 0 < aHi := lt_of_lt_of_le ha.1 ha.2
    have corner : cut < echoRatio aHi sLo bLo tHi :=
      every aHi sLo bLo tHi
        ⟨ha.2, le_rfl⟩ ⟨le_rfl, hs.2⟩ ⟨le_rfl, hb.2⟩ ⟨ht.2, le_rfl⟩
    exact (lt_div_iff₀ (mul_pos thPos ahPos)).mp corner
  · intro corner a s b t ia is_ ib it
    have aPos : 0 < a := lt_of_lt_of_le ha.1 ia.1
    have tPos : 0 < t := lt_of_lt_of_le ht.1 it.1
    have thPos : 0 < tHi := lt_of_lt_of_le ht.1 ht.2
    have bPos : 0 < b := lt_of_lt_of_le hb.1 ib.1
    have den : t * a ≤ tHi * aHi :=
      mul_le_mul it.2 ia.2 (le_of_lt aPos) (le_of_lt thPos)
    have num : bLo * sLo ≤ b * s :=
      mul_le_mul ib.1 is_.1 (le_of_lt hs.1) (le_of_lt bPos)
    exact (lt_div_iff₀ (mul_pos tPos aPos)).mpr
      (lt_of_le_of_lt (mul_le_mul_of_nonneg_left den hc) (lt_of_lt_of_le corner num))

end AEtherFlow.GRBenchmark.MagneticEchoRatio
