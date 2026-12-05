"""Test a dust observer's magnetic covector at two affine constitutive boundaries."""

from itertools import combinations_with_replacement, permutations
import json

import sympy as sp


PAIRS = list(combinations_with_replacement(range(4), 2))
CURRENT = sp.Matrix([1, 0, 0, 0])
ETA = sp.diag(-1, 1, 1, 1)
FIELD_WEIGHT = sp.Symbol("zeta", real=True)  # 2 lambda f^2 / rho at the marked state


def symmetric_coordinates(matrix, *, dual=False):
    return sp.Matrix([
        matrix[i, j] * (2 if dual and i != j else 1)
        for i, j in PAIRS
    ])


def seed_metric(y, current):
    w = (current.T * y * current)[0]
    covector = y * current
    return w / y.det() * (y - 2 * covector * covector.T / w)


def seed_momentum(y):
    w = y[0, 0]
    volume = sp.sqrt(y.det())
    return w * y.inv() / (2 * volume) - CURRENT * CURRENT.T / volume


def magnetic_covector(metric, current, field):
    """Covariant i_u(*F), with epsilon_0123 positive and u of unit proper length."""
    inverse = metric.inv()
    raised_field = inverse * field * inverse
    volume = sp.sqrt(-metric.det())
    velocity = current / sp.sqrt(-(current.T * metric * current)[0])
    components = sp.zeros(4, 1)
    for a, b, c, d in permutations(range(4)):
        components[b] += velocity[a] * sp.LeviCivita(a, b, c, d) * raised_field[c, d] / 2
    return (volume * components).applyfunc(sp.simplify)


def antisymmetric_field(entries):
    matrix = sp.zeros(4)
    for i, j, value in entries:
        matrix[i, j] = value
        matrix[j, i] = -value
    return matrix


def spatial_dual(raised):
    return sp.Matrix([raised[2, 3], raised[3, 1], raised[1, 2]])


def linearize_seeds():
    t = sp.Symbol("t", real=True)
    seeds = []
    for i, j in PAIRS:
        delta = sp.zeros(4)
        delta[i, j] = delta[j, i] = 1
        y = sp.eye(4) + t * delta
        metric_delta = seed_metric(y, CURRENT).diff(t).subs(t, 0)
        momentum_delta = seed_momentum(y).diff(t).subs(t, 0)
        seeds.append((delta, metric_delta, symmetric_coordinates(momentum_delta, dual=True)))
    return seeds


def fixed_field_derivatives(field, seeds):
    stress_product = field * ETA * field.T
    invariant = (stress_product * ETA).trace()
    measured = spatial_dual(ETA * field * ETA)
    curvature_columns = []
    readout_columns = []
    for seed_delta, dg, _ in seeds:
        dinverse = -ETA * dg * ETA
        dproduct = field * dinverse * field.T
        dinvariant = (dproduct * ETA + stress_product * dinverse).trace()
        dstress = dproduct - (dg * invariant + ETA * dinvariant) / 4
        curvature_columns.append(symmetric_coordinates(seed_delta + FIELD_WEIGHT * dstress))
        draised = dinverse * field * ETA + ETA * field * dinverse
        dmeasured = ((ETA * dg).trace() + dg[0, 0]) * measured / 2 + spatial_dual(draised)
        readout_columns.append(dmeasured)
    curvature = sp.Matrix.hstack(*curvature_columns)
    momentum = sp.Matrix.hstack(*(item[2] for item in seeds))
    hessian = -momentum.T * curvature
    assert hessian == hessian.T
    return hessian, sp.Matrix.hstack(*readout_columns)


def bordered(hessian, readout):
    count = readout.rows
    return hessian.row_join(-readout.T).col_join(readout.row_join(sp.zeros(count)))


def check_covariance(field):
    # A non-orthogonal, orientation- and volume-preserving chart mixes time and space.
    c = sp.eye(4)
    c[1, 0] = sp.Rational(1, 3)
    c[1, 2] = sp.Rational(-2, 5)
    c[2, 3] = sp.Rational(1, 4)
    s = sp.eye(4)
    s[0, 1] = sp.Rational(1, 5)
    s[1, 3] = sp.Rational(2, 7)
    y = s.T * s
    new_y, new_current, new_field = c.T * y * c, c.inv() * CURRENT, c.T * field * c
    g = seed_metric(y, CURRENT)
    new_g = seed_metric(new_y, new_current)
    assert c.det() == 1 and new_g == c.T * g * c
    old_value = magnetic_covector(g, CURRENT, field)
    assert new_current.T * c.T * old_value == sp.zeros(1)
    assert magnetic_covector(new_g, new_current, new_field) == c.T * old_value


def check_nonlinear_derivatives(field, readout, hessian, seeds):
    # Differentiate the nonlinear covector and fixed-field stress on every seed coordinate line.
    t = sp.Symbol("t", real=True)
    direct_columns = []
    curvature_columns = []
    for i, j in PAIRS:
        h = sp.zeros(4)
        h[i, j] = h[j, i] = 1
        y = sp.eye(4) + t * h
        g = seed_metric(y, CURRENT)
        # Choose the oriented analytic square-root germ near t=0 explicitly.
        # The seed expressions give vol_g/sqrt(-g_00)=y_00/det(y) in these units.
        inverse = g.inv()
        value = y[0, 0] * spatial_dual(inverse * field * inverse) / y.det()
        direct_columns.append(value.diff(t).subs(t, 0))
        product = field * inverse * field.T
        stress = product - g * (product * inverse).trace() / 4
        curvature_columns.append(symmetric_coordinates(h + FIELD_WEIGHT * stress.diff(t).subs(t, 0)))
    assert sp.Matrix.hstack(*direct_columns) == readout
    momentum = sp.Matrix.hstack(*(item[2] for item in seeds))
    assert -momentum.T * sp.Matrix.hstack(*curvature_columns) == hessian


