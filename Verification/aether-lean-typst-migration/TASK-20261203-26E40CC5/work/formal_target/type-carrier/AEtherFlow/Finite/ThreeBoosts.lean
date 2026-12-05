import Init

set_option autoImplicit false

namespace AEtherFlow.Finite.ThreeBoosts

/-- Independent nonzero entries of BᵀH + HB for one unit boost.
In the ordered frame (time, active, transverse j, transverse k),
the slots are Htt, Hti, Hii, Htj, Hij, Htk, Hik. -/
def skewBlock {S : Type} (add : S → S → S) (z tt ti ii tj ij tk ik : S) : Prop :=
  add ti ti = z ∧ add ii tt = z ∧
  add ij z = z ∧ add ik z = z ∧ add tj z = z ∧ add tk z = z

/-- Three skew-compatibility equations characterize the entire metric line.
The ten freely chosen entries are those of an arbitrary symmetric four by four
matrix. The two scalar laws hold for ordinary real addition and negation. -/
theorem three_boost_metric_line
    (S : Type) (add : S → S → S) (z : S) (opp : S → S)
    (rightZero : ∀ a : S, add a z = a)
    (zeroSum : ∀ a b : S, add a b = z ↔ a = opp b)
    (tt tx ty tz xx xy xz yy yz zz : S) :
    (skewBlock add z tt tx xx ty xy tz xz ∧
     skewBlock add z tt ty yy tx xy tz yz ∧
     skewBlock add z tt tz zz tx xz ty yz) ↔
    (xx = opp tt ∧ yy = opp tt ∧ zz = opp tt ∧
     tx = z ∧ ty = z ∧ tz = z ∧ xy = z ∧ xz = z ∧ yz = z) := by
  -- The type is fixed before an independent author supplies the proof.
  sorry

end AEtherFlow.Finite.ThreeBoosts
