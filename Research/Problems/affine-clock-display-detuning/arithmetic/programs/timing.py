"""Rational certificate for the detector timing budget. Run with Python 3.12.

The primitive and nominal phase were supplied in the Director's resonant work.
The decision tests here bound all detuned readings and exhibit an explicit
detuned failure when the time tolerance alone is relaxed.
"""
from fractions import Fraction as Q
import json


def atanh_bounds(x, terms=80):
    partial = sum(x ** (2*k+1) / (2*k+1) for k in range(terms))
    tail = x ** (2*terms+1) / ((2*terms+1) * (1-x*x))
    return partial, partial + tail


def atan_bounds(x, terms=80):
    partial = sum((-1)**k * x ** (2*k+1) / (2*k+1) for k in range(terms))
    nxt = partial + (-1)**terms * x ** (2*terms+1) / (2*terms+1)
    return min(partial, nxt), max(partial, nxt)


def primitive_derivative(y):
    g = 1+y*y
    return (Q(24,125)/(2*y+1) - Q(12,125)*y/g + Q(73,375)/g
            + (11*(1-y*y)+16*y)/(75*g*g)
            + (2*(1-3*y*y)-16*y)/(15*g**3))


def decimal(value, *, upper, places):
    scale = 10**places
    n = value * scale
    k = -((-n)//1) if upper else n//1
    return f"{k//scale}.{k%scale:0{places}d}"


def bounds(lo, hi, places=12):
    assert lo <= hi and lo >= 0
    return [decimal(lo, upper=False, places=places),
            decimal(hi, upper=True, places=places)]


def certificate():
    # A polynomial of degree at most six remains after multiplying the
    # derivative difference by (2y+1)(1+y^2)^3.
    for y in map(Q, range(7)):
        integrand = 2*(y*y-1)**2 / (3*(2*y+1)*(1+y*y)**3)
        assert primitive_derivative(y) == integrand
    h_lo, h_hi = atanh_bounds(Q(7,1163))
    a_lo, a_hi = atan_bounds(Q(1,2))
    b_lo, b_hi = atan_bounds(Q(1,5))
    d_lo, d_hi = atanh_bounds(Q(7,10))
    base = -Q(1309,12675)
    w_lo = base - Q(12,125)*h_hi + Q(73,375)*(a_lo+b_lo)
    w_hi = base - Q(12,125)*h_lo + Q(73,375)*(a_hi+b_hi)
    t_lo, t_hi = 2*d_lo/3, 2*d_hi/3
    freq = Q(513,4)
    s_lo, s_hi = freq*w_lo/(2*t_hi), freq*w_hi/(2*t_lo)
    assert Q('2.753878223195834') < s_lo < s_hi < Q('2.753878223195835')

    # A crossing must be close to an integer or half-integer. Taylor's
    # sine inequality and the elementary bounds 3.14 < pi < 22/7 suffice.
    ratio_min, ratio_max = Q(511,256), Q(513,256)
    root_sine_cap = (Q(1,5)+1/ratio_min)/3
    assert root_sine_cap == Q(597,2555)
    strip = Q(1,26)
    pi_lo, pi_hi = Q(314,100), Q(22,7)
    strip_sine_floor = 2*pi_lo*strip-(2*pi_hi*strip)**3/6
    assert strip_sine_floor > root_sine_cap

    # The time tube |t/t_ref - 1| <= 1/1080 keeps 7 < y < 9.
    # Bernoulli's inequality proves both endpoint inequalities.
    assert 1 + 1080*Q(2,17) > Q(17,3)
    assert 1 + 1080*Q(2,15) > Q(17,3)
    rate_lo, rate_hi = Q(97,98), Q(99,98)
    seed_lo, seed_hi = Q(3,20), Q(7,20)
    ideal_ranges = {
        'minimal': (freq+seed_lo, freq+seed_hi, 128),
        'scalar_A': (freq-s_hi+seed_lo, freq-s_lo+seed_hi, 125),
        'scalar_B': (freq+s_lo+seed_lo, freq+s_hi+seed_hi, 131),
    }
    safe = {}
    for epsilon in [Q(1,2500), Q(1,1125)]:
        uncertainty = freq * rate_hi * epsilon
        cases = {}
        for name,(lo,hi,count) in ideal_ranges.items():
            lo, hi = lo-uncertainty, hi+uncertainty
            gap = min(lo-count-strip, count+1-strip-hi)
            assert gap > 0
            cases[name] = {'stop_cycles': bounds(lo,hi),
                           'gap_cycles_at_least': decimal(gap, upper=False, places=12),
                           'upward_count': count}
        safe[str(epsilon)] = cases
    assert min(Q(v['gap_cycles_at_least']) for v in safe['1/1125'].values()) > Q(1,4000)

    # Turn only the stop budget up to 1/1080. Arrange the fast sine at an
    # exact extremum on either side of the slow-mode integer window.
    epsilon = Q(1,1080)
    z_A, z_B = 126-Q(1,27), 131+Q(1,27)
    ratio_A = Q(1007,4) / z_A   # 251.75 cycles, with sine -1
    ratio_B = Q(1049,4) / z_B   # 262.25 cycles, with sine +1
    assert ratio_min <= ratio_A <= ratio_max and ratio_min <= ratio_B <= ratio_max
    assert ratio_A*z_A%1 == Q(3,4) and ratio_B*z_B%1 == Q(1,4)
    dial_envelope = Q(3,4)*2*pi_hi/27 - 1/(4*ratio_max)
    assert dial_envelope < Q(1,20)
    # A uses the upper seed and a late stop. B uses the lower seed and an
    # early stop. Use the local species-specific speed bounds for both.
    end_A = (freq+seed_hi-s_hi+freq*rate_lo*epsilon,
             freq+seed_hi-s_lo+freq*epsilon)
    end_B = (freq+seed_lo+s_lo-freq*rate_hi*epsilon,
             freq+seed_lo+s_hi-freq*epsilon)
    assert z_A < end_A[0] <= end_A[1] < 127-strip
    assert 130+strip < end_B[0] <= end_B[1] < z_B
    for seed, sign in [(seed_hi, 1), (seed_lo, -1)]:
        stop = freq+seed+sign*freq*epsilon
        assert 128+strip < stop < 129-strip
    return {
        'phase_shift_cycles_supplied_primitive_rechecked': bounds(s_lo,s_hi,15),
        'root_sine_cap': str(root_sine_cap),
        'strip_radius_cycles': str(strip),
        'lower_sine_at_strip_edge': str(strip_sine_floor),
        'late_and_early_volume_range': [7,9],
        'local_rate_bounds': [str(rate_lo), str(rate_hi)],
        'uniform_stop_tests_relative_proper_time': safe,
        'counterexample_to_extended_singleton': {
            'relative_error': str(epsilon), 'physical_arrival': 'unchanged',
            'delta_A': str(ratio_A-2), 'delta_B': str(ratio_B-2),
            'arming_cycles': [str(seed_hi),str(seed_lo)],
            'marks': ['-1/20','1/20'], 'stops': ['late','early'],
            'test_phases': [str(z_A),str(z_B)], 'fast_cycles': ['1007/4','1049/4'],
            'upper_bound_on_minus_dial_A_and_plus_dial_B_at_test_phase': str(dial_envelope),
            'A_late_stop_cycles': bounds(*end_A), 'B_early_stop_cycles': bounds(*end_B),
            'A_stop_past_test_cycles_at_least': decimal(end_A[0]-z_A, upper=False, places=12),
            'B_stop_before_test_cycles_at_least': decimal(z_B-end_B[1], upper=False, places=12),
            'modified_ordered_counts': [126,130], 'minimal_ordered_counts': [128,128],
        },
        'scope': 'The original tolerance is 1/2500. The larger intervals test its margins. The exact worst-case transition is not located.'
    }


if __name__ == '__main__':
    print(json.dumps(certificate(), indent=2))
