"""Director comparison of magnetized homogeneous clock and scalar echoes.

The default calculation uses exact rational endpoints for every enclosure.
--symbolic also differentiates the direct affine source with free transverse
current and all ten symmetric curvature variables (SymPy 1.14.0).
"""
import argparse
from fractions import Fraction as F
import json


def bracket_zero(residual, low, high, steps=52):
    """Bracket the unique root of an increasing residual."""
    assert residual(low) <= 0 <= residual(high)
    for _ in range(steps):
        middle = (low + high) / 2
        value = residual(middle)
        if value == 0:
            return middle, middle
        if value < 0:
            low = middle
        else:
            high = middle
    return low, high


def direct_clock(bias):
    """Direct proper phase rate at fixed B and density, in bare angular units."""
    def field_relation(t):
        return t**4 * (1 + t) - bias**4 * (1 - t)**3

    t_low, t_high = bracket_zero(field_relation, F(0), F(1))
    # The root defining the positive fourth root increases with t.
    low = bracket_zero(lambda r: r**4 * (1 - t_low**2) - 1, F(1), F(2))[0]
    high = bracket_zero(lambda r: r**4 * (1 - t_high**2) - 1, F(1), F(2))[1]
    return low, high


def double_ratio(first, doubled):
    assert first[0] > 0 and doubled[0] > 0
    return doubled[0] / first[1], doubled[1] / first[0]


