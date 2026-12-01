"""Independent directional variation, winding certificate and physical dial tests.

Use ordinary Python 3 with assertions enabled. No third-party packages or data.
"""

from decimal import Decimal as D, localcontext
from fractions import Fraction as Q
import itertools
import json
import math


def response(x):
    return x * (x - 1) ** 2 / (1 + x) ** 3


def det(a):
    if len(a) == 1:
        return a[0][0]
    return sum((-1)**j * a[0][j] * det([r[:j] + r[j+1:] for r in a[1:]])
               for j in range(len(a)))


def inverse_entry(matrix, i, j, determinant):
    minor = [r[:i] + r[i+1:] for k, r in enumerate(matrix) if k != j]
    return (-1)**(i+j) * det(minor) / determinant


def source_value(K, J, mass, imbalance, scalar_rate, electric):
    """Evaluate the reduced density directly from its affine source arguments.

    The varied scalar component is s_0 at fixed K. F_02 is the optional probe.
    Fixed or vanishing derivatives of the canonical potentials add no term.
    """
    k = -det(K)
    M = -sum(K[i][j] * J[i] * J[j] for i in range(4) for j in range(4))
    assert k > 0 and M > 0
    lo, hi = D(0), D(6)
    for _ in range(180):
        r = (lo + hi) / 2
        if r*r*k < (3+r/2)**3 * mass*mass*M:
            lo = r
        else:
            hi = r
    rho = (lo + hi) / 2
    alpha, beta = 3 + rho/2, 3 - rho/2
    phi = (k*beta/alpha**3).sqrt()
    length = (M/beta).sqrt()
    x = (J[0]*scalar_rate/length)**2
    value = phi - imbalance*length*response(x)/2
    if electric:
        def h_inv(i, j):
            return alpha*inverse_entry(K, i, j, -k) + rho*J[i]*J[j]/M
        inverse_minor = h_inv(0, 0)*h_inv(2, 2) - h_inv(0, 2)**2
        value -= phi/beta * inverse_minor * electric**2 / 2
    return value


def variation_checks():
    with localcontext() as ctx:
        ctx.prec = 68
        metric = [[D(-1), D('-0.4'), 0, 0], [D('-0.4'), D('0.84'), 0, 0],
                  [0, 0, D(1), 0], [0, 0, 0, D(1)]]
        u_lower = [r[0] for r in metric]
        K0 = [[D('4.5')*metric[i][j] + 3*u_lower[i]*u_lower[j]
               for j in range(4)] for i in range(4)]
        J0 = [D('1.5'), D(0), D(0), D(0)]

        def vary(direction, displacement, imbalance=D(0)):
            K, J = [r[:] for r in K0], J0[:]
            mass, s, electric = D(2), D('0.5'), D(0)
            if direction.startswith('K'):
                i, j = map(int, direction[1:])
                K[i][j] += displacement
                if i != j:
                    K[j][i] += displacement
            elif direction.startswith('J'):
                J[int(direction[1])] += displacement
            elif direction in ('EA', 'EB'):
                mass += displacement
                imbalance += (-1 if direction == 'EA' else 1)*displacement
            elif direction == 's0':
                s += displacement
            elif direction == 'F02':
                electric = displacement
            return source_value(K, J, mass, imbalance, s, electric)

        step = D('1e-12')
        expected = {'K00': '-0.42', 'K01': '-0.4', 'K12': '0', 'K22': '0.5',
                    'J0': '-2', 'J1': '-0.8', 'EA': '-1.446', 'EB': '-1.554',
                    's0': '0', 'F02': '0'}
        errors = []
        for name, value in expected.items():
            estimate = (vary(name, step) - vary(name, -step))/(2*step)
            errors.append(abs(estimate - D(value)))
        derivative = (vary('s0', step, D('0.1')) - vary('s0', -step, D('0.1'))) / (2*step)
        errors.append(abs(derivative - D('0.00576')))
        electric_step = D('0.01')
        quadratic_coefficient = (vary('F02', electric_step) - vary('F02', D(0))) / electric_step**2
        errors.append(abs(quadratic_coefficient - D('0.42')))
        assert max(errors) < D('1e-20')
        return {'metric': 'ds^2=-(dt+2dx/5)^2+dx^2+dy^2+dz^2',
                'prepared_density': '3', 'prepared_internal_energies': ['5/8','5/8'],
                'prepared_directional_derivatives': expected, 's0_fixed_K_at_imbalance_one_tenth': '0.00576',
                'F02_squared_coefficient': '0.42', 'symmetric_K_offdiagonal_varied_together': True,
                'centered_step': str(step), 'observed_max_absolute_error': f'{max(errors):.5E}',
                'bisection_steps': 180, 'decimal_precision': ctx.prec}


