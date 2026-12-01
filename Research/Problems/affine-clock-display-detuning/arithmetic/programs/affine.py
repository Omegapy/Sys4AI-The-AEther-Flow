"""Reproduce the affine inversion checks and the finite clock certificate.

Run with an ordinary Python 3.10+ interpreter. Exact bounds use integers
and Fraction. The last block is a separate floating-point stress test.
"""

from fractions import Fraction as F
from itertools import permutations, product
import json
import math


def determinant(matrix):
    total = 0
    for perm in permutations(range(4)):
        inversions = sum(perm[i] > perm[j] for i in range(4) for j in range(i + 1, 4))
        total += (-1)**inversions * math.prod(matrix[i][perm[i]] for i in range(4))
    return total


def covector(matrix, vector):
    return [sum(a*b for a, b in zip(row, vector)) for row in matrix]


def affine_checks():
    # Nonorthogonal spatial axes, boosted dust, nonunit volume density.
    metric = [[-1, 0, 0, 0], [0, 4, 2, 0], [0, 2, 2, 0], [0, 0, 0, 9]]
    volume, mass, potential = 6, 2, 3
    velocity = [F(5, 3), F(2, 3), 0, 0]
    u = covector(metric, velocity)
    assert determinant(metric) == -volume**2
    assert sum(a*b for a, b in zip(u, velocity)) == -1
    densities = [F(1, 3), F(3), F(599, 100)]
    for density in densities:
        alpha = potential + density/2
        beta = potential - density/2
        length = density * volume / mass
        current = [length*component for component in velocity]
        curvature = [[alpha*metric[i][j] + density*u[i]*u[j]
                      for j in range(4)] for i in range(4)]
        v = covector(curvature, current)
        m = -sum(a*b for a, b in zip(v, current))
        det_k = determinant(curvature)
        assert m == beta*length**2 and det_k == -volume**2 * alpha**3 * beta
        assert mass**2 * m / -det_k == density**2 / alpha**3
        recovered = [[(curvature[i][j] - density*v[i]*v[j]/(m*beta))/alpha
                      for j in range(4)] for i in range(4)]
        assert recovered == metric
    return {'exact_input_densities': [str(x) for x in densities],
            'volume_density': volume, 'matrix_components_per_inverse': 16}


