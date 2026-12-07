import Mathlib.Algebra.Group.Defs

namespace AEtherFlow.GRBenchmark.Curvature

/-- Ordered curvature operator on vector fields. The bracket term records
noncoordinate directions. The Geometry convention is R(X,Y)Z with X,Y in
the last two component indices, and Z in the contracted second index. -/
def ordered {V : Type*} [Sub V] (covariantDerivative bracket : V → V → V)
    (X Y Z : V) : V :=
  covariantDerivative X (covariantDerivative Y Z) -
  covariantDerivative Y (covariantDerivative X Z) -
  covariantDerivative (bracket X Y) Z

end AEtherFlow.GRBenchmark.Curvature
