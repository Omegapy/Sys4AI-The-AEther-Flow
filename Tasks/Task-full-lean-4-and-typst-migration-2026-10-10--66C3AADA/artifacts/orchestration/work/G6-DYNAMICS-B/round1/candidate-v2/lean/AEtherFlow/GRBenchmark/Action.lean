import Mathlib.Basic.Real.Basic

namespace AEtherFlow.GRBenchmark.Action

noncomputable section

/-- Length-coordinate normalization. The argument pi is set to π for the
benchmark. The domain and integration functional are provided separately. -/
def gravitationalPrefactor (c pi G : ℝ) : ℝ := c ^ 3 / (16 * pi * G)

def einsteinHilbertDensity {Point : Type*} (volume scalarCurvature : Point → ℝ)
    (Λ : ℝ) : Point → ℝ :=
  fun x => volume x * (scalarCurvature x - 2 * Λ)

def effectiveAction {Point : Type*} (integral : (Point → ℝ) → ℝ)
    (volume scalarCurvature : Point → ℝ) (c pi G Λ matterAction : ℝ) : ℝ :=
  gravitationalPrefactor c pi G * integral (einsteinHilbertDensity volume scalarCurvature Λ) +
    matterAction

theorem zero_cosmological_constant {Point : Type*} (integral : (Point → ℝ) → ℝ)
    (volume scalarCurvature : Point → ℝ) (c pi G matterAction : ℝ) :
    effectiveAction integral volume scalarCurvature c pi G 0 matterAction =
      gravitationalPrefactor c pi G * integral (fun x => volume x * scalarCurvature x) +
        matterAction := by
  have density : einsteinHilbertDensity volume scalarCurvature 0 =
      fun x => volume x * scalarCurvature x := by
    funext x
    simp only [einsteinHilbertDensity, mul_zero, sub_zero]
  rw [effectiveAction, density]

end

end AEtherFlow.GRBenchmark.Action
