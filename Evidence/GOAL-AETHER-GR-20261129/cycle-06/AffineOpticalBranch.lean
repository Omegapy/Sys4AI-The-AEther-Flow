import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace AffineOpticalBranch

noncomputable def image (h u : ℝ) : ℝ := u * (1 - h * u)

theorem image_difference (h u v : ℝ) :
    image h v - image h u = (v - u) * (1 - h * (u + v)) := by
  unfold image
  ring

theorem equal_images (h u v : ℝ) :
    image h v = image h u ↔ v = u ∨ h * (u + v) = 1 := by
  rw [← sub_eq_zero, image_difference, mul_eq_zero]
  constructor
  · rintro (hx | hx)
    · exact Or.inl (sub_eq_zero.mp hx)
    · exact Or.inr (sub_eq_zero.mp hx).symm
  · rintro (hx | hx)
    · exact Or.inl (sub_eq_zero.mpr hx)
    · exact Or.inr (sub_eq_zero.mpr hx.symm)

theorem strictly_increasing_below_fold {h u v : ℝ}
    (hh : 0 < h) (huv : u < v) (hv : 2 * h * v ≤ 1) : image h u < image h v := by
  apply sub_pos.mp
  rw [image_difference]
  apply mul_pos (sub_pos.mpr huv)
  nlinarith [mul_pos hh (sub_pos.mpr huv)]

theorem fold_bound (h u : ℝ) : 4 * h * image h u ≤ 1 := by
  unfold image
  nlinarith [sq_nonneg (1 - 2 * h * u)]

theorem distinct_positive_witness :
    (0 : ℝ) < 1 ∧ (1 : ℝ) < 2 ∧
    image (1/3) 1 = 2/3 ∧ image (1/3) 2 = 2/3 := by
  norm_num [image]

end AffineOpticalBranch

#print axioms AffineOpticalBranch.equal_images
#print axioms AffineOpticalBranch.strictly_increasing_below_fold
#print axioms AffineOpticalBranch.fold_bound
#print axioms AffineOpticalBranch.distinct_positive_witness