def cosmology_checks():
    for y in (Q(1), Q(5, 4), Q(4), Q(8), Q(33, 4)):
        rho, scalar_square = 3/y, Q(3,2)/(y*y)
        rate = 1+1/(2*y)
        derivative = -3*(y+Q(1,2))/(2*y*y)
        assert 3*rate**2 == 3+rho+scalar_square/2
        assert 2*derivative == -rho-scalar_square
        assert derivative+3*rate**2 == 3+rho/2
        assert -3*(derivative+rate**2)-scalar_square == -(3-rho/2)
        assert 0 < rho < 6
    rec = response(Q(1,64))/2
    ratio = (1+rec)/(1-rec)
    assert ratio == Q(553219,545281) and response(0) == response(1) == 0
    return {'checked_volumes': ['1','5/4','4','8','33/4'], 'reception_double_rate_ratio': str(ratio)}


def lower_scaled(value, scale):
    return value.numerator * scale // value.denominator


def upper_scaled(value, scale):
    return -lower_scaled(-value, scale)


def decimal_bounds(lo, hi, digits=8):
    scale = 10**digits
    def fmt(value):
        return f'{value//scale}.{value%scale:0{digits}d}'
    return [fmt(lower_scaled(lo,scale)), fmt(upper_scaled(hi,scale))]


def integral_boxes(cells=16384):
    """Time variable v=exp(-3t), interval [3/17,1], f unimodal in x."""
    scale = 10**14
    dt_lo = dt_hi = w_lo = w_hi = 0
    v0 = Q(3,17)
    width = (1-v0)/cells
    peak = Q(1,5)
    def x_of(v):
        return (2*v/(3-v))**2
    x0 = x_of(v0)
    f0 = response(x0)
    for i in range(1, cells+1):
        v1 = Q(3*cells+14*i, 17*cells)
        x1 = x_of(v1)
        f1 = response(x1)
        f_max = Q(2,27) if x0 <= peak <= x1 else max(f0, f1)
        mass_lo, mass_hi = width/(3*v1), width/(3*v0)
        dt_lo += lower_scaled(mass_lo, scale)
        dt_hi += upper_scaled(mass_hi, scale)
        w_lo += lower_scaled(min(f0, f1)*mass_lo, scale)
        w_hi += upper_scaled(f_max*mass_hi, scale)
        v0, x0, f0 = v1, x1, f1
    return tuple(Q(a,scale) for a in (dt_lo,dt_hi,w_lo,w_hi))


