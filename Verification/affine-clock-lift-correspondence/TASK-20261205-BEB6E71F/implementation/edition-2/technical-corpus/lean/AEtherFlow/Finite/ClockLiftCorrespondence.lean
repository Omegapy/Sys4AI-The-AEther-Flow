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

/-- Coordinate pairing of a covector with a vector. -/
def dot (a u : Triple) : ℝ :=
  a.1 * u.1 + a.2.1 * u.2.1 + a.2.2 * u.2.2

theorem dot_zero (a : Triple) : dot a zeroTriple = 0 := by
  simp [dot, zeroTriple]

theorem dot_add (n u v : Triple) : dot n (add u v) = dot n u + dot n v := by
  unfold dot add
  ring

theorem dot_scale (n u : Triple) (w : ℝ) : dot n (scale w u) = w * dot n u := by
  unfold dot scale
  ring

theorem dot_cross_left (a b : Triple) : dot a (cross a b) = 0 := by
  unfold dot cross
  ring

theorem dot_cross_right (a b : Triple) : dot b (cross a b) = 0 := by
  unfold dot cross
  ring

theorem regroup_differences (a b c d e f : ℝ) :
    (a-b) + (c-d) + (e-f) = (a+c+e) - (b+d+f) := by ring

def cyclicSum (a b c : Triple) : ℝ :=
  a.1 * (b.2.1 * c.2.2) + a.2.1 * (b.2.2 * c.1) + a.2.2 * (b.1 * c.2.1)

theorem cyclic_sum (a b c : Triple) : cyclicSum a b c = cyclicSum b c a := by
  unfold cyclicSum
  ac_rfl

theorem alternating_sum (a b c : Triple) :
    dot a (cross b c) = cyclicSum a b c - cyclicSum a c b := by
  unfold dot cross cyclicSum
  simp only [mul_sub, regroup_differences]
  congr 1 <;> ac_rfl

theorem exchange_left (a da b : Triple) :
    dot a (cross da b) = -dot da (cross a b) := by
  rw [alternating_sum a da b, alternating_sum da a b, neg_sub]
  exact congrArg₂ (· - ·) (cyclic_sum a da b) (cyclic_sum da a b).symm

theorem exchange_right (b db a : Triple) :
    dot b (cross a db) = -dot db (cross a b) := by
  rw [alternating_sum b a db, alternating_sum db a b, neg_sub]
  exact congrArg₂ (· - ·) (cyclic_sum db b a).symm (cyclic_sum b db a)

/-- At a zero of the alternating product each original covector annihilates each column. -/
theorem jet_annihilated (w d : ℝ) (a b da db : Triple) (hz : cross a b = zeroTriple) :
    dot a (jetColumn w d a b da db) = 0 ∧ dot b (jetColumn w d a b da db) = 0 := by
  constructor
  · rw [jetColumn, dot_add, dot_scale, dot_scale, dot_add, exchange_left a da b, dot_cross_left a db, hz]
    simp [dot_zero]
  · rw [jetColumn, dot_add, dot_scale, dot_scale, dot_add, dot_cross_right da b, exchange_right b db a, hz]
    simp [dot_zero]

/-- The first cofactor of two columns uses their second and third components. -/
def minor (v z : Triple) : ℝ := v.2.1 * z.2.2 - v.2.2 * z.2.1

theorem cofactor_x (u v z : Triple) :
    minor v z * u.1 + minor z u * v.1 + minor u v * z.1 = detColumns u v z := by
  unfold minor detColumns
  simp only [sub_mul, mul_sub, regroup_differences]
  congr 1 <;> ac_rfl

theorem cofactor_y (u v z : Triple) :
    minor v z * u.2.1 + minor z u * v.2.1 + minor u v * z.2.1 = 0 := by
  unfold minor
  simp only [sub_mul, regroup_differences, sub_eq_zero]
  ac_rfl

theorem cofactor_z (u v z : Triple) :
    minor v z * u.2.2 + minor z u * v.2.2 + minor u v * z.2.2 = 0 := by
  unfold minor
  simp only [sub_mul, regroup_differences, sub_eq_zero]
  ac_rfl

theorem cofactor_vector (u v z : Triple) :
    add (add (scale (minor v z) u) (scale (minor z u) v)) (scale (minor u v) z)
      = (detColumns u v z, 0, 0) := by
  exact Prod.ext (cofactor_x u v z) (Prod.ext (cofactor_y u v z) (cofactor_z u v z))

/-- Pair the cofactor vector with the common normal. -/
theorem cofactor_first (n u v z : Triple) :
    n.1 * detColumns u v z =
    dot n u * minor v z + dot n v * minor z u + dot n z * minor u v := by
  calc
    _ = dot n (detColumns u v z, 0, 0) := by simp [dot]
    _ = _ := by rw [← cofactor_vector u v z, dot_add, dot_add, dot_scale, dot_scale, dot_scale]; ac_rfl

