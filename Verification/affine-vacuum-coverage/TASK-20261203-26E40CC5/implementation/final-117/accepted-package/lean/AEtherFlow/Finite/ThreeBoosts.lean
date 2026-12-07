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
  constructor
  · intro h
    have bx := h.1
    have byAxis := h.2.1
    have bz := h.2.2
    have readZero (a : S) (ha : add a z = z) : a = z :=
      (rightZero a).symm.trans ha
    exact ⟨(zeroSum xx tt).mp bx.2.1,
           (zeroSum yy tt).mp byAxis.2.1,
           (zeroSum zz tt).mp bz.2.1,
           readZero tx byAxis.2.2.2.2.1,
           readZero ty bx.2.2.2.2.1,
           readZero tz bx.2.2.2.2.2,
           readZero xy bx.2.2.1,
           readZero xz bx.2.2.2.1,
           readZero yz byAxis.2.2.2.1⟩
  · intro h
    have mixed := h.2.2.2
    have htx := mixed.1
    have hty := mixed.2.1
    have htz := mixed.2.2.1
    have hxy := mixed.2.2.2.1
    have hxz := mixed.2.2.2.2.1
    have hyz := mixed.2.2.2.2.2
    have block (a d tj ij tk ik : S)
        (ha : a = z) (hd : d = opp tt)
        (htj : tj = z) (hij : ij = z) (htk : tk = z) (hik : ik = z) :
        skewBlock add z tt a d tj ij tk ik :=
      ⟨(congrArg (fun v => add v v) ha).trans (rightZero z),
       (zeroSum d tt).mpr hd,
       (rightZero ij).trans hij, (rightZero ik).trans hik,
       (rightZero tj).trans htj, (rightZero tk).trans htk⟩
    exact ⟨block tx xx ty xy tz xz htx h.1 hty hxy htz hxz,
           block ty yy tx xy tz yz hty h.2.1 htx hxy htz hyz,
           block tz zz tx xz ty yz htz h.2.2.1 htx hxz hty hyz⟩

end AEtherFlow.Finite.ThreeBoosts
