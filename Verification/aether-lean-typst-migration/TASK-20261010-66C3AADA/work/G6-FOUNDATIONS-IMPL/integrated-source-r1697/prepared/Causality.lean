import AEtherFlow.GRBenchmark.Spacetime

/-! Tangent-fiber classification and the time-orientation bridge. -/

namespace AEtherFlow.GRBenchmark.Causality

open LorentzSignature

variable {V : Type*} [AddCommGroup V] [Module ℝ V]

def Timelike (g : LinearMap.BilinForm ℝ V) (v : V) : Prop := g v v < 0

def NullDirection (g : LinearMap.BilinForm ℝ V) (v : V) : Prop := v ≠ 0 ∧ g v v = 0

def Spacelike (g : LinearMap.BilinForm ℝ V) (v : V) : Prop := 0 < g v v

theorem causal_classification (g : LinearMap.BilinForm ℝ V) (v : V) (hv : v ≠ 0) :
    Timelike g v ∨ NullDirection g v ∨ Spacelike g v := by
  rcases lt_trichotomy (g v v) 0 with h | h | h
  · exact Or.inl h
  · exact Or.inr (Or.inl ⟨hv, h⟩)
  · exact Or.inr (Or.inr h)

theorem null_excludes_zero (g : LinearMap.BilinForm ℝ V) : ¬ NullDirection g 0 :=
  fun h => h.1 rfl

private theorem time_ne_zero (v : Frame) (hv : eta v v < 0) : v.1 ≠ 0 := by
  intro hz
  rw [eta_apply, hz, mul_zero, sub_zero] at hv
  exact (not_lt_of_ge (spatial_nonnegative v.2)) hv

theorem aligned_future_iff (o v : Frame) (ho : eta o o < 0) (hv : eta v v < 0)
    (aligned : 0 < o.1) : eta o v < 0 ↔ 0 < v.1 := by
  constructor
  · intro hp
    by_contra hn
    have hneg : v.1 < 0 := lt_of_le_of_ne (le_of_not_gt hn) (time_ne_zero v hv)
    have htime : 0 < (-v).1 := neg_pos.mpr hneg
    have hnorm : eta (-v) (-v) < 0 := by simpa only [map_neg, LinearMap.neg_apply, neg_neg] using hv
    have hpair := future_pair_negative o (-v) ho hnorm aligned htime
    rw [map_neg] at hpair
    exact (not_lt_of_ge (neg_nonneg.mpr hp.le)) hpair
  · exact future_pair_negative o v ho hv aligned

/-- Reversing the frame's time coordinate preserves the pairing. -/
noncomputable def timeFlip : Frame ≃ₗ[ℝ] Frame where
  toFun v := (-v.1, v.2)
  invFun v := (-v.1, v.2)
  left_inv v := Prod.ext (neg_neg _) rfl
  right_inv v := Prod.ext (neg_neg _) rfl
  map_add' _ _ := Prod.ext (neg_add _ _) rfl
  map_smul' a v := Prod.ext (by simp [smul_eq_mul, mul_neg]) rfl

theorem timeFlip_preserves_eta (v w : Frame) : eta (timeFlip v) (timeFlip w) = eta v w := by
  simp [eta_apply, timeFlip]

theorem timeFlip_aligns_negative_time (o : Frame) (ho : o.1 < 0) : 0 < (timeFlip o).1 :=
  neg_pos.mpr ho

theorem unaligned_sign_example :
    eta (-resting 1) (-resting 1) < 0 ∧ eta (resting 1) (resting 1) < 0 ∧
    (-resting 1).1 < 0 ∧ 0 < (resting 1).1 ∧ 0 < eta (-resting 1) (resting 1) := by
  norm_num [eta_apply, resting, spatialPair]

section GeometricOrientation

open scoped Manifold ContDiff
open Spacetime

variable (M : Type*) [TopologicalSpace M] [ChartedSpace Model4 M]
  [T2Space M] [SecondCountableTopology M] [IsManifold (𝓡 4) ∞ M]

theorem geometric_future_iff {k l : ℕ∞ω} (geometry : LorentzGeometry M k l) (x : M)
    (sig : Signature (geometry.metric x)) (aligned : 0 < (sig.frame (geometry.orientation x)).1)
    (v : Tangent4 M x) : FutureTimelike M geometry x v ↔ Future (geometry.metric x) sig v := by
  unfold FutureTimelike Future
  constructor
  · rintro ⟨hv, hp⟩
    refine ⟨hv, (aligned_future_iff _ _ ?_ ?_ aligned).mp ?_⟩
    · simpa only [sig.metric_eq] using geometry.orientationTimelike x
    · simpa only [sig.metric_eq] using hv
    · simpa only [sig.metric_eq] using hp
  · rintro ⟨hv, hp⟩
    refine ⟨hv, ?_⟩
    rw [sig.metric_eq]
    exact (aligned_future_iff _ _ (by simpa only [sig.metric_eq] using geometry.orientationTimelike x)
      (by simpa only [sig.metric_eq] using hv) aligned).mpr hp

theorem future_pairing_negative {k l : ℕ∞ω} (geometry : LorentzGeometry M k l)
    (x : M) (u v : Tangent4 M x) (hu : FutureTimelike M geometry x u)
    (hv : FutureTimelike M geometry x v) : geometry.metric x u v < 0 := by
  obtain ⟨sig, aligned⟩ := geometry.signatureInCompatibleFrame x
  exact signature_future_pair _ sig u v ((geometric_future_iff M geometry x sig aligned u).mp hu)
    ((geometric_future_iff M geometry x sig aligned v).mp hv)

end GeometricOrientation

end AEtherFlow.GRBenchmark.Causality
