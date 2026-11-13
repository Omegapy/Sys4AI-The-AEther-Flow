import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace AEtherFlow.GRBenchmark.ZAMO

/-- The t,φ block of the declared metric lowers the specified observer to
(-Nc²,0). The time component is measured in seconds coordinates. -/
theorem lowered_components (N c gamma omega : ℝ) (hN : N ≠ 0) :
    let gtt := -(N ^ 2 * c ^ 2) + gamma * omega ^ 2
    let gtphi := -(gamma * omega)
    gtt * (1 / N) + gtphi * (omega / N) = -(N * c ^ 2) ∧
      gtphi * (1 / N) + gamma * (omega / N) = 0 := by
  dsimp
  constructor <;> field_simp [hN] <;> ring

theorem angular_velocity (gamma omega : ℝ) (hg : gamma ≠ 0) :
    - (-(gamma * omega)) / gamma = omega := by
  field_simp [hg]

end AEtherFlow.GRBenchmark.ZAMO
