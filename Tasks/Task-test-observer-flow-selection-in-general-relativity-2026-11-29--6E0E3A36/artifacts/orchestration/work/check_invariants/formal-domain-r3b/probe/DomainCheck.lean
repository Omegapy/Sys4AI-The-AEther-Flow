import AEtherFlow.GRBenchmark.VacuumObserverBoost

example : ∀ (a b y z : ℝ), y*y + z*z < a*b →
    (a+a, b/2, y, z) ≠ (a,b,y,z) :=
  AEtherFlow.GRBenchmark.VacuumObserverBoost.noTimelikeFixedBoost

#print axioms AEtherFlow.GRBenchmark.VacuumObserverBoost.noTimelikeFixedBoost
