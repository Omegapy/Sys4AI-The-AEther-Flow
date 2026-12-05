import Init

namespace MagneticMaterialCandidate

/- Signed numerator and denominator. Evaluation uses integer arithmetic alone.
   Positive denominators are checked in the conclusion. No reduction by gcd. -/
private abbrev Pair := Int × Int
private def whole (x : Int) : Pair := (x, 1)
private def plus (x y : Pair) : Pair := (x.1*y.2+y.1*x.2, x.2*y.2)
private def minus (x y : Pair) : Pair := (x.1*y.2-y.1*x.2, x.2*y.2)
private def times (x y : Pair) : Pair := (x.1*y.1, x.2*y.2)
private def divide (x y : Pair) : Pair := (x.1*y.2, x.2*y.1)
private def same (x y : Pair) : Prop := x.1*y.2 = y.1*x.2
private def pos (x : Pair) : Prop := 0 < x.1 ∧ 0 < x.2
private abbrev one := whole 1
private abbrev two := whole 2
private abbrev three := whole 3
private abbrev four := whole 4
private def square (x : Pair) := times x x
private def cube (x : Pair) := times x (square x)
private def P : Pair := (17,16)
private def η : Pair := (2,5)
private def sumSq := plus one (square P)
private def z := divide (times two (minus (square P) one)) (square sumSq)
private def f := plus (times (minus one η) (divide (times four (cube P)) (square sumSq)))
                      (times η (plus one z))
private def df := plus (times (minus one η) P) η
private def ddf := divide (times (minus one η) (cube sumSq))
                          (times (times four P) (minus three (square P)))
private def a := divide (times z df) f
private def l := divide (times (square z) ddf) f
private def h := minus one (times two a)
private def inertia := minus one a
private def determinantFactor := plus (minus (minus two (times two a)) (square a)) (times three l)
private def cNumerator := minus (times l (minus one (times three a))) (times (square a) inertia)
private def cSquared := divide cNumerator (times inertia determinantFactor)

/-- Fixed interior preparation of the dimensionless quadratic material action.
    Interpret pairs as fractions with positive denominator. The reduction of the
    physical fields to these scalars and the whole-interval argument are separate. -/
theorem interiorCertificate :
    pos f ∧ pos a ∧ pos l ∧ pos h ∧ pos determinantFactor ∧ pos inertia ∧
    same inertia (741745,785569) ∧ 0 < cSquared.2 ∧ cSquared.1 < 0 ∧
    same cSquared (-3927487632462900,6469955933485379411) := by
  unfold pos same
  decide +kernel

#print axioms interiorCertificate
end MagneticMaterialCandidate
