import Mathlib.Data.Real.Basic

namespace AEtherFlow.GRBenchmark.BoundaryVariation

/-- Boundary data, flux and the variation of the boundary action are
supplied by the chosen finite-boundary problem. -/
structure Problem (Data Variation : Type*) where
  data : Data
  admissible : Data → Variation → Prop
  bulkVariation : Variation → ℝ
  boundaryFlux : Variation → ℝ
  boundaryActionVariation : Data → Variation → ℝ

noncomputable section

def fullVariation {Data Variation : Type*} (p : Problem Data Variation)
    (v : Variation) : ℝ :=
  p.bulkVariation v + (p.boundaryFlux v + p.boundaryActionVariation p.data v)

def cancelsBoundary {Data Variation : Type*} (p : Problem Data Variation) : Prop :=
  ∀ v, p.admissible p.data v → p.boundaryFlux v + p.boundaryActionVariation p.data v = 0

theorem full_variation_after_cancellation {Data Variation : Type*}
    (p : Problem Data Variation) (h : cancelsBoundary p)
    (v : Variation) (hv : p.admissible p.data v) :
    fullVariation p v = p.bulkVariation v := by
  rw [fullVariation, h v hv, add_zero]

end

end AEtherFlow.GRBenchmark.BoundaryVariation
