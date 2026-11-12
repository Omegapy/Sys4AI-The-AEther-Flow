import AEtherFlow.GRBenchmark.Causality
import AEtherFlow.GRBenchmark.ProperTime

/-! Four-velocity normalization and the coordinate-unit relation. -/

namespace AEtherFlow.GRBenchmark.Observer

open ProperTime

variable {V : Type*} [AddCommGroup V] [Module ℝ V]

noncomputable def normalized (g : LinearMap.BilinForm ℝ V) (c : ℝ) (v : V) : V :=
  (clockLapse c (g v v))⁻¹ • v

private theorem normalization_scalar (c q : ℝ) (hc : 0 < c) (hq : q < 0) :
    ((clockLapse c q)⁻¹) ^ 2 * q = -(c ^ 2) := by
  have hL := lapse_positive c q hc hq
  have hc2 : c ^ 2 ≠ 0 := pow_ne_zero _ (ne_of_gt hc)
  have hl2 : clockLapse c q ^ 2 ≠ 0 := pow_ne_zero _ (ne_of_gt hL)
  have hsq := (eq_div_iff hc2).mp (lapse_sq c q hq.le)
  have hnorm : q = -(c ^ 2) * clockLapse c q ^ 2 := calc
    q = -(clockLapse c q ^ 2 * c ^ 2) := by rw [hsq, neg_neg]
    _ = _ := by ring
  calc
    _ = q / clockLapse c q ^ 2 := by ring
    _ = -(c ^ 2) := (div_eq_iff hl2).2 hnorm

theorem normalized_norm (g : LinearMap.BilinForm ℝ V) (c : ℝ) (v : V)
    (hc : 0 < c) (hv : g v v < 0) : g (normalized g c v) (normalized g c v) = -(c ^ 2) := by
  unfold normalized
  simpa only [map_smul, LinearMap.smul_apply, smul_eq_mul, pow_two, mul_assoc]
    using normalization_scalar c (g v v) hc hv

theorem normalized_future_pair (g : LinearMap.BilinForm ℝ V) (c : ℝ) (o v : V)
    (hc : 0 < c) (hv : g v v < 0) (future : g o v < 0) : g o (normalized g c v) < 0 := by
  have hL := inv_pos.mpr (lapse_positive c (g v v) hc hv)
  simpa only [normalized, map_smul, smul_eq_mul] using mul_neg_of_pos_of_neg hL future

theorem inverse_clock_normalization (g : LinearMap.BilinForm ℝ V) (c : ℝ) (v : V)
    (hc : 0 < c) (hv : g v v < 0) (inverse : ℝ → ℝ) (τ rate : ℝ)
    (actual : HasDerivAt inverse rate τ)
    (inverse_rule : HasDerivAt inverse (clockLapse c (g v v))⁻¹ τ) :
    g (rate • v) (rate • v) = -(c ^ 2) := by
  rw [actual.unique inverse_rule]
  exact normalized_norm g c v hc hv

/-- If coordinate time is in seconds, `x⁰ = c t` has units of length. -/
theorem seconds_to_length_component (c : ℝ) (t : ℝ → ℝ) (τ ut : ℝ)
    (h : HasDerivAt t ut τ) : HasDerivAt (fun s => c * t s) (c * ut) τ :=
  h.const_mul c

end AEtherFlow.GRBenchmark.Observer
