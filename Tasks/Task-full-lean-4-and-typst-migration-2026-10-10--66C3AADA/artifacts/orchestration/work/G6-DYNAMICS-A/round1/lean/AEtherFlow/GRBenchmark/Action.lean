import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic

namespace AEtherFlow.GRBenchmark.Action

noncomputable section

def gravityPrefactor (c grav : ℝ) : ℝ := c ^ 3 / (16 * Real.pi * grav)

/-- The two integrals are supplied values for the same domain and
metric volume density. Their construction and integrability are separate. -/
def effective (c grav Λ integratedCurvature integratedVolume matter : ℝ) : ℝ :=
  gravityPrefactor c grav * (integratedCurvature - 2 * Λ * integratedVolume) + matter

theorem lambda_zero (c grav integratedCurvature integratedVolume matter : ℝ) :
    effective c grav 0 integratedCurvature integratedVolume matter =
      gravityPrefactor c grav * integratedCurvature + matter := by
  simp [effective]

end

end AEtherFlow.GRBenchmark.Action