def winding_certificate():
    a, b = Q(511,256), Q(513,256)
    calibration, half_wave_error = Q(513,4), Q(1,24)
    modulus = 1/(3*a)+Q(1,15)
    derivative = (b-1)/(3*b)+Q(1,15)
    assert modulus < Q(1,4) and derivative < Q(1,4)
    assert 1-derivative/(1-modulus) > Q(2,3)
    assert (1-modulus)*Q(3,4)*(1-derivative/(1-modulus)) > Q(3,8)
    tmin,tmax,wmin,wmax = integral_boxes()
    shift_lo,shift_hi = calibration*wmin/(2*tmax), calibration*wmax/(2*tmin)
    timing = calibration*Q(28,27)/2500
    initial = (Q(3,20)-half_wave_error, Q(7,20)+half_wave_error)
    intervals = {}
    for name,shift,expect in (('minimal',(0,0),128),('A',(-shift_hi,-shift_lo),125),
                              ('B',(shift_lo,shift_hi),131)):
        lo = calibration+initial[0]+shift[0]-timing
        hi = calibration+initial[1]+shift[1]+timing
        clearance = min(lo-expect,expect+1-hi)
        assert clearance > Q(1,20)
        intervals[name] = {'ending_unwrapped_phase_cycles': decimal_bounds(lo,hi),
                           'minimum_integer_clearance_over_cycles': str(lower_scaled(clearance,10**6)/10**6),
                           'count': expect}
    assert 0 < initial[0] < initial[1] < 1
    return {'time_variable': 'v=exp(-3t)', 'cells': 16384, 'outward_cell_scale': 10**14,
            't_star': decimal_bounds(tmin,tmax), 'response_integral': decimal_bounds(wmin,wmax),
            'absolute_shift_cycles': decimal_bounds(shift_lo,shift_hi), 'trigger_bound_cycles': str(timing),
            'perturbation_modulus_upper': str(modulus), 'perturbation_derivative_upper': str(derivative),
            'angular_derivative_lower': '2/3', 'absolute_crossing_slope_lower': '3/8',
            'phase_offset_cap_cycles': '1/24', 'initial_unwrapped_phase_cycles': decimal_bounds(*initial),
            'law_and_species': intervals}


def sample_displays():
    """Direct velocity-Verlet integration of the two reciprocally loaded coordinates."""
    star = math.log(17/3)/3
    def time_shift(stop):
        h = stop/2048
        terms = []
        for i in range(2049):
            y = (3*math.exp(3*i*h)-1)/2
            terms.append((1 if i in (0,2048) else (4 if i%2 else 2))*response(1/y**2))
        return math.fsum(terms)*h/3
    stops = {edge:(star*(1+edge/2500),time_shift(star*(1+edge/2500))) for edge in (-1,0,1)}
    counts = {}
    max_energy_error = {192: 0.0,384: 0.0}
    def evolve(state, cycles, ratio, samples, level):
        n = int(math.ceil(samples*cycles))
        step = math.tau*cycles/n
        k = (ratio*ratio-1)/2
        x,y,p,P = state
        count, drift = 0,0
        for _ in range(n):
            fx,fy = -x-k*(x-y), -y+k*(x-y)
            p += step*fx/2
            P += step*fy/2
            old_y = y
            x += step*p
            y += step*P
            p += step*(-x-k*(x-y))/2
            P += step*(-y+k*(x-y))/2
            if level is not None and old_y < level <= y:
                count += 1
            energy = (p*p+P*P+x*x+y*y+k*(x-y)**2)/2
            drift=max(drift,abs(energy-.625))
        return (x,y,p,P),count,drift

    for ratio, sign, edge, samples in itertools.product((511/256,2.,2+math.sqrt(2)/1024,513/256),
                                                          (-1,0,1),(-1,0,1),(192,384)):
        phase = {-1:.15,0:.25,1:.35}[edge]
        level = {-1:-.05,0:0,1:.05}[edge]
        state,_,pre_drift = evolve((0.,0.,1.,.5),phase,ratio,samples,None)
        stop,w = stops[edge]
        cycles = 128.25*(stop+sign*w/2)/star
        _,ticks,drift = evolve(state,cycles,ratio,samples,level)
        assert ticks == {-1:125,0:128,1:131}[sign]
        counts[ticks]=counts.get(ticks,0)+1
        max_energy_error[samples] = max(max_energy_error[samples],drift,pre_drift)
    return {'sampled_traces': sum(counts.values()), 'observed_count_histogram': counts,
            'time_integral': '2048-panel Simpson in proper time for numerical traces only',
            'observed_max_abs_energy_error': {k: f'{v:.6g}' for k,v in max_energy_error.items()},
            'numeric_role': 'Two resolutions, actual dial sign changes, selected correlated corners and center; full independent continuum established by winding.'}


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    print(json.dumps({'variations':variation_checks(),'background':cosmology_checks(),
                      'winding':winding_certificate(),'sample_traces':sample_displays()},
                     indent=2,sort_keys=True))

