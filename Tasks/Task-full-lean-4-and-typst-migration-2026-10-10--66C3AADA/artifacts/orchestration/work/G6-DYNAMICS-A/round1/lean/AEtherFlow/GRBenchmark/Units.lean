import Init

namespace AEtherFlow.GRBenchmark.Units

/-- Exponents of length, mass and time in the length-coordinate convention. -/
structure Dimension where
  length : Int
  mass : Int
  time : Int
  deriving DecidableEq

def multiply (a b : Dimension) : Dimension :=
  ⟨a.length + b.length, a.mass + b.mass, a.time + b.time⟩

def divide (a b : Dimension) : Dimension :=
  ⟨a.length - b.length, a.mass - b.mass, a.time - b.time⟩

def power (a : Dimension) (n : Int) : Dimension :=
  ⟨n * a.length, n * a.mass, n * a.time⟩

def speed : Dimension := ⟨1, 0, -1⟩
def gravitationalConstant : Dimension := ⟨3, -1, -2⟩
def fourVolume : Dimension := ⟨4, 0, 0⟩
def curvature : Dimension := ⟨-2, 0, 0⟩
def action : Dimension := ⟨2, 1, -1⟩
def massDensity : Dimension := ⟨-3, 1, 0⟩
def physicalStress : Dimension := ⟨-1, 1, -2⟩

theorem gravitational_action_dimension :
    multiply (divide (power speed 3) gravitationalConstant) (multiply fourVolume curvature)
      = action := by decide

theorem matter_action_dimension :
    multiply (divide physicalStress speed) fourVolume = action := by decide

theorem einstein_equation_dimension :
    multiply (divide gravitationalConstant (power speed 4)) physicalStress = curvature := by decide

theorem fluid_energy_density_dimension :
    multiply massDensity (power speed 2) = physicalStress := by decide

theorem vacuum_density_dimension :
    divide (multiply curvature (power speed 2)) gravitationalConstant = massDensity := by decide

end AEtherFlow.GRBenchmark.Units
