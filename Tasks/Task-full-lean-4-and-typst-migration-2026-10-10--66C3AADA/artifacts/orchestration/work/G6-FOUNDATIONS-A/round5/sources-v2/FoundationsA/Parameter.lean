import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.NormNum

/-! G03 coordinate scaling and the actual segment derivatives in R03. -/

namespace FoundationsA.Parameter

theorem length_time_component (c : ℝ) (t : ℝ → ℝ) (s v : ℝ)
    (h : HasDerivAt t v s) : HasDerivAt (fun τ => c * t τ) (c * v) s :=
  h.const_mul c

theorem flat_time_derivative (t : ℝ) : HasDerivAt (fun s : ℝ => 5 * s) 5 t :=
  hasDerivAt_const_mul 5

theorem rest_space_derivative (t : ℝ) : HasDerivAt (fun _ : ℝ => 0) 0 t :=
  hasDerivAt_const t 0

theorem outward_space_derivative (t : ℝ) : HasDerivAt (fun s : ℝ => 3 * s) 3 t :=
  hasDerivAt_const_mul 3

theorem inward_space_derivative (t : ℝ) : HasDerivAt (fun s : ℝ => 3 * (2 - s)) (-3) t := by
  have h := ((hasDerivAt_id' t).const_sub (2 : ℝ)).const_mul (3 : ℝ)
  convert h using 1 <;> norm_num

end FoundationsA.Parameter
