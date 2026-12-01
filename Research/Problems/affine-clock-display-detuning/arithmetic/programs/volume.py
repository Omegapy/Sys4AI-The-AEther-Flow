"""Outward rational volume-cell bounds and a uniform, two-frequency tick certificate."""
from fractions import Fraction as R
import json


def floor(value):
    return value.numerator // value.denominator


def ceil(value):
    return -floor(-value)


def formatted(value, places, upper):
    scale = 10**places
    integer = (ceil if upper else floor)(scale * value)
    sign = "-" if integer < 0 else ""
    whole, rest = divmod(abs(integer), scale)
    return f"{sign}{whole}.{rest:0{places}d}"


def bounds(pair, places=8):
    return [formatted(pair[0], places, False), formatted(pair[1], places, True)]


def f(y):
    return (y*y - 1)**2 / (y*y + 1)**3


def volume_integrals(cells=4096, scale=10**13):
    """Riemann enclosures. The only interior maximum of f is at y^2 = 5."""
    step = R(7, cells)
    t_lower = t_upper = w_lower = w_upper = 0
    left = R(1)
    f_left = f(left)
    for _ in range(cells):
        right = left + step
        f_right = f(right)
        f_low, f_high = sorted((f_left, f_right))
        if left*left <= 5 <= right*right:
            f_high = R(2, 27)
        time_low = step / (3*(right + R(1, 2)))
        time_high = step / (3*(left + R(1, 2)))
        t_lower += floor(scale * time_low)
        t_upper += ceil(scale * time_high)
        w_lower += floor(scale * time_low * f_low)
        w_upper += ceil(scale * time_high * f_high)
        left, f_left = right, f_right
    assert left == 8
    return ((R(t_lower, scale), R(t_upper, scale)),
            (R(w_lower, scale), R(w_upper, scale)))


def certificate():
    travel, deformation = volume_integrals()
    frequency_cycles = R(513, 4)
    shift = (frequency_cycles * deformation[0] / (2*travel[1]),
             frequency_cycles * deformation[1] / (2*travel[0]))
    assert R(274, 100) < shift[0] < shift[1] < R(277, 100)
    k_min = 2 - R(1, 256)
    threshold = R(1, 20)
    width = R(1, 16)
    # sin(z) >= 2z/pi for 0 <= z <= pi/2. Apply to z and its complement.
    component = 4 * width
    normal_speed_min = (3*(1-component)-1)/4
    lower_edge_gap = 3*component/4 - 1/(4*k_min) - threshold
    assert lower_edge_gap > 0 and normal_speed_min == R(5, 16)
    start_lo, start_hi = R(1, 4) - R(1, 10), R(1, 4) + R(1, 10)
    assert width < start_lo < start_hi < R(1, 2) - width
    stop_error = frequency_cycles * R(28, 27) / 2500
    shifts = dict(minimal=(0, 0), slower=(-shift[1], -shift[0]), faster=shift)
    outcomes = {}
    for mode, (d_lo, d_hi) in shifts.items():
        phase = (start_lo + frequency_cycles + d_lo - stop_error,
                 start_hi + frequency_cycles + d_hi + stop_error)
        index = floor(phase[0] - width)
        assert phase[0] > index + width
        assert phase[1] < index + 1 - width
        outcomes[mode] = dict(
            stop_phase=bounds(phase),
            lower_clearance_cycles=[formatted(phase[0]-index-width, 8, False),
                                    formatted(index+1-width-phase[1], 8, False)],
            upward_count=index)
    assert [x['upward_count'] for x in outcomes.values()] == [128, 125, 131]
    return dict(method="4096 equal rational volume cells, each outward rounded at 1e-13",
                travel_time= bounds(travel), integrated_f=bounds(deformation),
                phase_shift_cycles=bounds(shift), half_window_cycles=str(width),
                start_cycles=[str(start_lo), str(start_hi)], stop_error_cycles=str(stop_error),
                strict_edge_clearance_over_threshold=str(lower_edge_gap),
                local_normal_speed_lower_bound=str(normal_speed_min),
                proper_time_upward_velocity_lower_bound=str(normal_speed_min * R(26, 27)),
                finite_events=outcomes, f_at_reception=str(f(R(8))),
                rate_double_ratio=str((1+f(R(8))/2)/(1-f(R(8))/2)))


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
