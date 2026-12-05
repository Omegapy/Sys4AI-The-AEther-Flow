import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! Scalar consequences of the two displayed contraction identities.
    The curvature convention and the actual geometric identities are
    represented by the stated premises and need their own proof. -/

namespace AEtherFlow.GRBenchmark.GeometryRaychaudhuri

theorem solve_for_expansion_rate (theta shearSquare vorticitySquare fullDivA ricciUU
    mixedDerivative dtheta : ℝ)
    (hdiv : fullDivA = mixedDerivative + dtheta + ricciUU)
    (hmixed : mixedDerivative = theta ^ 2 / 3 + shearSquare - vorticitySquare) :
    dtheta = -(theta ^ 2) / 3 - shearSquare + vorticitySquare + fullDivA - ricciUU := by
  linarith only [hdiv, hmixed]

theorem irrotational_geodesic_focusing (theta shearSquare ricciUU dtheta : ℝ)
    (hRay : dtheta = -(theta ^ 2) / 3 - shearSquare - ricciUU)
    (shear_nonnegative : 0 ≤ shearSquare) (ricci_nonnegative : 0 ≤ ricciUU) :
    dtheta ≤ -(theta ^ 2) / 3 := by
  linarith only [hRay, shear_nonnegative, ricci_nonnegative]

end AEtherFlow.GRBenchmark.GeometryRaychaudhuri