def cycle (u : Triple) : Triple := (u.2.1, u.2.2, u.1)

theorem dot_cycle (n u : Triple) : dot (cycle n) (cycle u) = dot n u := by
  unfold dot cycle
  ring

theorem det_cycle (u v z : Triple) : detColumns (cycle u) (cycle v) (cycle z) = detColumns u v z := by
  have shift (x y t : ℝ) : (y + t) + x = (x + y) + t := by ac_rfl
  exact shift _ _ _

theorem first_normal_equation (n u v z : Triple) (hu : dot n u = 0)
    (hv : dot n v = 0) (hz : dot n z = 0) : n.1 * detColumns u v z = 0 := by
  rw [cofactor_first, hu, hv, hz]
  simp

theorem det_zero_of_normal (n u v z : Triple) (hn : n ≠ zeroTriple)
    (hu : dot n u = 0) (hv : dot n v = 0) (hz : dot n z = 0) :
    detColumns u v z = 0 := by
  by_contra hd
  apply hn
  have all_first (m x y t : Triple) (hx : dot m x = 0)
      (hy : dot m y = 0) (ht : dot m t = 0) (hdet : detColumns x y t ≠ 0) : m.1 = 0 :=
    (mul_eq_zero.mp (first_normal_equation m x y t hx hy ht)).resolve_right hdet
  apply Prod.ext
  · exact all_first n u v z hu hv hz hd
  · apply Prod.ext
    · apply all_first (cycle n) (cycle u) (cycle v) (cycle z) <;> simpa only [dot_cycle, det_cycle]
    · apply all_first (cycle (cycle n)) (cycle (cycle u)) (cycle (cycle v)) (cycle (cycle z)) <;>
        simpa only [dot_cycle, det_cycle]

theorem unscale_zero (w : ℝ) (u : Triple) (hw : w ≠ 0)
    (h : scale w u = zeroTriple) : u = zeroTriple := by
  apply Prod.ext
  · exact (mul_eq_zero.mp (congrArg Prod.fst h)).resolve_left hw
  · apply Prod.ext
    · exact (mul_eq_zero.mp (congrArg (fun v : Triple => v.2.1) h)).resolve_left hw
    · exact (mul_eq_zero.mp (congrArg (fun v : Triple => v.2.2) h)).resolve_left hw

theorem cross_zero_left (u : Triple) : cross zeroTriple u = zeroTriple := by
  simp [cross, zeroTriple]

theorem cross_zero_right (u : Triple) : cross u zeroTriple = zeroTriple := by
  simp [cross, zeroTriple]

theorem scale_zero (w : ℝ) : scale w zeroTriple = zeroTriple := by
  simp [scale, zeroTriple]

theorem add_zero_pair : add zeroTriple zeroTriple = zeroTriple := by
  simp [add, zeroTriple]

theorem jet_zero_pair (w d : ℝ) (da db : Triple) :
    jetColumn w d zeroTriple zeroTriple da db = zeroTriple := by
  simp only [jetColumn, cross_zero_left, cross_zero_right, scale_zero, add_zero_pair]

theorem det_zero_first (v z : Triple) : detColumns zeroTriple v z = 0 := by
  simp [detColumns, zeroTriple]

/-- A nonvanishing weight cannot give an invertible first derivative at a represented zero. -/
theorem weighted_clebsch_singular_at_zero :
  ∀ (w : ℝ) (a b dw da₁ da₂ da₃ db₁ db₂ db₃ : Triple),
    w ≠ 0 → scale w (cross a b) = zeroTriple →
    detColumns (jetColumn w dw.1 a b da₁ db₁)
               (jetColumn w dw.2.1 a b da₂ db₂)
               (jetColumn w dw.2.2 a b da₃ db₃) = 0 := by
  intro w a b dw da₁ da₂ da₃ db₁ db₂ db₃ hw hzero
  have hcross := unscale_zero w (cross a b) hw hzero
  have h₁ := jet_annihilated w dw.1 a b da₁ db₁ hcross
  have h₂ := jet_annihilated w dw.2.1 a b da₂ db₂ hcross
  have h₃ := jet_annihilated w dw.2.2 a b da₃ db₃ hcross
  by_cases ha : a = zeroTriple
  · by_cases hb : b = zeroTriple
    · subst a
      subst b
      simp only [jet_zero_pair, det_zero_first]
    · exact det_zero_of_normal b _ _ _ hb h₁.2 h₂.2 h₃.2
  · exact det_zero_of_normal a _ _ _ ha h₁.1 h₂.1 h₃.1

end AEtherFlow.Finite.ClockLiftCorrespondence
