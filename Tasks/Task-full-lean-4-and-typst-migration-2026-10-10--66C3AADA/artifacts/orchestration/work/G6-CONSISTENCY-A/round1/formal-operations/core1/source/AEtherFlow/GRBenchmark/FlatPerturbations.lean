import AEtherFlow.GRBenchmark.Perturbations
import Mathlib.Tactic.NormNum

namespace AEtherFlow.GRBenchmark.FlatPerturbations

open scoped BigOperators
open Perturbations (Index Tensor)

noncomputable section

def signature (i : Index) : ℝ := if i = 0 then -1 else 1

def minkowski (i j : Index) : ℝ := if i = j then signature i else 0

def minkowskiTrace (h : Tensor) : ℝ := -h 0 0 + h 1 1 + h 2 2 + h 3 3

def traceReversed (h : Tensor) : Tensor := fun i j => h i j - minkowski i j * minkowskiTrace h / 2

theorem signature_square (i : Index) : signature i * signature i = 1 := by
  unfold signature
  split <;> norm_num

theorem diagonal_contraction (a : Index → ℝ) (j : Index) :
    (∑ i : Index, signature i * (minkowski i j * a i)) = a j := by
  classical
  calc
    (∑ i : Index, signature i * (minkowski i j * a i)) =
        ∑ i : Index, if i = j then a i else 0 := by
      apply Finset.sum_congr rfl
      intro i _
      by_cases h : i = j
      · simp only [minkowski, if_pos h]
        rw [← mul_assoc, signature_square, one_mul]
      · simp [minkowski, h]
    _ = a j := by simp

abbrev DerivativeTensor := Index → Index → Index → ℝ

/-- α, μ, ν index the first derivative of the metric perturbation. -/
def divergence (jet : DerivativeTensor) (ν : Index) : ℝ :=
  ∑ μ : Index, signature μ * jet μ μ ν

/-- α, μ, ν index the second coordinate derivative ∂α ∂μ ξν. -/
def gaugeTraceDerivative (xi : DerivativeTensor) (α : Index) : ℝ :=
  ∑ μ : Index, signature μ * xi α μ μ

def shiftedTraceReversedDerivative (jet xi : DerivativeTensor) : DerivativeTensor :=
  fun α μ ν => jet α μ ν + xi α μ ν + xi α ν μ -
    minkowski μ ν * gaugeTraceDerivative xi α

def waveXi (xi : DerivativeTensor) (ν : Index) : ℝ :=
  ∑ μ : Index, signature μ * xi μ μ ν

theorem divergence_shift (jet xi : DerivativeTensor)
    (commute : ∀ α μ ν, xi α μ ν = xi μ α ν) (ν : Index) :
    divergence (shiftedTraceReversedDerivative jet xi) ν = divergence jet ν + waveXi xi ν := by
  have commute_sum : (∑ μ : Index, signature μ * xi μ ν μ) = gaugeTraceDerivative xi ν := by
    unfold gaugeTraceDerivative
    apply Finset.sum_congr rfl
    intro μ _
    rw [commute μ ν μ]
  unfold divergence shiftedTraceReversedDerivative waveXi
  calc
    (∑ μ : Index, signature μ * (jet μ μ ν + xi μ μ ν + xi μ ν μ -
      minkowski μ ν * gaugeTraceDerivative xi μ)) =
        (∑ μ : Index, (signature μ * jet μ μ ν + signature μ * xi μ μ ν +
          signature μ * xi μ ν μ - signature μ * (minkowski μ ν * gaugeTraceDerivative xi μ))) := by
      apply Finset.sum_congr rfl
      intro μ _
      ring
    _ = _ := by
      simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib]
      rw [commute_sum, diagonal_contraction]
      ring

theorem residual_gauge_iff (jet xi : DerivativeTensor)
    (commute : ∀ α μ ν, xi α μ ν = xi μ α ν) (ν : Index) (harmonic : divergence jet ν = 0) :
    divergence (shiftedTraceReversedDerivative jet xi) ν = 0 ↔ waveXi xi ν = 0 := by
  rw [divergence_shift jet xi commute ν, harmonic, zero_add]

def box (c timeSecond spatialLaplacian : ℝ) : ℝ := spatialLaplacian - timeSecond / c ^ 2

theorem box_zero_iff (c timeSecond spatialLaplacian : ℝ) (hc : c ≠ 0) :
    box c timeSecond spatialLaplacian = 0 ↔ timeSecond - c ^ 2 * spatialLaplacian = 0 := by
  unfold box
  constructor
  · intro h
    have scaled := (eq_div_iff (pow_ne_zero 2 hc)).mp (sub_eq_zero.mp h)
    exact sub_eq_zero.mpr (by simpa [mul_comm] using scaled.symm)
  · intro h
    have scaled : spatialLaplacian * c ^ 2 = timeSecond := by
      simpa [mul_comm] using (sub_eq_zero.mp h).symm
    exact sub_eq_zero.mpr ((eq_div_iff (pow_ne_zero 2 hc)).mpr scaled)

end

end AEtherFlow.GRBenchmark.FlatPerturbations
