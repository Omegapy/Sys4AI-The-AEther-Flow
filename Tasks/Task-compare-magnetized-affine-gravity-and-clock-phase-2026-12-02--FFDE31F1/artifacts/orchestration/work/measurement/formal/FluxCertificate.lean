import Init

namespace ClockMeasurement

/-- Positive denominator 10000 for r and q for b=1/q.
The two products compare r^4(1+r) and b^4(1-r)^3 after clearing denominators. -/
abbrev left (q x : Nat) := q^4 * x^4 * (10000+x)
abbrev right (x : Nat) := 10000^2 * (10000-x)^3

/-- Isolating brackets for both physical roots and a fourth-power threshold.
The physics argument for existence, monotonicity and the observable is separate. -/
theorem emissionRatioCertificate :
    left 16 588 < right 588 ∧ right 590 < left 16 590 ∧
    left 4 2016 < right 2016 ∧ right 2018 < left 4 2018 ∧
    (10094:Nat)^4 * (10000^2 - 2016^2) <
      10000^4 * (10000^2 - 590^2) := by decide

#print axioms emissionRatioCertificate
end ClockMeasurement
