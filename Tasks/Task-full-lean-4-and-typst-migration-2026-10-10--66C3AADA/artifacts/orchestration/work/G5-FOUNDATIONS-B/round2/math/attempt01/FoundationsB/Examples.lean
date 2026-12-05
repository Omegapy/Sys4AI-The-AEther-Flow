import FoundationsB.RelativeVelocity
import FoundationsB.Observer

/-! Concrete pointwise nonvacuity witnesses and the rest-square correspondence.
This is not a complete global solution of a selected matter or source theory. -/
noncomputable section
namespace FoundationsB.Examples
open FoundationsB.LorentzSignature FoundationsB.RelativeVelocity

def standardSignature : Signature eta where
  frame := LinearEquiv.refl ℝ Four
  metric_eq := by intros; rfl

def resting (c : ℝ) : Four := fun i => if i = 0 then c else 0
def moving (c : ℝ) : Four := fun i => if i = 0 then 5*c/4 else if i = 1 then 3*c/4 else 0

theorem resting_normalized (c : ℝ) : eta (resting c) (resting c) = -(c^2) := by
  simp [eta_apply, spatialDot, resting]
  ring

theorem moving_normalized (c : ℝ) : eta (moving c) (moving c) = -(c^2) := by
  simp [eta_apply, spatialDot, moving]
  ring

theorem resting_future (c : ℝ) (hc : 0 < c) : Future eta standardSignature (resting c) := by
  constructor
  · rw [resting_normalized]
    exact neg_neg_of_pos (sq_pos_of_pos hc)
  · simpa [standardSignature, resting] using hc

theorem moving_future (c : ℝ) (hc : 0 < c) : Future eta standardSignature (moving c) := by
  constructor
  · rw [moving_normalized]
    exact neg_neg_of_pos (sq_pos_of_pos hc)
  · change 0 < moving c 0
    simp [moving]
    positivity

theorem explicit_gamma (c : ℝ) (hc : 0 < c) : gamma eta c (resting c) (moving c) = 5/4 := by
  simp [gamma, eta_apply, spatialDot, resting, moving]
  field_simp [ne_of_gt hc]
  <;> ring

universe v
variable {V : Type v} [AddCommGroup V] [Module ℝ V]

def restSquare (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u x : V) : ℝ :=
  g x x + (g u x)^2 / c^2

theorem restSquare_on_orthogonal (g : LinearMap.BilinForm ℝ V) (c : ℝ) (u x : V)
    (hux : g u x = 0) : restSquare g c u x = g x x := by simp [restSquare, hux]

end FoundationsB.Examples