def ceil_div(a, b):
    return -((-a)//b)


def integral_bounds(cells_per_unit=4096, scale=10**15):
    """Integrate dt/dy and f dt/dy on 1 <= y <= 8.

    The numerator and denominator of the second integrand are separately
    increasing. Each rectangle uses opposite endpoints; integer rounding
    is outward on the integrand before summation.
    """
    n = cells_per_unit
    t_low = t_high = w_low = w_high = 0
    for k in range(n, 8*n):
        left, right = k, k+1
        t_low += 2*n*scale // (3*(2*right+n))
        t_high += ceil_div(2*n*scale, 3*(2*left+n))
        n_left = 2*n**3*(left**2-n**2)**2
        n_right = 2*n**3*(right**2-n**2)**2
        d_left = 3*(2*left+n)*(left**2+n**2)**3
        d_right = 3*(2*right+n)*(right**2+n**2)**3
        w_low += scale*n_left // d_right
        w_high += ceil_div(scale*n_right, d_left)
    return tuple(F(v, n*scale) for v in (t_low, t_high, w_low, w_high))


def reciprocal_trapezoid(cells=4096, scale=10**15):
    """Use z=1/y and a uniform second-derivative remainder on [1/8,1]."""
    width = F(7, 8*cells)
    accum = [0, 0, 0, 0]
    for i in range(cells+1):
        z = F(1, 8) + i*width
        weight = 1 if i in (0, cells) else 2
        time = 1/(3*z*(1+z/2))
        response = z*(1-z*z)**2/(3*(1+z/2)*(1+z*z)**3)
        for k, v in [(0, time), (2, response)]:
            accum[k] += weight * (v*scale//1)
            accum[k+1] += weight * ceil_div(v*scale, 1)
    sums = [v*width/(2*scale) for v in accum]
    err = F(7, 8)*width**2/12
    return (sums[0]-364*err, sums[1]+364*err,
            sums[2]-83*err, sums[3]+83*err)


def decimal_box(lo, hi, digits=8):
    scale = 10**digits
    def show(n):
        return f'{n//scale}.{n%scale:0{digits}d}'
    return [show(lo*scale//1), show(ceil_div(hi*scale, 1))]


def count_certificate():
    rectangle = integral_bounds()
    t0, t1, w0, w1 = reciprocal_trapezoid()
    assert rectangle[0] < t0 < t1 < rectangle[1]
    assert rectangle[2] < w0 < w1 < rectangle[3]
    nominal = F(513, 4)
    shift_low, shift_high = nominal*w0/(2*t1), nominal*w1/(2*t0)
    assert F(274, 100) < shift_low < shift_high < F(277, 100)
    # f'=(1-x)(1-5x)/(1+x)^4 on [0,1]. The maximum occurs at 1/5.
    x = F(1, 5)
    assert x*(1-x)**2/(1+x)**3 == F(2, 27)
    trigger = nominal * F(28, 27) / 2500
    phase_lo, phase_hi = F(3, 20), F(7, 20)
    half_window = F(1, 20)
    assert half_window < phase_lo < phase_hi < 1-half_window
    min_ratio = 2 - F(1, 256)
    # On the complement of the root windows, |sin theta| >= 3/10.
    # On each root window, |cos theta| >= 1/2 with the appropriate sign.
    sign_margin = F(3, 4)*F(3, 10) - 1/(4*min_ratio) - F(1, 20)
    slope_margin = F(3, 4)*F(1, 2) - F(1, 4)
    assert sign_margin > 0 and slope_margin == F(1, 8)
    intervals = {}
    for name, shift, expected in [('minimal', (0, 0), 128),
                                  ('A', (-shift_high, -shift_low), 125),
                                  ('B', (shift_low, shift_high), 131)]:
        lo = nominal + phase_lo + shift[0] - trigger
        hi = nominal + phase_hi + shift[1] + trigger
        assert expected + half_window < lo <= hi < expected + 1 - half_window
        intervals[name] = {'ending_fundamental_phase_cycles': decimal_box(lo, hi),
                           'upward_crossings': expected}
    # Density on the late trigger extension: (19/17)^2500 > 17/3 by Bernoulli.
    assert 1 + 2500*F(2, 17) > F(17, 3)
    x = F(1, 64)
    f_receiver = x*(1-x)**2/(1+x)**3
    ratio = (1+f_receiver/2)/(1-f_receiver/2)
    assert ratio == F(553219, 545281)
    return {'method': 'reciprocal-volume composite trapezoids with proved second-derivative remainders',
            'cells': 4096, 'integrand_fixed_point_scale': 10**15,
            'volume_rectangle_crosscheck': {'cells':7*4096, 't_star':decimal_box(*rectangle[:2]),
                                            'integral_W':decimal_box(*rectangle[2:])},
            't_star': decimal_box(t0, t1), 'integral_W': decimal_box(w0, w1),
            'absolute_reference_shift_cycles': decimal_box(shift_low, shift_high),
            'trigger_cycle_error_cap': str(trigger), 'root_window_cycles': str(half_window),
            'normalized_outside_threshold_margin_lower': str(sign_margin),
            'normalized_crossing_abs_slope_wrt_angle_lower': str(slope_margin),
            'all_preparations': intervals, 'endpoint_relative_rate_ratio': str(ratio)}


def display(cycles, ratio):
    angle = math.tau * cycles
    return (3*math.sin(angle) - math.sin(ratio*angle)/ratio)/4


def upward_root(index, ratio, threshold):
    lo, hi = index-0.05, index+0.05
    assert display(lo, ratio) < threshold < display(hi, ratio)
    for _ in range(44):
        mid = (lo+hi)/2
        if display(mid, ratio) < threshold:
            lo = mid
        else:
            hi = mid
    return (lo+hi)/2


def numerical_stress():
    # Integrate the rate in proper time, independently of the rectangle proof in y.
    tstar = math.log(17/3)/3
    def f_time(t):
        y = (3*math.exp(3*t) - 1)/2
        return (y*y-1)**2/(1+y*y)**3
    triggers = {}
    for fraction in [-1/2500, 0, 1/2500]:
        stop = tstar*(1+fraction)
        dt = stop/8192
        triggers[fraction] = (stop, dt*math.fsum(f_time((i+0.5)*dt) for i in range(8192)))
    cases = 0
    for ratio, threshold in product([2-1/256, 2-1/768, 2, 2+1/768, 2+1/256],
                                    [-1/20, 0, 1/20]):
        roots = [upward_root(i, ratio, threshold) for i in range(134)]
        for start, frac, sign in product([0.15, 0.25, 0.35], triggers, [-1, 0, 1]):
            stop, w = triggers[frac]
            end = start + 128.25*(stop+sign*w/2)/tstar
            assert sum(start < u <= end for u in roots) == {-1:125, 0:128, 1:131}[sign]
            cases += 1
    witnesses = [upward_root(i, 2+1/256, 0)-i for i in [1, 64, 127]]
    assert witnesses[1] > max(witnesses[0], witnesses[2])
    da = 1/8192
    distance = da * math.fsum(2*a/(2*a**3+1) for a in (1+(i+0.5)*da for i in range(8192)))
    return {'method': 'proper-time midpoint quadrature and root bisection; finite numeric comparison',
            'count_cases': cases, 'approx_comoving_distance': round(distance, 10),
            'upward_root_offsets_cycles_for_1_64_127': [round(v, 10) for v in witnesses]}


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without the Python optimization flag so all checks execute.')
    print(json.dumps({'affine': affine_checks(), 'certificate': count_certificate(),
                      'finite_crosscheck': numerical_stress()}, indent=2, sort_keys=True))
