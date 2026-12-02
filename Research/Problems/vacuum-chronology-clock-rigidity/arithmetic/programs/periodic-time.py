"""Exact samples for the referee's counterexample on the unit time cylinder."""

from fractions import Fraction as Q
import json
from math import ceil


def squared_interval(vector):
    time, *space = vector
    return -time**2 + sum(value**2 for value in space)


def dilation(event):
    time, x, y, z = event
    return time, 2*x, y, z


def future_lift(p, q):
    """The L1 bound supplies one timelike lift for every rational event pair."""
    dt = q[0] % 1 - p[0] % 1
    displacement = tuple(b - a for a, b in zip(p[1:], q[1:]))
    winding = 2 + ceil(sum(abs(a) for a in displacement))
    lifted_time = dt + winding
    assert lifted_time > sum(abs(a) for a in displacement)
    assert squared_interval((lifted_time, *displacement)) < 0
    return winding


def main():
    times = [Q(n, 13) for n in (1, 3, 6, 10)]
    samples = [(s, 0, 0, 0) for s in times]
    assert [dilation(p) for p in samples] == samples
    lengths = [b-a for a, b in zip(times, times[1:])]
    assert lengths == [Q(2, 13), Q(3, 13), Q(4, 13)]
    assert squared_interval((1, 0, 0, 0)) == -1
    # The fixed geodesic segment has the same unit timelike tangent everywhere.
    assert dilation((1, 0, 0, 0)) == (1, 0, 0, 0)
    ex = (0, 1, 0, 0)
    assert (squared_interval(ex), squared_interval(dilation(ex))) == (1, 4)
    # The relation can survive even when this particular local timelike vector
    # becomes spacelike. A suitably winding curve still connects the images.
    v = (1, Q(3, 4), 0, 0)
    assert (squared_interval(v), squared_interval(dilation(v))) == (Q(-7, 16), Q(5, 4))
    samples.append((Q(1, 30), Q(37, 2), Q(-19, 3), 5))
    count = 0
    for p in samples:
        for q in samples:
            future_lift(p, q)
            future_lift(dilation(p), dilation(q))
            count += 1
    print(json.dumps({
        "marks": list(map(str, times)), "equal_proper_lengths": list(map(str, lengths)),
        "source_and_target_directions_ex": [1, 4],
        "timelike_tangent_before_and_after": ["-7/16", "5/4"],
        "event_pairs_in_each_representation": count,
        "scope": "The displayed L1 bound applies to every lift. Finite samples check its implementation.",
    }, indent=2))


if __name__ == "__main__":
    main()
