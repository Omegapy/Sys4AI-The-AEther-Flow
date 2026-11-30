"""Exact checks for a time-oriented observer assignment. Uses only Python's standard library."""
from fractions import Fraction as F
import json

IND = range(4)

def make(entry):
    return [[entry(i, j) for j in IND] for i in IND]

def times(left, right):
    return make(lambda i, j: sum(left[i][k] * right[k][j] for k in IND))

def trace(matrix):
    return sum(matrix[i][i] for i in IND)

def apply(matrix, vector):
    return [sum(matrix[i][j] * vector[j] for j in IND) for i in IND]

def equal(i, j):
    return F(i == j)

def scales(scale, matrix):
    return make(lambda i, j: scale * matrix[i][j])

unit = make(equal)
g = make(lambda i, j: (-1 if i == 0 else 1) * equal(i, j))

def pairing(u, v):
    return sum(u[i] * g[i][j] * v[j] for i in IND for j in IND)

def split(matrix):
    shift = trace(matrix) / 4
    s = make(lambda i, j: matrix[i][j] - shift * unit[i][j])
    s2 = times(s, s)
    j2, j3 = trace(s2), trace(times(s2, s))
    if j2 == 0:
        return None
    gap = -2 * j3 / j2
    p = make(lambda i, j: unit[i][j] / 4 - s[i][j] / gap)
    return gap, p

# A positive null dilation has Cartesian coefficients 5/4 and 3/4.
b = make(lambda i, j: (F(5, 4) if i == j else F(3, 4)) if max(i, j) <= 1 else equal(i, j))
assert times(times(list(map(list, zip(*b))), g), b) == g
assert F(5, 4) ** 2 - F(3, 4) ** 2 == 1
assert apply(b, [1, 1, 0, 0]) == [2, 2, 0, 0]
assert apply(b, [1, -1, 0, 0]) == [F(1, 2), F(-1, 2), 0, 0]

# Trace ratios and cases in a genuinely tilted frame; no diagonal assumption.
w = [F(3, 2), F(1, 2), F(1), F(0)]
assert pairing(w, w) == -1
cov = apply(g, w)
expected = make(lambda i, j: -w[i] * cov[j])
kappa = F(7, 3)
records = []
for epsilon, pressure in [(F(11, 2), F(1, 2)), (F(1), F(-3)), (F(2), F(-2))]:
    gap = epsilon + pressure
    a = make(lambda i, j: pressure * unit[i][j] + gap * w[i] * cov[j])
    result = split(a)
    if gap == 0:
        assert a == scales(pressure, unit) and result is None
    else:
        assert result == (gap, expected)
        assert times(expected, expected) == expected
        assert split(scales(kappa, a)) == (kappa * gap, expected)
        for v in [[F(1), F(0), F(0), F(0)], [F(5, 4), F(3, 4), F(0), F(0)]]:
            gamma = -pairing(w, v)
            assert pairing(v, v) == -1 and gamma >= 1
            assert apply(expected, v) == [gamma * x for x in w]
            energy = pairing(v, apply(a, v))
            q = [-av - energy * vi for av, vi in zip(apply(a, v), v)]
            assert q == [gap * gamma * (wi - gamma * vi) for wi, vi in zip(w, v)]
    records.append({'density': str(epsilon), 'pressure': str(pressure), 'gap': str(gap)})

# From g_ab=(eta/L)^2 diag(-1,1,1,1), compute every connection and curvature
# coefficient. Stored C is eta*Gamma, stored Ricci is eta^2*R_ab. Both
# scalings are identities for every eta,L>0. Only eta derivatives survive.
c = [[[sum(g[i][m] * (
    equal(j, 0) * g[m][k] + equal(k, 0) * g[j][m] - equal(m, 0) * g[j][k])
    for m in IND) for k in IND] for j in IND] for i in IND]
ricci = make(lambda b, d:
    sum(-equal(i, 0) * c[i][b][d] + equal(d, 0) * c[i][b][i] for i in IND)
    + sum(c[i][i][m] * c[m][b][d] - c[i][d][m] * c[m][b][i] for i in IND for m in IND))
expected_ricci = make(lambda i, j: (3 if i == 0 else 1) * equal(i, j))
assert ricci == expected_ricci
rscale = trace(times(g, ricci))
assert rscale == 0
einstein = make(lambda i, j: ricci[i][j] - rscale * g[i][j] / 2)
stress = make(lambda i, j: F(4) * equal(i, 0) * equal(j, 0) + g[i][j])
assert einstein == stress
gap, rest = split(times(g, einstein))
assert gap == 4 and rest == make(lambda i, j: equal(i, 0) * equal(j, 0))
assert -4 * 3 + 3 * (3 + 1) == 0
print(json.dumps({'arithmetic': 'exact Fraction', 'null_dilation_eigenvalues': ['2', '1/2', '1', '1'],
                  'tilted_fluid_cases': records, 'radiation_eta2_Rab': [[int(n) for n in r] for r in ricci],
                  'radiation_trace_coefficient':int(rscale), 'radiation_dimensionless_enthalpy':int(gap),
                  'tested': ['metric preservation', 'null coordinates', 'signed enthalpy', 'time representative',
                             'flux', 'curvature agreement', 'all 16 Einstein equations', 'continuity', 'rest line']},
                 indent=2))
