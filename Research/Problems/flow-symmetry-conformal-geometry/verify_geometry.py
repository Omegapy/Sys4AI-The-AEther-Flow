"""Exact rational controls for the regular-flow naturality candidate.

Run with Python 3. The output is JSON and uses strings for rational scalars.
"""

from fractions import Fraction as Q
from itertools import permutations
import json
from math import prod


def identity(n):
    return tuple(tuple(Q(i == j) for j in range(n)) for i in range(n))


def diagonal(entries):
    return tuple(tuple(x if i == j else Q(0) for j in range(len(entries)))
                 for i, x in enumerate(entries))


def transpose(a):
    return tuple(zip(*a))


def dot(u, v):
    assert len(u) == len(v)
    return sum((x * y for x, y in zip(u, v)), Q(0))


def multiply(a, b):
    cols = transpose(b)
    return tuple(tuple(dot(row, col) for col in cols) for row in a)


def determinant(a):
    n = len(a)
    assert all(len(row) == n for row in a)
    total = Q(0)
    for p in permutations(range(n)):
        inversions = sum(p[i] > p[j] for i in range(n) for j in range(i + 1, n))
        total += (-1) ** inversions * prod(a[i][p[i]] for i in range(n))
    return total


def pull(a, h):
    return multiply(multiply(transpose(a), h), a)


def project(x, tau):
    assert dot(x, tau) == 1
    return tuple(tuple(Q(i == j) - xi * tj for j, tj in enumerate(tau))
                 for i, xi in enumerate(x))


def control_metric(x, tau, spatial_extension, speed):
    assert speed > 0
    spatial = pull(project(x, tau), spatial_extension)
    return tuple(tuple(spatial[i][j] - speed ** 2 * tau[i] * tau[j]
                       for j in range(4)) for i in range(4))


def pairing(g, u, v):
    return dot(u, tuple(dot(row, v) for row in g))


def main():
    factors = (Q(1), Q(2), Q(2), Q(1, 4))
    d = diagonal(factors)
    x = (Q(1), Q(0), Q(0), Q(0))
    tau = x
    assert tuple(dot(row, x) for row in d) == x
    assert multiply((tau,), d)[0] == tau
    assert determinant(d) == 1

    # Check all sixteen matrix units before specializing to symmetric forms.
    weights = tuple(tuple(factors[i] * factors[j] for j in range(4)) for i in range(4))
    for i in range(4):
        for j in range(4):
            unit = tuple(tuple(Q(r == i and s == j) for s in range(4)) for r in range(4))
            expected = tuple(tuple(weights[i][j] * v for v in row) for row in unit)
            assert pull(d, unit) == expected

    # Each nonzero eigentensor entry needs the same weight lambda. A zero row
    # invalidates every determinant monomial, including cross-term matchings.
    zero_rows = {}
    for scale in sorted({v for row in weights for v in row}):
        absent = [i for i, row in enumerate(weights) if scale not in row]
        matchings = [p for p in permutations(range(4)) if
                     all(weights[i][p[i]] == scale for i in range(4))]
        assert absent and not matchings
        zero_rows[str(scale)] = absent
    assert [(i, j) for i in range(4) for j in range(4) if weights[i][j] == 1] == [(0, 0)]

    # Two spatial rulers have equal determinant and different cones at one event.
    flat = diagonal((-1, 1, 1, 1))
    changed = pull(d, flat)
    light = (1, 1, 0, 0)
    assert determinant(changed) == determinant(flat) == -1
    assert pairing(flat, light, light) == 0 and pairing(changed, light, light) == 3

    # A nonorthogonal relabeling changes X and tau at once. The positive
    # construction must commute with it. Off-kernel entries are arbitrary.
    a = ((1, 1, 0, 0), (0, 1, 0, 0), (1, 0, 1, 0), (0, 0, 1, 1))
    inv = ((1, -1, 0, 0), (0, 1, 0, 0), (-1, 1, 1, 0), (1, -1, -1, 1))
    assert multiply(a, inv) == multiply(inv, a) == identity(4)
    b = ((7, 2, -3, 1), (2, 2, 1, 0), (-3, 1, 3, 1), (1, 0, 1, 2))
    speed = Q(3, 2)
    minors = [determinant(tuple(tuple(b[i][j] for j in range(1, k + 1))
                                for i in range(1, k + 1))) for k in range(1, 4)]
    assert minors == [2, 5, 8]
    g = control_metric(x, tau, b, speed)
    assert determinant(g) == -18 and pairing(g, x, x) == -speed ** 2
    other_extension = tuple(tuple(b[i][j] if i and j else 0 for j in range(4))
                            for i in range(4))
    assert control_metric(x, tau, other_extension, speed) == g
    new_x = tuple(dot(row, x) for row in a)
    new_tau = multiply((tau,), inv)[0]
    new_g = control_metric(new_x, new_tau, pull(inv, b), speed)
    assert pull(a, new_g) == g
    return {
        "source_preserved": ["vector", "clock covector", "oriented volume"],
        "determinant_D": str(determinant(d)),
        "entry_weights": [[str(v) for v in row] for row in weights],
        "zero_rows_by_possible_scale": zero_rows,
        "perfect_matchings_per_scale": {s: 0 for s in zero_rows},
        "equal_volume_metric_pair_on_test_vector": [str(pairing(form, light, light)) for form in (flat, changed)],
        "spatial_leading_minors": [str(v) for v in minors],
        "control_metric_determinant": str(determinant(g)),
        "transformed_vector": list(map(str, new_x)),
        "transformed_covector": list(map(str, new_tau)),
        "covariance_under_mixed_change_of_basis": True,
        "scope": "Exact finite controls; the smooth local argument is supplied by the manuscript.",
    }


if __name__ == "__main__":
    print(json.dumps(main(), indent=2))
