"""Replay the diagonal symmetry test over exact fractions. Python 3 standard library."""
from fractions import Fraction as Q
from itertools import permutations
from math import prod
import json


def diagonal(entries):
    return [[entry if row == column else Q(0) for column in range(len(entries))]
            for row, entry in enumerate(entries)]


def determinant(matrix):
    """Leibniz formula, used only for four rows and three-row control blocks."""
    size = len(matrix)
    total = Q(0)
    for perm in permutations(range(size)):
        inversions = sum(perm[i] > perm[j] for i in range(size) for j in range(i + 1, size))
        total += (-1)**inversions * prod(matrix[i][j] for i, j in enumerate(perm))
    return total


def pullback(diagonal_map, form):
    return [[left * form[i][j] * right for j, right in enumerate(diagonal_map)]
            for i, left in enumerate(diagonal_map)]


def quadratic(form, vector):
    return sum(vector[i] * entry * vector[j]
               for i, row in enumerate(form) for j, entry in enumerate(row))


def replay():
    d = (Q(1), Q(2), Q(2), Q(1, 4))
    assert d[0] == 1 and prod(d) == determinant(diagonal(d)) == 1
    weights = [[a*b for b in d] for a in d]
    surviving = [(i, j) for i, row in enumerate(weights)
                 for j, value in enumerate(row) if value == 1]
    assert surviving == [(0, 0)]

    # A nonzero determinant requires at least one supported permutation.
    # Any nonzero entry would put the multiplier among these exact weights.
    multipliers = sorted({value for row in weights for value in row})
    matchings = {str(scale): sum(all(weights[i][j] == scale for i, j in enumerate(perm))
                                 for perm in permutations(range(4)))
                 for scale in multipliers}
    assert all(count == 0 for count in matchings.values())

    # A different stretch with reciprocal weights admits a Lorentzian form.
    mild = (Q(1), Q(2), Q(1, 2), Q(1))
    paired = [[Q(x) for x in row] for row in
              [(1, 0, 0, 0), (0, 0, 1, 0), (0, 1, 0, 0), (0, 0, 0, 1)]]
    assert determinant(paired) == -1 and pullback(mild, paired) == paired
    assert quadratic(paired, (0, 1, -1, 0)) == -2
    assert quadratic(paired, (0, 1, 1, 0)) == 2

    # Equal clock, spatial volume and metric determinant allow different cones.
    first_ruler = diagonal([Q(1), Q(1), Q(1)])
    second_ruler = diagonal([Q(4), Q(1, 4), Q(1)])
    assert determinant(first_ruler) == determinant(second_ruler) == 1
    first_metric = diagonal([Q(-1), Q(1), Q(1), Q(1)])
    second_metric = diagonal([Q(-1), Q(4), Q(1, 4), Q(1)])
    assert determinant(first_metric) == determinant(second_metric) == -1
    ray = (1, 1, 0, 0)
    assert quadratic(first_metric, ray) == 0 and quadratic(second_metric, ray) == 3
    assert pullback(d, first_metric) != first_metric
    assert pullback(d[1:], first_ruler) != first_ruler

    return {
        'diagonal': list(map(str, d)),
        'entry_weights': [list(map(str, row)) for row in weights],
        'invariant_entries_at_unit_scale': surviving,
        'permutation_counts_by_multiplier': matchings,
        'reciprocal_stretch_control': {'determinant': str(determinant(paired)),
                                       'preserved': True},
        'fixed_volume_ruler_control': {'metric_determinants': ['-1', '-1'],
                                       'same_vector_squared_norms': ['0', '3']},
    }


if __name__ == '__main__':
    print(json.dumps(replay(), indent=2))
