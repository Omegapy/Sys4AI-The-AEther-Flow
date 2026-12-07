import LorentzAlgebra
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.FieldSimp

/-! Pointwise causal predicates, normalization and coordinate units.
Time orientation is supplied by a Lorentz frame, independently of any observer.
The construction normalizes a timelike tangent. Its identification with the
velocity of a properly parametrized curve is the separate ProperTime obligation.
-/
namespace FoundationsA.CausalObserver
open FoundationsA.LorentzAlgebra
universe v
variable {V : Type v} [AddCommGroup V] [Module ℝ V]

def Timelike (g : LinearMap.BilinForm ℝ V) (x : V) : Prop := g x x < 0

def Null (g : LinearMap.BilinForm ℝ V) (x : V) : Prop := x ≠ 0 ∧ g x x = 0

def Spacelike (g : LinearMap.BilinForm ℝ V) (x : V) : Prop := 0 < g x x

def Future (g : LinearMap.BilinForm ℝ V) (F : LorentzFrame g) (x : V) : Prop :=
  Timelike g x ∧ 0 < F.coordinates x 0

theorem zero_not_null (g : LinearMap.BilinForm ℝ V) : ¬ Null g 0 := by simp [Null]

theorem causal_classification (g : LinearMap.BilinForm ℝ V) (x : V) (hx : x ≠ 0) :
    Timelike g x ∨ Null g x ∨ Spacelike g x := by
  rcases lt_trichotomy (g x x) 0 with h | h | h
  · exact Or.inl h
  · exact Or.inr (Or.inl ⟨hx,h⟩)
  · exact Or.inr (Or.inr h)

theorem causal_exclusive (g : LinearMap.BilinForm ℝ V) (x : V) :
    ¬ (Timelike g x ∧ Null g x) ∧ ¬ (Timelike g x ∧ Spacelike g x) ∧
    ¬ (Null g x ∧ Spacelike g x) := by
  unfold Timelike Null Spacelike
  constructor
  · rintro ⟨ht,hn⟩; linarith [hn.2]
  constructor
  · rintro ⟨ht,hs⟩; linarith
  · rintro ⟨hn,hs⟩; linarith [hn.2]

noncomputable def normalizeTangent (g : LinearMap.BilinForm ℝ V) (c : ℝ) (v : V) : V :=
  (c / Real.sqrt (-g v v)) • v

theorem normalizeTangent_norm (g : LinearMap.BilinForm ℝ V) (c : ℝ) (v : V)
    (hv : Timelike g v) : g (normalizeTangent g c v) (normalizeTangent g c v) = -(c^2) := by
  have hp : 0 < -g v v := neg_pos.mpr hv
  have hs := Real.sq_sqrt (le_of_lt hp)
  have hn : Real.sqrt (-g v v) ≠ 0 := ne_of_gt (Real.sqrt_pos.mpr hp)
  simp only [normalizeTangent,map_smul,LinearMap.smul_apply,smul_eq_mul]
  field_simp [hn]
  nlinarith

theorem normalizeTangent_future (g : LinearMap.BilinForm ℝ V) (F : LorentzFrame g)
    (c : ℝ) (v : V) (hc : 0<c) (hv : Future g F v) :
    Future g F (normalizeTangent g c v) := by
  constructor
  · unfold Timelike
    rw [normalizeTangent_norm g c v hv.1]
    exact neg_neg_of_pos (sq_pos_of_pos hc)
  · have hp := mul_pos (div_pos hc (Real.sqrt_pos.mpr (neg_pos.mpr hv.1))) hv.2
    simpa [normalizeTangent,Pi.smul_apply,smul_eq_mul] using hp

/-- Coordinate conversion only: x0=c*t, so u0=c*ut. Spatial components retain length units. -/
def secondsComponents (c : ℝ) (u : R4) : R4 := fun i => if i=0 then u 0/c else u i

theorem time_component_conversion (c : ℝ) (u : R4) (hc : 0<c) :
    c * secondsComponents c u 0 = u 0 := by
  simp only [secondsComponents,if_pos rfl]
  field_simp [ne_of_gt hc]

theorem seconds_metric_contraction (c : ℝ) (u : R4) (hc : 0<c) :
    eta u u = -(c^2)*(secondsComponents c u 0)^2 + spatialSq u := by
  have h := time_component_conversion c u hc
  have he : (u 0)^2 = c^2*(secondsComponents c u 0)^2 := by rw [← h]; ring
  unfold eta spatialSq
  nlinarith [he]

/-- Length and time exponents, an explicit bookkeeping layer rather than units inferred from R. -/
abbrev Dimension := ℤ × ℤ

def lengthDimension : Dimension := (1,0)
def durationDimension : Dimension := (0,1)
def velocityDimension : Dimension := (1,-1)

theorem observer_length_units : lengthDimension - durationDimension = velocityDimension := by decide

theorem observer_seconds_units : durationDimension - durationDimension = (0,0) := by decide
end FoundationsA.CausalObserver
