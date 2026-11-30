import AEtherFlow.GRBenchmark.VacuumObserverBoost

/-! Project-side audit of the byte-identical portable module in the observer-flow study.
The study replay compiles that module into a temporary Lean search root before reading this entry.
-/

#check AEtherFlow.GRBenchmark.VacuumObserverBoost.noTimelikeFixedBoost
#print axioms AEtherFlow.GRBenchmark.VacuumObserverBoost.noTimelikeFixedBoost
