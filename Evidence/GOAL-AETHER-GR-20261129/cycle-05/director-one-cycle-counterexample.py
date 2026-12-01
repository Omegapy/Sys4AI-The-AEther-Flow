"""Check how a detuned dial distributes its ticks inside one nominal period."""

from fractions import Fraction as Q
from math import pi, sin
import json


ratio = Q(513, 256)
mark = -Q(1, 256)
half_window = Q(1, 26)
phase_start = Q(1, 4)
phase_stop = phase_start + Q(513, 4)


def shifted_dial(cycles):
    def sine_turns(turns):
        return sin(2 * pi * float(turns % 1))

    return (3 * sine_turns(cycles) - sine_turns(ratio * cycles) / float(ratio)) / 4 - float(mark)


def upward_root(center):
    low = center - half_window
    high = center + half_window
    assert shifted_dial(low) < 0 < shifted_dial(high)
    for _ in range(48):
        mid = (low + high) / 2
        if shifted_dial(mid) < 0:
            low = mid
        else:
            high = mid
    return float((low + high) / 2)


def main():
    # The actual signs below follow from strict bounds and do not use bisection.
    assert ratio - 2 == Q(1, 256) and abs(mark) <= Q(1, 20)
    fast_phase = {n: (ratio * n) % 1 for n in (1, 2, 126, 127)}
    assert fast_phase[1] + fast_phase[127] == Q(1, 2)
    assert fast_phase[2] + fast_phase[126] == Q(1, 2)
    upper_pi = Q(22, 7)
    small_sine_upper = upper_pi / 128
    large_sine_lower = Q(3, 64) - (upper_pi / 64) ** 3 / 6
    scaled_mark = -4 * ratio * mark
    assert small_sine_upper < scaled_mark < large_sine_lower

    # Recheck strip isolation with this mark and ratio.
    boundary_angle_upper = upper_pi / 13
    edge_sine_lower = Q(3, 13) - boundary_angle_upper ** 3 / 6
    assert (4 * abs(mark) + 1 / ratio) / 3 < edge_sine_lower
    assert 1 - boundary_angle_upper ** 2 / 2 > Q(1, 2)

    # At integers the slow mode vanishes, leaving minus the fast sine.
    # Each sign locates that integer's unique upward root to one side.
    signs = {1: 1, 2: -1, 126: -1, 127: 1}
    counts = {f"({n},{n + 1})": int(signs[n] < 0) + int(signs[n + 1] > 0) for n in (1, 126)}
    assert counts == {"(1,2)": 0, "(126,127)": 2}
    assert half_window < phase_start < 1 - half_window
    assert 128 + half_window < phase_stop < 129 - half_window
    roots = {str(n): upward_root(n) for n in sorted(signs)}
    assert roots["1"] < 1 < 2 < roots["2"] < roots["126"]
    assert 126 < roots["126"] < roots["127"] < 127

    print(json.dumps({
        "frequency_ratio": str(ratio),
        "threshold": str(mark),
        "minimal_run_phase": [str(phase_start), str(phase_stop)],
        "upward_count_over_full_run": 128,
        "counts_in_open_one_turn_intervals": counts,
        "integer_dial_minus_mark_signs": signs,
        "strict_sine_controls": [str(small_sine_upper), str(scaled_mark), str(large_sine_lower)],
        "illustrative_upward_root_cycles": roots,
    }, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
