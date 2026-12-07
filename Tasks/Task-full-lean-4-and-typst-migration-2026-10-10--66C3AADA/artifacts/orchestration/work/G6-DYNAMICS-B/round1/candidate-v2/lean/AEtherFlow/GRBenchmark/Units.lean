import Mathlib.Data.Int.Basic

namespace AEtherFlow.GRBenchmark.Units

/-- Exponents of mass, length, and time. Values describe dimensions. -/
structure Dimension where
  mass : ℤ
  length : ℤ
  time : ℤ
  deriving DecidableEq

def product (a b : Dimension) : Dimension :=
  ⟨a.mass + b.mass, a.length + b.length, a.time + b.time⟩

def quotient (a b : Dimension) : Dimension :=
  ⟨a.mass - b.mass, a.length - b.length, a.time - b.time⟩

def power (a : Dimension) (n : ℤ) : Dimension :=
  ⟨n * a.mass, n * a.length, n * a.time⟩

def lightSpeed : Dimension := ⟨0, 1, -1⟩
def gravitationalConstant : Dimension := ⟨-1, 3, -2⟩
def curvature : Dimension := ⟨0, -2, 0⟩
def coordinateVolume : Dimension := ⟨0, 4, 0⟩
def action : Dimension := ⟨1, 2, -1⟩
def massDensity : Dimension := ⟨1, -3, 0⟩
def stress : Dimension := ⟨1, -1, -2⟩
def acceleration : Dimension := ⟨0, 1, -2⟩

theorem gravitational_action_dimension :
    product (quotient (power lightSpeed 3) gravitationalConstant)
      (product coordinateVolume curvature) = action := by
  decide

theorem stress_variation_dimension :
    product lightSpeed (quotient action coordinateVolume) = stress := by
  decide

theorem mass_density_energy_dimension :
    product massDensity (power lightSpeed 2) = stress := by
  decide

theorem field_coupling_dimension :
    product (quotient gravitationalConstant (power lightSpeed 4)) stress = curvature := by
  decide

theorem vacuum_mass_density_dimension :
    quotient (product curvature (power lightSpeed 2)) gravitationalConstant = massDensity := by
  decide

theorem weak_acceleration_remainder_dimension :
    quotient (power lightSpeed 2) ⟨0, 1, 0⟩ = acceleration := by
  decide

end AEtherFlow.GRBenchmark.Units