def restricted_determinant(hessian, readout):
    # Eliminate the three measured coordinates and take a seven-dimensional Hessian.
    pivots = list(readout.rref()[1])
    assert len(pivots) == readout.rows
    free = sp.Matrix.hstack(*readout.nullspace())
    right_inverse = sp.zeros(readout.cols, readout.rows)
    inverse_minor = readout[:, pivots].inv()
    for row, pivot in enumerate(pivots):
        right_inverse[pivot, :] = inverse_minor[row, :]
    basis = free.row_join(right_inverse)
    assert readout * right_inverse == sp.eye(readout.rows)
    return sp.factor((free.T * hessian * free).det() / basis.det()**2)


def calculate():
    seeds = linearize_seeds()
    fields = {
        "magnetic": antisymmetric_field([(1, 2, 1)]),
        "null": antisymmetric_field([(0, 1, -1), (1, 3, -1)]),
        "electric": antisymmetric_field([(0, 1, 1)]),
    }
    results = {}
    for name, field in fields.items():
        hessian, readout = fixed_field_derivatives(field, seeds)
        check_covariance(field)
        check_nonlinear_derivatives(field, readout, hessian, seeds)
        extended = bordered(hessian, readout)
        det = sp.factor(extended.det())
        row = {
            "stationary_hessian_determinant": str(sp.factor(hessian.det())),
            "normalized_three_component_determinant": str(det),
            "readout_jacobian_rank": readout.rank(),
            "normalized_readout_rows": [[int(entry) for entry in line] for line in readout.tolist()],
        }
        if readout.rank() == 3:
            assert sp.factor(restricted_determinant(hessian, readout) - det) == 0
            row["seven_coordinate_Hessian_check"] = "passed"
        if name == "magnetic":
            assert sp.factor(det + 3 * (FIELD_WEIGHT + 2)**7 / 2048) == 0
            direction = readout[:2, :]  # Local coordinates B1/B3, B2/B3 at (0,0,1).
            density = sp.Matrix([[int(i == j and i > 0) for i, j in PAIRS]])
            count_and_direction = bordered(hessian, direction.col_join(density))
            b = sp.Symbol("b", real=True)  # The pure magnetic bias is zeta/2.
            det_dir = sp.factor(bordered(hessian, direction).det().subs(FIELD_WEIGHT, 2 * b))
            det_count = sp.factor(count_and_direction.det().subs(FIELD_WEIGHT, 2 * b))
            assert sp.factor(det_dir - (b + 1)**7 * (2 * b - 1) / 8) == 0
            assert sp.factor(det_count - (b + 1)**6 * (5 * b - 3) / 16) == 0
            assert hessian.subs(FIELD_WEIGHT, sp.Rational(6, 5)).rank() == 10
            assert count_and_direction.subs(FIELD_WEIGHT, sp.Rational(6, 5)).rank() == 12
            row["magnetic_bias_controls"] = {
                "at_one_half": [hessian.subs(FIELD_WEIGHT, 1).rank(), extended.subs(FIELD_WEIGHT, 1).rank()],
                "at_one": [hessian.subs(FIELD_WEIGHT, 2).rank(), extended.subs(FIELD_WEIGHT, 2).rank()],
                "direction_only_determinant": str(det_dir),
                "count_and_direction_determinant": str(det_count),
                "at_three_fifths_original_and_count_direction_ranks": [10, 12],
            }
            assert row["magnetic_bias_controls"]["at_one_half"] == [9, 13]
            assert row["magnetic_bias_controls"]["at_one"] == [8, 13]
        elif name == "null":
            assert sp.factor(det + (2 * FIELD_WEIGHT + 1) * (5 * FIELD_WEIGHT**2 + 14 * FIELD_WEIGHT + 5) / 8) == 0
            critical = 1 + sp.sqrt(2)
            k = hessian.subs(FIELD_WEIGHT, critical).nullspace()
            shift = (readout * k[0]).applyfunc(sp.simplify)
            assert len(k) == 1 and shift[0] == shift[2] == 0 and shift[1] != 0
            row["at_null_fold"] = {
                "base_and_extended_ranks": [9, extended.subs(FIELD_WEIGHT, critical).rank()],
                "determinant": str(sp.expand(det.subs(FIELD_WEIGHT, critical))),
                "normalized_magnetic_covector_change_on_kernel": [str(i) for i in shift],
            }
            assert row["at_null_fold"]["base_and_extended_ranks"] == [9, 13]
        else:
            assert readout.rank() == 2 and det == 0
            row["at_field_weight_one_sixteenth"] = [hessian.subs(FIELD_WEIGHT, sp.Rational(1, 16)).rank(),
                                                     extended.subs(FIELD_WEIGHT, sp.Rational(1, 16)).rank()]
            assert row["at_field_weight_one_sixteenth"] == [10, 12]
        sample = sp.Rational(7, 5)
        assert bordered(hessian.subs(FIELD_WEIGHT, sample), 3 * readout).det() == 3**6 * det.subs(FIELD_WEIGHT, sample)
        results[name] = row
    return {"parameters": "mu=2, J=(1,0,0,0), rho=2, Y=I, F=f F1, zeta=lambda f^2, f>0",
            "independent_entries": PAIRS, "readout": "i_u(*_g F); Jacobian displayed for F1",
            "raw_determinant_factor": "f^6", "fixed_covariant_field": True,
            "all_coordinate_derivatives_and_covariance_checks": "passed", "families": results}


if __name__ == "__main__":
    print(json.dumps(calculate(), sort_keys=True, indent=2, ensure_ascii=False))
