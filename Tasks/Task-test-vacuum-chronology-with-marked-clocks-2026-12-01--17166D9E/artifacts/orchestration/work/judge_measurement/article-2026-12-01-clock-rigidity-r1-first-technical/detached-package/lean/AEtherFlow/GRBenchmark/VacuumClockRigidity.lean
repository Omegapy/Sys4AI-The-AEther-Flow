import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

set_option autoImplicit false

namespace AEtherFlow.GRBenchmark.VacuumClockRigidity

/-- Dimensionless inverse conformal scale on a unit-speed timelike source geodesic,
with proper time centered between two distinct unit-scale samples. -/
noncomputable def clockScale (a b k t : ℝ) : ℝ := a + b * t - k * t ^ 2 / 2

/-- Finite implication used by the three-interval and two-free-fall-interval
clock tests. Samples are interior unit-scale values supplied by a separate
continuous argument. The normal entries are components in a spacelike frame. -/
theorem centered_clock_data_determine_jet
    (a b k nx ny nz r : ℝ)
    (center_positive : 0 < a)
    (radius_positive : 0 < r)
    (vacuum_trace : -(b ^ 2) + nx ^ 2 + ny ^ 2 + nz ^ 2 = 2 * k * a)
    (left_sample : clockScale a b k (-r) = 1)
    (right_sample : clockScale a b k r = 1)
    (extra_data : (∃ w : ℝ, r < w ∧ clockScale a b k w = 1) ∨
      (nx = 0 ∧ ny = 0 ∧ nz = 0)) :
    a = 1 ∧ b = 0 ∧ k = 0 ∧ nx = 0 ∧ ny = 0 ∧ nz = 0 := by
  -- Use the additive structures supplied by the authenticated real group and monoid.
  letI : AddSemigroup ℝ := @AddMonoid.toAddSemigroup ℝ Real.instAddMonoid
  letI : AddCommSemigroup ℝ := @AddCommMonoid.toAddCommSemigroup ℝ Real.instAddCommMonoid
  letI : AddLeftCancelSemigroup ℝ := @AddLeftCancelMonoid.toAddLeftCancelSemigroup ℝ
    (@AddCancelCommMonoid.toAddLeftCancelMonoid ℝ (@AddCommGroup.toAddCancelCommMonoid ℝ Real.instAddCommGroup))
  -- The only field fact needed is that the inverse of two is nonzero.
  have halfNonzero : (2 : ℝ)⁻¹ ≠ 0 := by
    let C := CauSeq.Completion.Cauchy (abs : ℚ → ℚ)
    have invMap : (Inv.inv : ℝ → ℝ) = (fun x : ℝ => Real.ofCauchy x.cauchy⁻¹) := by
      with_unfolding_all
        exact Eq.symm (@Subtype.property (ℝ → ℝ)
          (fun f => (fun x : ℝ => Real.ofCauchy x.cauchy⁻¹) = f) _)
    have twoNonzero : (2 : C) ≠ 0 := by
      intro h
      exact (ne_of_gt (zero_lt_two : (0 : ℝ) < 2))
        ((congrArg Real.ofCauchy h).trans Real.ofCauchy_zero)
    intro h
    have hf : Real.ofCauchy ((2 : C)⁻¹) = 0 := (congrFun invMap (2 : ℝ)).symm.trans h
    exact (inv_ne_zero twoNonzero) (Real.ofCauchy.inj (hf.trans Real.ofCauchy_zero.symm))

  have cancelFactor (x y : ℝ) (product : x * y = 0) (hy : y ≠ 0) : x = 0 :=
    (mul_eq_zero.mp product).elim (fun hx => hx) (fun h => (hy h).elim)
  unfold clockScale at left_sample right_sample
  rw [pow_two, neg_mul_neg, mul_neg] at left_sample
  rw [pow_two] at right_sample
  have same : -(b * r) = b * r :=
    add_left_cancel (add_right_cancel (left_sample.trans right_sample.symm))
  have twice : (b * r) * 2 = 0 := calc
    (b * r) * 2 = b * r + b * r := mul_two _
    _ = -(b * r) + b * r := congrArg (fun x : ℝ => x + b * r) same.symm
    _ = 0 := neg_add_cancel _
  have hb : b = 0 :=
    cancelFactor _ _ (cancelFactor _ _ twice (ne_of_gt zero_lt_two)) (ne_of_gt radius_positive)
  simp only [hb, zero_mul, add_zero] at right_sample
  have hk : k = 0 := by
    rcases extra_data with ⟨w, hw, sample⟩ | ⟨hx, hy, hz⟩
    · unfold clockScale at sample
      simp only [hb, zero_mul, add_zero, pow_two] at sample
      have halves : k * (r * r) / 2 = k * (w * w) / 2 :=
        neg_injective (add_left_cancel (right_sample.trans sample.symm))
      rw [div_eq_mul_inv, div_eq_mul_inv] at halves
      have hrs : k * (r * r) = k * (w * w) := mul_right_cancel₀ halfNonzero halves
      have product : k * (r * r - w * w) = 0 := (mul_sub _ _ _).trans (sub_eq_zero.mpr hrs)
      have hh : r * r < w * w :=
        lt_trans (mul_lt_mul_of_pos_left hw radius_positive)
          (mul_lt_mul_of_pos_right hw (lt_trans radius_positive hw))
      exact cancelFactor _ _ product (ne_of_lt (sub_neg_of_lt hh))
    · simp only [hb, hx, hy, hz, pow_two, zero_mul, neg_zero, add_zero] at vacuum_trace
      have htwo : 2 * k = 0 := cancelFactor _ _ vacuum_trace.symm (ne_of_gt center_positive)
      exact (mul_eq_zero.mp htwo).elim (fun h => (ne_of_gt zero_lt_two h).elim) (fun h => h)
  simp only [hk, zero_mul, div_eq_mul_inv, sub_zero] at right_sample
  simp only [hb, hk, pow_two, zero_mul, mul_zero, neg_zero, zero_add] at vacuum_trace
  have vanish (x y z : ℝ) (sum : x*x + y*y + z*z = 0) : x = 0 := by
    have nonneg (u : ℝ) : 0 ≤ u * u := (pow_two u) ▸ sq_nonneg u
    have bound : x*x ≤ 0 := le_of_le_of_eq
      (le_trans (le_add_of_nonneg_right (nonneg y)) (le_add_of_nonneg_right (nonneg z))) sum
    exact (mul_eq_zero.mp (le_antisymm bound (nonneg x))).elim (fun h => h) (fun h => h)
  have rotate (x y z : ℝ) (s : x+y+z=0) : y+z+x=0 :=
    (add_comm (y+z) x).trans ((add_assoc x y z).symm.trans s)
  have ry := rotate _ _ _ vacuum_trace
  have rz := rotate _ _ _ ry
  exact ⟨right_sample, hb, hk, vanish _ _ _ vacuum_trace, vanish _ _ _ ry, vanish _ _ _ rz⟩

end AEtherFlow.GRBenchmark.VacuumClockRigidity