def outward(values, digits=10):
    scale = 10**digits
    lo = int(values[0] * scale // 1)
    hi = -int(-values[1] * scale // 1)
    def decimal(n):
        return f"{n // scale}.{n % scale:0{digits}d}"
    return [decimal(lo), decimal(hi)]


def finite_comparison(endpoint_error):
    one = F(1)
    end = F(1, 10_000)
    scale_max = F(5001, 5000)    # bound on either scale factor, initially one
    expansion_max = F(3, 2)
    volume_max = scale_max**3
    L, length_error = F(1, 50_000), F(1, 10**9)
    field, field_error = F(1, 3), F(1, 10**6)
    bias = field**2 / 2          # rest energy density at emission is two
    high_bias = (2*field + field_error)**2 * scale_max / 2
    assert high_bias < F(1, 4) < F(1, 2)
    # Both laws: density <= 2, e_rho < 1.02, material magnetic energy
    # B^2/(2x) <= B^2/2; scalar energy <= 1/2 (ell = kappa = 1).
    max_rate = direct_clock(high_bias)[1]
    magnetic_energy = (2*field + field_error)**2 / 2
    assert max_rate < F(51, 50)
    energy_max = 2 * max_rate + magnetic_energy + F(1, 2)
    pressure_abs = magnetic_energy + F(1, 2)
    assert energy_max < 3 and pressure_abs < 1
    assert 3 * F(3, 4)**2 < F(5, 2) and energy_max < 3 * F(5, 4)**2
    # A changed preparation can instead fix transverse expansion in [0.9,1]
    # and solve 2*H_parallel*H_perp + H_perp^2 = energy for H_parallel.
    h_low = (F(5,2)-1)/2
    h_high = (energy_max-F(9,10)**2)/(2*F(9,10))
    assert h_low == F(3,4) and h_high < F(5,4)
    # Smooth homogeneous equations: |H'_i| <= Theta H_i +
    # |P_i| + (energy + sum |P_j|)/2. Both H_i are initially in (3/4,5/4).
    hdot_max = 3 * expansion_max**2 + pressure_abs + (energy_max + 3*pressure_abs)/2
    assert hdot_max * end < F(1, 4)
    assert 1 + end * expansion_max * scale_max < scale_max
    # Axial light has 2/3 < c <= 1. On each leg d|chi|/dt = c/a_parallel.
    t_min, t_max = 2*(L-length_error), 3*scale_max*(L+length_error)
    assert 0 < t_min < t_max < end
    increment_min = t_min / volume_max
    err = 2 * endpoint_error     # each endpoint of each field is measured
    assert increment_min > err
    d = err / increment_min
    error_low, error_high = (1-d)/(1+d), (1+d)/(1-d)

    def sample(B, direct, measured=True):
        # b(t) = (B0^2/2) * a_parallel/a_perp^2.
        b_min = (B-field_error)**2 / (2*scale_max**2)
        b_max = (B+field_error)**2 * scale_max / 2
        rates = (direct_clock(b_min)[0], direct_clock(b_max)[1]) if direct else (one, one)
        # Delta alpha / Delta phi is the dphi-weighted mean of V e_rho;
        # dphi/dt=1/V. All rates and both exact increments are positive.
        low, high = rates[0], volume_max*rates[1]
        return (low*error_low, high*error_high) if measured else (low, high)

    direct = double_ratio(sample(field, True), sample(2*field, True))
    incremental = double_ratio(sample(field, False), sample(2*field, False))
    local = double_ratio(direct_clock(bias), direct_clock(4*bias))
    # A common observable requires more than overlap of outer enclosures.
    # Scale only the return readings, with opposite choices of signs for
    # phase and scalar and opposite choices on the two independent runs.
    # Every multiplier between 1/factor and factor is then attainable.
    max_increment = t_max * max_rate
    eta = min(F(1,800), endpoint_error/max_increment)
    assert eta * max_increment <= endpoint_error
    factor = ((1+eta)/(1-eta))**2
    target = F(251,250)
    def can_reach(direct_law):
        base = double_ratio(sample(field, direct_law, False), sample(2*field, direct_law, False))
        return base[1]/factor <= target <= base[0]*factor
    return {
        "direct_local_exact_preparation": outward(local),
        "incremental_local_exact_preparation": ["1", "1"],
        "direct_finite_observed": outward(direct),
        "incremental_finite_observed": outward(incremental),
        "separated": direct[0] > incremental[1],
        "common_ratio_target": str(target),
        "common_ratio_proved_attainable": can_reach(False) and can_reach(True),
        "maximum_constructive_relative_return_error": str(eta),
        "distance_and_absolute_error": [str(L), str(length_error)],
        "magnetic_strengths_and_absolute_error": [str(field), str(2*field), str(field_error)],
        "per_endpoint_phase_and_scalar_absolute_error": str(endpoint_error),
        "return_time_bounds": outward((t_min, t_max), 12),
        "positive_lower_bound_measured_scalar_increment": outward((increment_min-err, increment_min-err), 12)[0],
    }


def symbolic():
    import sympy as s

    t, x, a, B = s.symbols("t x a B", positive=True)
    u, v, E, w, h = s.symbols("u v E w h", real=True)
    # Electric block: K03=y*u, J^3=v, F02=E. Background F23=B.
    # Magnetic block: K13=y*w, F12=h. Here rho=mu=2 and ell=1.
    norm = 1-u**2
    current = 1+2*u*v+v**2
    electric_source = (-a*current/s.sqrt(norm)
          - s.sqrt(norm)/(2*x) * ((E**2+2*u*E*B+B**2)/norm - 2*(E-B*v)**2/current))
    mag_norm = 1-x**2*w**2
    magnetic_source = -(a+(x**2*h**2+2*x**2*w*h*B+B**2)/(2*x))/s.sqrt(mag_norm)

    def reduced(source, auxiliaries, wave):
        coords = [*auxiliaries, wave]
        mat = s.hessian(source, coords).subs(dict.fromkeys(coords, 0))
        block = mat[:-1, :-1]
        result = mat[-1, -1] - (mat[-1:, :-1] * block.inv() * mat[:-1, -1:])[0]
        return s.factor(result), s.factor(block.det())

    eps_raw, det_e = reduced(electric_source, [u, v], E)
    mag_raw, det_m = reduced(magnetic_source, [w], h)
    sub = {B**2:2*x*a*t}
    eps = s.factor(eps_raw.subs(sub))
    inv_mu = s.factor(-mag_raw.subs(sub))
    speed2 = s.factor((inv_mu/eps).subs(x**2,(1+t)/(1-t)))
    assert s.factor(eps - (1+t)*(1+2*t)/(x*(1+t+2*t**2))) == 0
    assert s.factor(inv_mu - x*(1-t)/(1+t)) == 0
    assert s.factor(speed2 - (1+t+2*t**2)/((1+t)*(1+2*t))) == 0
    assert s.factor(det_e.subs(sub) + 2*a**2*(1+t+2*t**2)) == 0
    assert s.factor(det_m.subs(sub) + x**2*a*(1+t)) == 0

    # At fixed purely magnetic F and resting J, Jacobi's complementary
    # minor reduces the full normalized affine source to
    # -(k00 + t (k00 k11 - k01^2))/sqrt(det k), with background k=Id.
    rel = s.symbols("d0:4")
    diagonal_density = -(rel[0] + t*rel[0]*rel[1])/s.sqrt(s.prod(rel))
    hess = s.hessian(diagonal_density, rel).subs(dict.fromkeys(rel, 1))
    diag_det = s.factor(hess.det())
    off = []
    z = s.symbols("z")
    for i in range(4):
        for j in range(i+1,4):
            matrix = s.eye(4)
            matrix[i,j] = matrix[j,i] = z
            minor = matrix[0,0]*matrix[1,1]-matrix[0,1]**2
            density = -(matrix[0,0]+t*minor) / s.sqrt(matrix.det())
            off.append(s.factor(density.diff(z,2).subs(z,0)))
    # Reflection of any single coordinate leaves this exact scalar invariant.
    # It forbids mixing diagonal entries with pairs, or two distinct pairs.
    assert off == [t-1] + [-1-t]*5
    assert diag_det == (t+1)**2*(t**2-2*t-2)/16
    assert s.expand(t**2-2*t-2 - ((t-1)**2-3)) == 0
    return {"coupled_axial_speed_squared":str(speed2),
            "electric_auxiliary_determinant":str(s.factor(det_e.subs(sub))),
            "magnetic_auxiliary_determinant":str(s.factor(det_m.subs(sub))),
            "direct_curvature_diagonal_block_determinant":str(diag_det),
            "six_off_diagonal_eigenvalues":list(map(str,off))}


def full_source_replay():
    """Differentiate the unreduced tensor density with all ten curvatures."""
    import itertools
    import mpmath as mp

    mp.mp.dps = 62
    pairs = list(itertools.combinations_with_replacement(range(4), 2))
    def experiment(x):
        y = mp.sqrt(2*x**3/(1+x*x))
        B = mp.sqrt(y*(x-1/x))
        base = mp.diag([y, y/(x*x), y, y])
        t = (x*x-1)/(x*x+1)
        expected = (1+t+2*t*t)/((1+t)*(1+2*t))

        def lagrangian(shifts):
            K = base.copy()
            for (i, j), shift in zip(pairs, shifts):
                K[i,j] += shift
                if i != j:
                    K[j,i] += shift
            J = mp.matrix([1, 0, shifts[10], shifts[11]])
            wave = mp.matrix(4)
            for (i,j), val in [((2,3), B), ((0,2),shifts[12]), ((1,2),shifts[13])]:
                wave[i,j], wave[j,i] = val, -val
            D = mp.sqrt(mp.det(K))
            current = (J.T*K*J)[0]
            reflected = K**-1 - 2/current*J*J.T
            squared = (reflected*wave)**2
            return -current/D + D*sum(squared[i,i] for i in range(4))/4

        def eliminated(step):
            zeros = [mp.mpf(0)]*14
            center = lagrangian(zeros)
            def displaced(i, j, sign_i, sign_j):
                shifts = zeros.copy()
                shifts[i] += sign_i*step
                shifts[j] += sign_j*step
                return lagrangian(shifts)
            hess = mp.matrix(14)
            for i in range(14):
                hess[i,i] = (displaced(i,i,1,0)+displaced(i,i,-1,0)-2*center)/step**2
                for j in range(i):
                    hess[i,j] = hess[j,i] = (
                        displaced(i,j,1,1)-displaced(i,j,1,-1)
                        - displaced(i,j,-1,1)+displaced(i,j,-1,-1))/(4*step**2)
            reduced = hess[12:,12:] - hess[12:,:12]*(hess[:12,:12]**-1)*hess[:12,12:]
            assert reduced[0,0] > 0 > reduced[1,1]
            assert abs(reduced[0,1]) < mp.mpf("1e-26")
            return -reduced[1,1]/reduced[0,0]

        errors = [abs(eliminated(step)-expected) for step in (mp.mpf("1e-5"),mp.mpf("1e-6"))]
        assert errors[1] < errors[0]/50 and errors[1] < mp.mpf("1e-10")
        return {"x":mp.nstr(x,15),"speed_squared":mp.nstr(expected,22),
                "absolute_errors":list(map(lambda value: mp.nstr(value,5),errors))}
    return [experiment(mp.mpf(9)/8), experiment(mp.mpf(6)/5)]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--symbolic", action="store_true")
    parser.add_argument("--full-hessian", action="store_true")
    args = parser.parse_args()
    resolved = finite_comparison(F(1,10**10))
    coarse = finite_comparison(F(1,10**7))
    assert resolved["separated"] and not coarse["separated"]
    assert not resolved["common_ratio_proved_attainable"] and coarse["common_ratio_proved_attainable"]
    result = {"fine_readout":resolved, "coarser_readout":coarse,
              "status":"Director calculation on homogeneous solutions with idealized measurements"}
    if args.symbolic:
        result["source_hessians"] = symbolic()
    if args.full_hessian:
        result["unreduced_density_replay"] = full_source_replay()
    print(json.dumps(result, indent=2, sort_keys=True))

