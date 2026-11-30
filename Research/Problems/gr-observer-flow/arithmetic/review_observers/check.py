"""Independent exact checks for the observer candidate (standard-library Python 3).

Run with the project .venv/bin/python -B from any directory. In addition to
independent checks, compare the registered solver's output with its stored JSON.
"""
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import subprocess
import sys

indices = range(4)
def matrix(function):
    return [[function(i, j) for j in indices] for i in indices]

def mul(a, b):
    return matrix(lambda i, j: sum(a[i][k] * b[k][j] for k in indices))

def action(a, u):
    return [sum(a[i][j] * u[j] for j in indices) for i in indices]

def diagonal(values):
    return matrix(lambda i, j: values[i] if i == j else F(0))

def trans(a):
    return matrix(lambda i, j: a[j][i])

def trace(a):
    return sum(a[i][i] for i in indices)

def metric(u, v):
    return -u[0] * v[0] + sum(u[i] * v[i] for i in range(1, 4))

def boost(axis, c, s):
    def entry(i, j):
        if i in (0, axis) and j in (0, axis):
            return c if i == j else s
        return F(i == j)
    return matrix(entry)

def future_unit(v):
    norm_square = -metric(v, v)
    # Our examples have exact rational square roots.
    from math import isqrt
    norm = F(isqrt(norm_square.numerator), isqrt(norm_square.denominator))
    assert v[0] > 0 and norm ** 2 == norm_square > 0
    return [x / norm for x in v]

def projector(a):
    scalar = trace(a) / 4
    s = matrix(lambda i, j: a[i][j] - scalar * (i == j))
    ss = mul(s, s)
    j2, j3 = trace(ss), trace(mul(ss, s))
    if j2 == 0:
        return None
    h = -2 * j3 / j2
    return h, matrix(lambda i, j: F(i == j, 4) - s[i][j] / h)

# Direct null basis of the candidate. The form has g_rs = g_sr = -1/2.
g_null = matrix(lambda i, j: -F(1, 2) if {i, j} == {0, 1} else F(i == j and i >= 2))
b_null = diagonal([F(2), F(1, 2), F(1), F(1)])
assert mul(mul(trans(b_null), g_null), b_null) == g_null
assert [b_null[i][i] == 1 for i in indices] == [False, False, True, True]
assert all(b_null[i][i] > 0 for i in (0, 1))
assert [-g_null[0][1] * 2, g_null[2][2], g_null[3][3]] == [1, 1, 1]

# Two non-collinear boosts and a non-unit future probe test covariance and sign.
g = diagonal(list(map(F, [-1, 1, 1, 1])))
p0 = diagonal(list(map(F, [1, 0, 0, 0])))
bx = boost(1, F(5, 3), F(4, 3))
bz = boost(3, F(17, 15), F(8, 15))
b = mul(bx, bz)
inverse = mul(mul(g, trans(b)), g)
assert mul(mul(trans(b), g), b) == g
expected = mul(mul(b, p0), inverse)
w = [b[i][0] for i in indices]
assert metric(w, w) == -1 and w[0] > 0
probe = [F(7), F(2), F(0), F(1)]
assert future_unit(action(expected, probe)) == w
assert future_unit(action(expected, [4 * t for t in w])) == w
off_rest = [F(5, 4), F(3, 4), F(0), F(0)]
assert metric(off_rest, off_rest) == -1
coupling = F(11, 7)
for rho, p in [(F(5), F(2)), (F(2), -F(5)), (F(3), -F(3)), (F(0), F(0))]:
    a = mul(mul(b, diagonal([-rho, p, p, p])), inverse)
    curvature = matrix(lambda i, j: coupling * a[i][j])
    if rho + p:
        assert projector(a) == (rho + p, expected)
        assert projector(curvature) == (coupling * (rho + p), expected)
    else:
        assert a == diagonal([p] * 4)
        assert projector(a) is None and projector(curvature) is None
    for v in (w, off_rest):
        av = action(a, v)
        energy = metric(v, av)
        q = [-av[i] - energy * v[i] for i in indices]
        assert metric(v, q) == 0
        assert (q == [0] * 4) == (v == w or rho + p == 0)

# Independent radiation calculation with the flat-to-conformal Ricci identity.
# For sigma=log(eta/L) the coefficients below are exactly eta*d sigma and
# eta^2*d^2 sigma. Cancelling these common weights works for all eta,L>0.
grad = [F(1), F(0), F(0), F(0)]
hessian = diagonal([F(-1), F(0), F(0), F(0)])
box = trace(mul(g, hessian))
grad_norm = metric(grad, grad)
ric = matrix(lambda i,j: -2*hessian[i][j] - g[i][j]*box
             + 2*(grad[i]*grad[j] - g[i][j]*grad_norm))
assert ric == diagonal([3, 1, 1, 1])
ricci_scalar_coefficient = trace(mul(g, ric))
assert ricci_scalar_coefficient == 0
einstein = matrix(lambda i,j: ric[i][j] - g[i][j]*ricci_scalar_coefficient/2)
# Lower stress as kappa*eta^2*T_ab, using rho and p coefficients 3 and 1.
stress = matrix(lambda i,j: 4*F(i == 0 and j == 0) + g[i][j])
assert einstein == stress
assert projector(mul(g, einstein)) == (4, p0)
assert -4 * 3 + 3 * (3 + 1) == 0
# Cross-check in cosmic proper time t=eta^2/(2L). b(t) is proportional to
# t^(1/2); H=1/(2t). The flat Friedmann equations give the coefficients of
# 1/t^2 in kappa*rho and kappa*p independently of L.
alpha = F(1, 2)
rho_c = 3 * alpha**2
p_c = 2*alpha - 3*alpha**2
assert (rho_c,p_c) == (F(3,4),F(1,4))
assert (4*rho_c,4*p_c) == (3,1)

# The chronology paragraph uses isometric neighborhoods. An unrestricted
# covering local isometry R -> R/Z in the x direction does not reflect
# chronology for arbitrary fixed lifts; check the explicit pair's intervals.
assert -1 + 2**2 == 3 and -1 + (2 % 1)**2 == -1

here = Path(__file__).resolve().parent
candidate = here.parent / "observers"
actual = subprocess.check_output([sys.executable, "-B", str(candidate / "check.py")])
stored = (candidate / "exact-results.json").read_bytes()
assert json.loads(actual) == json.loads(stored)
normalized = (json.dumps(json.loads(actual), indent=2, sort_keys=True) + "\n").encode()
assert normalized == stored
print(json.dumps({
    "status": "passed", "arithmetic": "fractions.Fraction",
    "null_fixed_plane_metric": [1, 1], "two_boost_rest_direction": list(map(str,w)),
    "signed_enthalpies": ["7", "-3", "0 with p=-3", "0 in vacuum"],
    "conformal_Ricci_diagonal_in_units_of_eta^-2": [int(ric[i][i]) for i in indices],
    "all_16_Einstein_components_equal": True, "Ricci_scalar": 0,
    "cosmic_kappa_rho_t^2": str(rho_c), "cosmic_kappa_p_t^2": str(p_c),
    "future_unit_field": "a^-1 partial_eta", "continuity_residual": 0,
    "spatial_cover_example_squared_intervals": [3,-1], "solver_check_exit": 0,
    "solver_parsed_equal": True, "solver_sha256_canonical_sorted_keys_matches": True,
    "solver_stdout_sha256": hashlib.sha256(actual).hexdigest(),
    "solver_stored_sha256": hashlib.sha256(stored).hexdigest(),
}, indent=2, sort_keys=True))

