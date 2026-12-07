import Init.Data.Rat

namespace ClockMeasurement

def fluxResidual (b r : Rat) : Rat :=
  r^4 * (1 + r) - b^4 * (1 - r)^3

/-- A finite rational isolating bracket and a strict lower bound on the fourth
power of the ratio for B=1/4 and 2B=1/2, with rho=lambda=1. -/
theorem emissionRatioCertificate :
    fluxResidual (1/16) (588/10000) < 0 ∧
    0 < fluxResidual (1/16) (590/10000) ∧
    fluxResidual (1/4) (2016/10000) < 0 ∧
    0 < fluxResidual (1/4) (2018/10000) ∧
    (10094/10000 : Rat)^4 * (1 - (2016/10000 : Rat)^2) <
      1 - (590/10000 : Rat)^2 := by
  decide

#print axioms emissionRatioCertificate
end ClockMeasurement
