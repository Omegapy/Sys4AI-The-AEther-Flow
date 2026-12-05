import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

set_option autoImplicit false

namespace MagneticReadout

/-- At each of two fields the material phase and scalar increments are positive. -/
noncomputable def reading (phaseHigh scalarHigh phaseLow scalarLow : ℝ) : ℝ :=
  (phaseHigh / scalarHigh) / (phaseLow / scalarLow)

/-- Cap the relative changes of each return reading. The low-field readings
receive opposite relative changes from the high-field readings. -/
def attainable (a b c d delta target : ℝ) : Prop :=
  ∃ u v : ℝ, |u| ≤ delta ∧ |v| ≤ delta ∧
    0 < 1 + u ∧ 0 < 1 - u ∧ 0 < 1 + v ∧ 0 < 1 - v ∧
    reading (a * (1+u)) (b * (1-u)) (c * (1-v)) (d * (1+v)) = target

/-- Two rational balancing factors attain the target while respecting
the cap. The given distance bounds are checked against the physical
enclosures separately. Initial readings may be exact. -/
theorem balanced_return (a b c d r target delta : ℝ)
    (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) (hd : 0 < d)
    (hr : 0 < r) (ht : 0 < target) (hdelta : delta < 1)
    (hread : reading a b c d = r)
    (hhi : |target-r| ≤ delta * (target+3*r))
    (hlo : |target-r| ≤ delta * (3*target+r)) :
    attainable a b c d delta target := by
  let u := (target-r)/(target+3*r)
  let v := (target-r)/(3*target+r)
  have huD : 0 < target+3*r := by positivity
  have hvD : 0 < 3*target+r := by positivity
  have hu : |u| ≤ delta := by
    dsimp [u]
    rw [abs_div, abs_of_pos huD]
    exact (div_le_iff₀ huD).mpr hhi
  have hv : |v| ≤ delta := by
    dsimp [v]
    rw [abs_div, abs_of_pos hvD]
    exact (div_le_iff₀ hvD).mpr hlo
  obtain ⟨hul,huh⟩ := abs_le.mp hu
  obtain ⟨hvl,hvh⟩ := abs_le.mp hv
  have hup : 0 < 1+u := by linarith
  have hum : 0 < 1-u := by linarith
  have hvp : 0 < 1+v := by linarith
  have hvm : 0 < 1-v := by linarith
  have sum_pos : 0 < target+r := by positivity
  have twice_r : 0 < 2*r := by positivity
  have factorU : (1+u)/(1-u) = (target+r)/(2*r) := by
    apply (div_eq_div_iff hum.ne' twice_r.ne').mpr
    dsimp [u]
    field_simp [huD.ne'] <;> ring
  have factorV : (1+v)/(1-v) = 2*target/(target+r) := by
    apply (div_eq_div_iff hvm.ne' sum_pos.ne').mpr
    dsimp [v]
    field_simp [hvD.ne'] <;> ring
  refine ⟨u, v, hu, hv, hup, hum, hvp, hvm, ?_⟩
  calc
    reading (a*(1+u)) (b*(1-u)) (c*(1-v)) (d*(1+v))
        = r * ((1+u)/(1-u)) * ((1+v)/(1-v)) := by
            rw [← hread]
            unfold reading
            field_simp [hb.ne', hc.ne', hd.ne', hum.ne', hvm.ne', hvp.ne'] <;> ring
    _ = target := by
        rw [factorU, factorV]
        field_simp [hr.ne', sum_pos.ne'] <;> ring

/-- Unequal true ratios may yield exactly one measured value at fixed resolution. -/
theorem distinct_readings_common_target :
    attainable 1 1 1 1 (1/800) (251/250) ∧
    attainable (126/125) 1 1 1 (1/800) (251/250) := by
  constructor
  · apply balanced_return 1 1 1 1 1 (251/250) (1/800) <;> norm_num [reading]
  · apply balanced_return (126/125) 1 1 1 (126/125) (251/250) (1/800) <;> norm_num [reading]

end MagneticReadout

