import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace AEtherFlow.GRBenchmark.Focusing

/-- The scalar implication once geodesicity and zero vorticity reduce the
full Raychaudhuri identity. The spatial shear norm and Ricci contraction
are separately nonnegative hypotheses. -/
theorem expansion_bound (theta thetaDot shearSquared ricciUU : ℝ)
    (reduced : thetaDot = -(theta ^ 2 / 3) - shearSquared - ricciUU)
    (shear_nonnegative : 0 ≤ shearSquared) (ricci_nonnegative : 0 ≤ ricciUU) :
    thetaDot ≤ -(theta ^ 2 / 3) := by
  linarith

end AEtherFlow.GRBenchmark.Focusing
