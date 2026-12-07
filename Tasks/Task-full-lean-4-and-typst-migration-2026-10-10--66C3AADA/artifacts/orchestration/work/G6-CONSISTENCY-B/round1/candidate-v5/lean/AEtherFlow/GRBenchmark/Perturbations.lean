import AEtherFlow.GRBenchmark.EinsteinEquation
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Tactic.Ring

namespace AEtherFlow.GRBenchmark.Perturbations

open scoped BigOperators

noncomputable section

/-- On-shell admissibility in a chosen benchmark domain. Metric equations and
matter equations are supplied for that model, with its data and domain. -/
def onShell {State : Type*} (metricEquations matterEquations : State → Prop)
    (background : State) : Prop := metricEquations background ∧ matterEquations background

theorem on_shell_metric {State : Type*} {metricEquations matterEquations : State → Prop}
    {background : State} (h : onShell metricEquations matterEquations background) :
    metricEquations background := h.1

theorem on_shell_matter {State : Type*} {metricEquations matterEquations : State → Prop}
    {background : State} (h : onShell metricEquations matterEquations background) :
    matterEquations background := h.2

/-- This differentiates one component of the exact family equation. The
geometric identification of the derivatives of G and T and the linearized
matter equations depend on the specified model. -/
theorem linearized_field_component {g E T : ℝ → ℝ} {hg hE hT c pi G Λ : ℝ}
    (dg : HasDerivAt g hg 0) (dE : HasDerivAt E hE 0) (dT : HasDerivAt T hT 0)
    (equation : ∀ ε, E ε + Λ * g ε = EinsteinEquation.coupling c pi G * T ε) :
    hE + Λ * hg = EinsteinEquation.coupling c pi G * hT := by
  have hleft := dE.add (dg.const_mul Λ)
  have hright := dT.const_mul (EinsteinEquation.coupling c pi G)
  change HasDerivAt (fun ε => E ε + Λ * g ε) (hE + Λ * hg) 0 at hleft
  rw [show (fun ε => E ε + Λ * g ε) = (fun ε => EinsteinEquation.coupling c pi G * T ε) from funext equation] at hleft
  exact hleft.unique hright

abbrev Components4 := Fin 4 → Fin 4 → ℝ

/-- The component expression of the active perturbation shift once the
covector derivative has been supplied by the background geometry. -/
def activeMetricShift (h dξ : Components4) : Components4 :=
  fun μ ν => h μ ν + (dξ μ ν + dξ ν μ)

theorem active_shift_preserves_symmetry (h dξ : Components4)
    (symm : ∀ μ ν, h μ ν = h ν μ) (μ ν : Fin 4) :
    activeMetricShift h dξ μ ν = activeMetricShift h dξ ν μ := by
  unfold activeMetricShift
  rw [symm μ ν, add_comm (dξ μ ν)]

/-- The trace is an explicit metric contraction. The premise for inversion
is the four-dimensional inverse-metric contraction, recorded separately. -/
def metricTrace (inverse h : Components4) : ℝ := ∑ μ, ∑ ν, inverse μ ν * h μ ν

def traceReverse (metric inverse h : Components4) : Components4 :=
  fun μ ν => h μ ν - (1 / 2 : ℝ) * metric μ ν * metricTrace inverse h

theorem trace_reversal_trace (g inverse h : Components4)
    (dimension : metricTrace inverse g = 4) :
    metricTrace inverse (traceReverse g inverse h) = -metricTrace inverse h := by
  let factor : ℝ := (1 / 2 : ℝ) * metricTrace inverse h
  have hscaled : (∑ μ, ∑ ν, inverse μ ν * (g μ ν * factor)) =
      metricTrace inverse g * factor := by
    unfold metricTrace
    simp only [mul_assoc, Finset.sum_mul]
  have hpoint (μ ν : Fin 4) : traceReverse g inverse h μ ν =
      h μ ν - g μ ν * factor := by
    simp only [traceReverse, factor]
    rw [← mul_assoc, mul_comm (g μ ν)]
  unfold metricTrace at dimension ⊢
  simp only [hpoint, mul_sub, Finset.sum_sub_distrib]
  rw [hscaled]
  change metricTrace inverse h - metricTrace inverse g * factor = -metricTrace inverse h
  have hdim : metricTrace inverse g = 4 := dimension
  rw [hdim]
  dsimp [factor]
  ring

theorem trace_reversal_involution (g inverse h : Components4)
    (dimension : metricTrace inverse g = 4) : traceReverse g inverse (traceReverse g inverse h) = h := by
  funext μ ν
  change traceReverse g inverse h μ ν - (1 / 2 : ℝ) * g μ ν *
      metricTrace inverse (traceReverse g inverse h) = h μ ν
  rw [trace_reversal_trace g inverse h dimension]
  unfold traceReverse
  ring

end

end AEtherFlow.GRBenchmark.Perturbations
