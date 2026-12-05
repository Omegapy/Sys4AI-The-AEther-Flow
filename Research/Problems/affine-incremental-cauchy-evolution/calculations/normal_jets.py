"""Exact normal-jet symbols at a point in an adapted orthonormal Lorentz frame."""
from fractions import Fraction
from itertools import combinations_with_replacement, product
import json


def rank(rows):
    remaining = [list(map(Fraction, row)) for row in rows]
    row = 0
    for column in range(len(remaining[0])):
        pivot = next((i for i in range(row, len(remaining)) if remaining[i][column]), None)
        if pivot is None:
            continue
        remaining[row], remaining[pivot] = remaining[pivot], remaining[row]
        for i in range(row + 1, len(remaining)):
            if remaining[i][column]:
                factor = remaining[i][column] / remaining[row][column]
                remaining[i] = [x - factor * y for x, y in zip(remaining[i], remaining[row])]
        row += 1
        if row == len(remaining):
            break
    return row


def compose(left, right):
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*right)] for row in left]


def main():
    indices = range(4)
    pairs = list(combinations_with_replacement(indices, 2))
    connection = [(a, b, c) for a in indices for b, c in pairs]
    diag = (-1, 1, 1, 1)

    # The spatial connection and its tangential derivatives are held fixed.
    def w(which, a, b, c):
        return int(which == (a, min(b, c), max(b, c)))

    def ricci(which, b, c):
        trace = sum(w(which, a, b, a) for a in indices)
        return w(which, 0, b, c) - int(c == 0) * trace

    full = [[ricci(slot, b, c) for slot in connection] for b, c in product(indices, repeat=2)]
    symmetric = [[Fraction(ricci(slot, b, c) + ricci(slot, c, b), 2)
                  for slot in connection] for b, c in pairs]
    gauge = [[sum(diag[i] * w(slot, a, i, i) for i in indices) for slot in connection] for a in indices]

    # M is the second pure time derivative of the metric; all other second jets are fixed.
    def metric_entry(pair, b, c):
        return int(pair == (min(b, c), max(b, c)))

    def lift(slot, pair):
        a, b, c = slot
        value = (int(b == 0) * metric_entry(pair, a, c)
                 + int(c == 0) * metric_entry(pair, a, b)
                 - int(a == 0) * metric_entry(pair, b, c))
        return Fraction(diag[a] * value, 2)

    lifted = [[lift(slot, pair) for pair in pairs] for slot in connection]
    shear = [w(slot, 1, 2, 2) for slot in connection]
    assert all(sum(x * y for x, y in zip(row, shear)) == 0 for row in full)
    augmented = [row + [s] for row, s in zip(lifted, shear)]
    results = {
        "free_torsion_free_normal_connection_components": len(connection),
        "rank_full_Ricci": rank(full),
        "rank_symmetric_Ricci": rank(symmetric),
        "rank_second_metric_jet_lift": rank(lifted),
        "rank_full_Ricci_on_metric_lift": rank(compose(full, lifted)),
        "rank_symmetric_Ricci_on_metric_lift": rank(compose(symmetric, lifted)),
        "rank_Ricci_and_normal_wave_gauge_on_metric_lift": rank(compose(full + gauge, lifted)),
        "rank_metric_lift_with_single_Ricci_invisible_shear": rank(augmented),
    }
    assert tuple(results.values()) == (40, 13, 10, 10, 6, 6, 10, 11)
    print(json.dumps(results, sort_keys=True))


if __name__ == "__main__":
    main()
