import AEtherFlow.GRBenchmark.EinsteinEquation
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Fintype.Card

namespace AEtherFlow.GRBenchmark.WeakField

open scoped BigOperators

noncomputable section

/-- Data for one chartwise weak-field estimate. The model supplies the
gauge, source hierarchy and isolated boundary condition separately. -/
structure StaticHierarchy (Point : Type*) where
  domain : Set Point
  speedOfLight : ℝ
  lengthScale : ℝ
  amplitude : ℝ
  speed_positive : 0 < speedOfLight
  length_positive : 0 < lengthScale
  amplitude_nonnegative : 0 ≤ amplitude
  potential : Point → ℝ
  spatialGradientSize : Point → ℝ
  potential_bound : ∀ x ∈ domain, |potential x| ≤ speedOfLight ^ 2 * amplitude
  gradient_bound : ∀ x ∈ domain,
    |spatialGradientSize x| ≤ speedOfLight ^ 2 * amplitude / lengthScale
  quasiStatic : Prop
  negligibleLeadingPressure : Prop
  noLeadingAnisotropicStress : Prop
  isolatedBoundaryData : Prop
  isotropicChart : Prop

/-- The constants enter only after taking the stated static, isolated,
negligible-pressure leading coefficient of the Einstein equation. -/
theorem poisson_coefficient (c pi G rho laplacian : ℝ) (hc : c ≠ 0)
    (leading : 2 * laplacian / c ^ 2 = EinsteinEquation.coupling c pi G * (rho * c ^ 2)) :
    laplacian = 4 * pi * G * rho := by
  calc
    laplacian = (2 * laplacian / c ^ 2) * (c ^ 2 / 2) := by
      field_simp [hc] <;> ring
    _ = 4 * pi * G * rho := by
      rw [leading]
      unfold EinsteinEquation.coupling
      field_simp [hc] <;> ring

def spatialTrace (hessian : Fin 3 → Fin 3 → ℝ) : ℝ :=
  ∑ i, hessian i i

/-- In three spatial dimensions, a trace-subtracted Hessian can vanish only
when the Hessian vanishes. The spatial Einstein equation and the removal of
affine modes by isolated-source boundary data are separate inputs. -/
theorem trace_free_equation_forces_zero (hessian : Fin 3 → Fin 3 → ℝ)
    (spatial : ∀ i j, hessian i j = if i = j then spatialTrace hessian else 0) :
    ∀ i j, hessian i j = 0 := by
  have hdiag : spatialTrace hessian = ∑ _i : Fin 3, spatialTrace hessian := by
    change (∑ i : Fin 3, hessian i i) = _
    exact Finset.sum_congr rfl (fun i _ => by simpa using spatial i i)
  have htrace : spatialTrace hessian = 3 * spatialTrace hessian := by
    simpa [Finset.sum_const, nsmul_eq_mul] using hdiag
  have cancelled : 2 * spatialTrace hessian = 0 := by
    calc
      _ = 3 * spatialTrace hessian - spatialTrace hessian := by ring
      _ = 0 := sub_eq_zero.mpr htrace.symm
  have zeroTrace : spatialTrace hessian = 0 :=
    (mul_eq_zero.mp cancelled).resolve_left (by norm_num)
  intro i j
  rw [spatial i j, zeroTrace]
  split <;> rfl

def timePerturbation (c potential : ℝ) : ℝ := -2 * potential / c ^ 2

def spatialPerturbation (c potential kronecker : ℝ) : ℝ :=
  (-2 * potential / c ^ 2) * kronecker

/-- Coefficient matching assumes the same potential convention and a
nonzero ratio Φ/c². A vanishing potential does not identify γ. -/
theorem gamma_of_same_coefficient (gamma ratio : ℝ) (hRatio : ratio ≠ 0)
    (comparison : 1 - 2 * ratio = 1 - 2 * gamma * ratio) :
    gamma = 1 := by
  have zero : (2 * ratio) * (gamma - 1) = 0 := by
    calc
      _ = (1 - 2 * ratio) - (1 - 2 * gamma * ratio) := by ring
      _ = 0 := sub_eq_zero.mpr comparison
  exact sub_eq_zero.mp ((mul_eq_zero.mp zero).resolve_left
    (mul_ne_zero (by norm_num) hRatio))

/-- With dx⁰/dt = c, the leading connection term contributes −∂ᵢΦ
to the spatial acceleration. The supplied remainder remains explicit. -/
theorem coordinate_time_acceleration (c gradient connection remainder acceleration : ℝ)
    (hc : c ≠ 0) (leading : connection = gradient / c ^ 2)
    (motion : acceleration = -(c ^ 2 * connection) + remainder) :
    acceleration = -gradient + remainder := by
  rw [motion, leading]
  field_simp [hc] <;> ring

theorem coordinate_time_remainder_bound (c L ε C gradient connection remainder acceleration : ℝ)
    (hc : c ≠ 0) (leading : connection = gradient / c ^ 2)
    (motion : acceleration = -(c ^ 2 * connection) + remainder)
    (controlled : |remainder| ≤ C * (c ^ 2 * ε ^ 2 / L)) :
    |acceleration + gradient| ≤ C * (c ^ 2 * ε ^ 2 / L) := by
  have same : acceleration + gradient = remainder := by
    rw [coordinate_time_acceleration c gradient connection remainder acceleration hc leading motion]
    ring
  rw [same]
  exact controlled

end

end AEtherFlow.GRBenchmark.WeakField
