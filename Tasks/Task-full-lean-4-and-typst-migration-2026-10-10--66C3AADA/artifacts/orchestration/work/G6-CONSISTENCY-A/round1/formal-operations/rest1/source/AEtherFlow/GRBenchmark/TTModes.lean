import AEtherFlow.GRBenchmark.FlatPerturbations
import Mathlib.Tactic.FinCases

namespace AEtherFlow.GRBenchmark.TTModes

open Perturbations (Index Tensor)
open FlatPerturbations (minkowski minkowskiTrace traceReversed)

noncomputable section

/-- A null covector along +z after dividing by its nonzero frequency scale. -/
def normalizedCovector (i : Index) : ℝ := if i = 0 then -1 else if i = 3 then 1 else 0

def gaugeShift (h : Tensor) (e : Index → ℝ) : Tensor :=
  fun i j => h i j + normalizedCovector i * e j + normalizedCovector j * e i

def harmonicZ (h : Tensor) : Prop := ∀ j, traceReversed h 0 j + traceReversed h 3 j = 0

def timeGaugeParameter (h : Tensor) (i : Index) : ℝ :=
  if i = 0 then h 0 0 / 2 else
    if i = 1 then h 0 1 else if i = 2 then h 0 2 else h 0 3 + h 0 0 / 2

/-- The two-polarization four-component tensor, with time and z rows zero. -/
def twoPolarizations (plus cross : ℝ) : Tensor :=
  fun i j => if i = 1 ∧ j = 1 then plus else if i = 2 ∧ j = 2 then -plus else
    if (i = 1 ∧ j = 2) ∨ (i = 2 ∧ j = 1) then cross else 0

theorem harmonic_plane_wave_has_tt_representative (h : Tensor)
    (symmetric : ∀ i j, h i j = h j i) (harmonic : harmonicZ h) :
    gaugeShift h (timeGaugeParameter h) = twoPolarizations (h 1 1) (h 1 2) := by
  have h0 := harmonic 0
  have h1 := harmonic 1
  have h2 := harmonic 2
  have h3 := harmonic 3
  norm_num [traceReversed, minkowski, FlatPerturbations.signature, minkowskiTrace] at h0 h1 h2 h3
  have s10 := symmetric 1 0
  have s20 := symmetric 2 0
  have s30 := symmetric 3 0
  have s21 := symmetric 2 1
  have s13 := symmetric 1 3
  have s23 := symmetric 2 3
  funext i j
  fin_cases i <;> fin_cases j <;>
    norm_num [gaugeShift, timeGaugeParameter, normalizedCovector, twoPolarizations] <;>
    linarith only [h0, h1, h2, h3, s10, s20, s30, s21, s13, s23]

theorem time_row_zero (plus cross : ℝ) (i : Index) : twoPolarizations plus cross 0 i = 0 := by
  norm_num [twoPolarizations]

theorem propagation_row_zero (plus cross : ℝ) (i : Index) : twoPolarizations plus cross 3 i = 0 := by
  norm_num [twoPolarizations]

theorem polarization_trace_zero (plus cross : ℝ) :
    minkowskiTrace (twoPolarizations plus cross) = 0 := by
  norm_num [minkowskiTrace, twoPolarizations]

theorem harmonic_of_two_polarizations (plus cross : ℝ) :
    harmonicZ (twoPolarizations plus cross) := by
  intro j
  simp [traceReversed, polarization_trace_zero, time_row_zero, propagation_row_zero]

theorem two_polarizations_injective {plus cross plus' cross' : ℝ}
    (equal : twoPolarizations plus cross = twoPolarizations plus' cross') :
    plus = plus' ∧ cross = cross' := by
  constructor
  · simpa [twoPolarizations] using congrFun (congrFun equal 1) 1
  · simpa [twoPolarizations] using congrFun (congrFun equal 1) 2

theorem nonzero_harmonic_example :
    harmonicZ (twoPolarizations 1 0) ∧ twoPolarizations 1 0 1 1 = 1 := by
  exact ⟨harmonic_of_two_polarizations 1 0, by norm_num [twoPolarizations]⟩

end

end AEtherFlow.GRBenchmark.TTModes
