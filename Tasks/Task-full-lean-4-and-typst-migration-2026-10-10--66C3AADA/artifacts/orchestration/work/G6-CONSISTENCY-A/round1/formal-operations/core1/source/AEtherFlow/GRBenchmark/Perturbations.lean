import AEtherFlow.GRBenchmark.EinsteinEquation
import AEtherFlow.GRBenchmark.Matter
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace AEtherFlow.GRBenchmark.Perturbations

open scoped BigOperators

noncomputable section

abbrev Index := Fin 4
abbrev Tensor := Index → Index → ℝ

def residual (c pi G Λ : ℝ) (einstein metric stress : Tensor) : Tensor :=
  fun i j => einstein i j + Λ * metric i j - EinsteinEquation.coupling c pi G * stress i j

/-- A specified matter domain and its equations accompany the metric residual. -/
def coupledOnShell {Metric Fields Domain : Type*}
    (matter : Matter.Specification Metric Fields Domain) (g : Metric) (ψ : Fields) (d : Domain)
    (equationResidual : Tensor) : Prop :=
  matter.admissible g ψ d ∧ matter.equationsOfMotion g ψ d ∧ ∀ i j, equationResidual i j = 0

theorem zero_cosmological_constant_vacuum (c pi G : ℝ) (einstein metric : Tensor) :
    residual c pi G 0 einstein metric (fun _ _ => 0) = einstein := by
  funext i j
  simp [residual]

/-- Supplied zeroth and first coefficients of the actual tensor maps. -/
structure FirstJet where
  background : Tensor
  variation : Tensor

def residualJet (c pi G Λ : ℝ) (einstein metric stress : FirstJet) : FirstJet where
  background := residual c pi G Λ einstein.background metric.background stress.background
  variation := residual c pi G Λ einstein.variation metric.variation stress.variation

theorem first_order_metric_equation (c pi G Λ : ℝ) (einstein metric stress : FirstJet) :
    (∀ i j, (residualJet c pi G Λ einstein metric stress).variation i j = 0) ↔
    ∀ i j, einstein.variation i j + Λ * metric.variation i j =
      EinsteinEquation.coupling c pi G * stress.variation i j := by
  constructor
  · intro h i j
    exact sub_eq_zero.mp (h i j)
  · intro h i j
    exact sub_eq_zero.mpr (h i j)

/-- The active metric variation in terms of the supplied covariant derivative of ξ. -/
def metricGauge (nablaXi : Tensor) : Tensor := fun i j => nablaXi i j + nablaXi j i

theorem metric_gauge_symmetric (nablaXi : Tensor) (i j : Index) :
    metricGauge nablaXi i j = metricGauge nablaXi j i := by
  exact add_comm _ _

def matterGauge {Field : Type*} [Add Field] (variation lieBackground : Field) : Field :=
  variation + lieBackground

def trace (inverse h : Tensor) : ℝ :=
  ∑ i : Index, ∑ j : Index, inverse i j * h i j

def traceReverse (inverse metric h : Tensor) : Tensor :=
  fun i j => h i j - trace inverse h / 2 * metric i j

theorem trace_sub_scaled (inverse h metric : Tensor) (s : ℝ) :
    trace inverse (fun i j => h i j - s * metric i j) =
      trace inverse h - s * trace inverse metric := by
  unfold trace
  calc
    (∑ i : Index, ∑ j : Index, inverse i j * (h i j - s * metric i j)) =
        ∑ i : Index, ∑ j : Index, (inverse i j * h i j - s * (inverse i j * metric i j)) := by
      apply Finset.sum_congr rfl
      intro i _
      apply Finset.sum_congr rfl
      intro j _
      ring
    _ = _ := by simp only [Finset.sum_sub_distrib, ← Finset.mul_sum]

/-- The contraction of an inverse metric with its metric is four in this scope. -/
theorem trace_reversed (inverse metric h : Tensor) (dimension : trace inverse metric = 4) :
    trace inverse (traceReverse inverse metric h) = -trace inverse h := by
  unfold traceReverse
  rw [trace_sub_scaled, dimension]
  ring

theorem trace_reverse_involutive (inverse metric h : Tensor) (dimension : trace inverse metric = 4) :
    traceReverse inverse metric (traceReverse inverse metric h) = h := by
  funext i j
  change traceReverse inverse metric h i j -
    trace inverse (traceReverse inverse metric h) / 2 * metric i j = h i j
  rw [trace_reversed inverse metric h dimension]
  unfold traceReverse
  ring

/-- The reduced Ricci-flat expression given its covariant wave and curvature terms. -/
def ricciFlatWave (wave curvatureContraction : Tensor) : Tensor :=
  fun i j => wave i j + 2 * curvatureContraction i j

theorem ricci_flat_wave_flat_limit (wave : Tensor) :
    ricciFlatWave wave (fun _ _ => 0) = wave := by
  funext i j
  simp [ricciFlatWave]

end

end AEtherFlow.GRBenchmark.Perturbations
