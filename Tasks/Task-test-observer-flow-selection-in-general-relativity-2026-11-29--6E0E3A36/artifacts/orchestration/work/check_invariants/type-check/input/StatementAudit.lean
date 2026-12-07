import NullBoost

-- The target is restated over all real components with the norm expanded.
example : ∀ a b y z : ℝ, 2 * a = a → b / 2 = b → 0 ≤ -a * b + y^2 + z^2 :=
  GRObserverCandidate.boost_fixed_nonnegative

#check @GRObserverCandidate.boost_fixed_nonnegative
#print GRObserverCandidate.minkowskiNullNorm
#print axioms GRObserverCandidate.boost_fixed_nonnegative
