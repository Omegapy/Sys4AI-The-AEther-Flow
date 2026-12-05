"""Test differentiability at vacuum using three finite-momentum affine rays."""
import json
import sympy as sp

a, c = sp.symbols("a c", positive=True)
chi_time = sp.symbols("chi_time", real=True)
curvature = a * sp.eye(4)
current = sp.Matrix([c*a, 0, 0, 0])
lorentz = sp.diag(-1, 1, 1, 1)

# Fix the zero-field seed and mu=2. The density is weight one.
det_root = sp.sqrt(curvature.det())
contraction = (current.T * curvature * current)[0]
density = -contraction / det_root
momentum = -density * (curvature.inv() - 2*current*current.T/contraction)
metric = sp.sqrt(-momentum.det()) * momentum.inv()
assert sp.simplify(density + c**2*a) == 0
assert sp.simplify(sp.trace(momentum*curvature) + 2*density) == 0
assert momentum == c**2*lorentz
assert metric == c**2*lorentz

# An ambient differential at the origin must act linearly on (I,c e_0).
# A fixed current-potential term contributes a linear function of c.
slopes = [sp.simplify((density/a).subs(c, speed)) for speed in (1, 2, 3)]
bulk_slopes = [sp.simplify(((density+current[0]*chi_time)/a).subs(c, speed)) for speed in (1, 2, 3)]
def second_difference(values):
    return sp.simplify(values[2] - 2*values[1] + values[0])

assert slopes == [-1, -4, -9]
assert second_difference(slopes) == second_difference(bulk_slopes) == -2
print(json.dumps({
    "model": "zero-field affine seed, mu=2, K=a I, J=c a e_0, a decreases to zero",
    "tested_c": [1, 2, 3],
    "action_density": "-c^2 a",
    "curvature_momentum_and_metric": "c^2 diag(-1,1,1,1)",
    "fixed_marking": "same local frame and potential covector, no varying units",
    "limiting_action_values": [0, 0, 0],
    "directional_slopes": [int(value) for value in slopes],
    "second_difference": int(second_difference(slopes)),
    "with_fixed_current_potential_second_difference": int(second_difference(bulk_slopes)),
    "conclusion": "No ambient differentiable extension at the joint origin agrees with the density on a domain containing these three rays. Their bounded momenta permit the common zero limiting value.",
    "scope": "Pointwise off-shell in one fixed coordinate chart. The three rays do not assert solution-family multiplicity or infer a material observation at vacuum."
}, indent=2))
