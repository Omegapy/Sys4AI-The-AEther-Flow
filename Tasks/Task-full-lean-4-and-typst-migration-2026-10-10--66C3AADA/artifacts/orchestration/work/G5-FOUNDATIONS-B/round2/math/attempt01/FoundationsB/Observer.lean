import FoundationsB.ClockRate

noncomputable section
namespace FoundationsB.Observer
open FoundationsB.LorentzSignature FoundationsB.ClockRate
universe v
variable {V : Type v} [AddCommGroup V] [Module ℝ V]

structure Normalized (g : LinearMap.BilinForm ℝ V) (sig : Signature g) (c : ℝ) where
  tangent : V
  normalization : g tangent tangent = -(c ^ 2)
  future : Future g sig tangent

theorem normalize_future (g : LinearMap.BilinForm ℝ V) (sig : Signature g)
    (c : ℝ) (hc : 0 < c) (v : V) (hv : Future g sig v) :
    Future g sig ((rate g c v)⁻¹ • v) := by
  constructor
  · rw [normalized_velocity g c v hc hv.1]
    exact neg_neg_of_pos (sq_pos_of_pos hc)
  · have hr := rate_positive g c v hc hv.1
    simpa only [map_smul, Pi.smul_apply, smul_eq_mul] using
      mul_pos (inv_pos.mpr hr) hv.2

def normalize (g : LinearMap.BilinForm ℝ V) (sig : Signature g)
    (c : ℝ) (hc : 0 < c) (v : V) (hv : Future g sig v) : Normalized g sig c where
  tangent := (rate g c v)⁻¹ • v
  normalization := normalized_velocity g c v hc hv.1
  future := normalize_future g sig c hc v hv

end FoundationsB.Observer
