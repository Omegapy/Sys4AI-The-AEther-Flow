"""Check the incremental affine source map on a nonzero null Maxwell field."""

import json
from itertools import combinations_with_replacement

import sympy as sp


metric = sp.diag(-1, 1, 1, 1)
time_axis = sp.eye(4)[:, 0]
field = sp.Matrix([[0, -1, 0, 0], [1, 0, 0, -1], [0, 0, 0, 0], [0, 1, 0, 0]])
contraction = field * metric * field.T
components = list(combinations_with_replacement(range(4), 2))
beta, t = sp.symbols("beta t", real=True)


def coordinates(matrix):
    return sp.Matrix([matrix[i, j] for i, j in components])


def seed_metric_variation(direction):
    h00 = direction[0, 0]
    e = time_axis
    reflection_change = direction - 2 * (
        direction * e * e.T + e * e.T * direction - h00 * e * e.T
    )
    return (h00 - direction.trace()) * metric + reflection_change


def stress_variation(metric_change):
    inverse_change = -metric * metric_change * metric
    changed_contraction = field * inverse_change * field.T
    trace_change = (changed_contraction * metric + contraction * inverse_change).trace()
    return (
        changed_contraction
        - metric_change * (contraction * metric).trace() / 4
        - metric * trace_change / 4
    )


def exact_stress(seed):
    e = time_axis
    y00, determinant = seed[0, 0], seed.det()
    column = seed * e
    g = (y00 * seed - 2 * column * column.T) / determinant
    inverse = determinant * (seed.inv() - 2 * e * e.T / y00) / y00
    first = field * inverse * field.T
    return first - g * (first * inverse).trace() / 4


columns = []
for i, j in components:
    direction = sp.zeros(4)
    direction[i, j] = direction[j, i] = 1
    chain = coordinates(stress_variation(seed_metric_variation(direction)))
    exact = coordinates(exact_stress(sp.eye(4) + t * direction)).diff(t).subs(t, 0)
    assert chain == exact
    columns.append(chain)

linear = sp.Matrix.hstack(*columns)
jacobian = sp.eye(10) + beta * linear
polynomial = sp.factor(jacobian.det(method="domain-ge"))
assert sp.expand(polynomial - (1 + 2 * beta) * (1 + 2 * beta - beta**2)) == 0
assert (contraction * metric).trace() == field.det() == 0
assert contraction == sp.Matrix([-1, 0, 0, 1]) * sp.Matrix([-1, 0, 0, 1]).T
minor = sp.factor(jacobian.minor_submatrix(7, 7).det(method="domain-ge"))
assert sp.expand(minor - (1 + 2 * beta)**2) == 0

root_two = sp.sqrt(2)
critical = 1 + root_two
kernel = sp.Matrix([
    [3 + 2 * root_two, 0, 0, -2 - root_two],
    [0, 1 + root_two, 0, 0],
    [0, 0, -1 - root_two, 0],
    [-2 - root_two, 0, 0, 1],
])
cokernel = sp.Matrix([1 + root_two, 0, 0, 2 + 2 * root_two, 0, 0, 0, 2 + root_two, 0, 1])
at_fold = jacobian.subs(beta, critical)
assert (at_fold * coordinates(kernel)).applyfunc(sp.simplify) == sp.zeros(10, 1)
assert (at_fold.T * cokernel).applyfunc(sp.simplify) == sp.zeros(10, 1)
scalar_stress = cokernel.dot(coordinates(exact_stress(sp.eye(4) + t * kernel)))
restricted = sp.cancel(scalar_stress, extension=root_two)
fold_curvature = sp.simplify(critical * restricted.diff(t, 2).subs(t, 0))
assert fold_curvature == -60 - 42 * root_two

s = sp.symbols("s", positive=True)
lorentz_square = 1 / (1 - s**2)
observer_field_square = s * lorentz_square
rest_bias = 2 * observer_field_square * lorentz_square * (1 + s)**2
expansion_square = (lorentz_square + observer_field_square) / 3
assert sp.factor(rest_bias - 2 * s / (1 - s)**2) == 0
assert sp.factor(-s * lorentz_square + observer_field_square) == 0
assert sp.factor(6 * expansion_square - 2 * (lorentz_square + observer_field_square)) == 0
weak_tilt = sp.Rational(1, 128)
weak_bias = sp.factor(rest_bias.subs(s, weak_tilt))
strong_tilt = root_two - 1
assert weak_bias == sp.Rational(256, 16129) < sp.Rational(1, 27)
assert sp.simplify(rest_bias.subs(s, strong_tilt) - critical) == 0
assert sp.simplify(observer_field_square.subs(s, strong_tilt)) == sp.Rational(1, 2)
assert sp.simplify(expansion_square.subs(s, strong_tilt) - (2 + root_two) / 6) == 0
norm_constant = 2 * (1 + 2 * sp.sqrt(3)) * (sp.Rational(3, 2) + root_two)
assert sp.simplify(27 - norm_constant).is_positive

transverse_rate, axial_rate, density, kappa = sp.symbols("H_A H_C rho kappa")
tilt_dot = -axial_rate * s * (1 - s**2)
density_dot = -density * (2 * transverse_rate + axial_rate * (1 - s**2))
bias_dot = sp.factor(sp.diff(rest_bias, s) * tilt_dot)
assert sp.factor(bias_dot / rest_bias + axial_rate * (1 + s)**2) == 0
assert sp.simplify(bias_dot.subs(s, strong_tilt) + 2 * axial_rate * critical) == 0
energy = density / (1 - s)
axial_pressure = s * energy
energy_dot = sp.diff(energy, density) * density_dot + sp.diff(energy, s) * tilt_dot
assert sp.factor(energy_dot + (2 * transverse_rate + axial_rate) * energy
                 + axial_rate * axial_pressure) == 0
rate_a_dot = -(3 * transverse_rate**2 + kappa * axial_pressure) / 2
rate_c_dot = -rate_a_dot - transverse_rate**2 - axial_rate**2 - transverse_rate * axial_rate
constraint = transverse_rate**2 + 2 * transverse_rate * axial_rate - kappa * energy
constraint_dot = (2 * (transverse_rate + axial_rate) * rate_a_dot
                  + 2 * transverse_rate * rate_c_dot - kappa * energy_dot)
assert sp.factor(constraint_dot + (2 * transverse_rate + axial_rate) * constraint) == 0
assert sp.factor(lorentz_square - s**2 * lorentz_square) == 1
det_slope = sp.simplify(polynomial.diff(beta).subs(beta, critical))
assert det_slope != 0

print(json.dumps({
    "sympy": sp.__version__,
    "ten_direct_derivatives_equal_chain_derivatives": len(columns) == 10,
    "field_invariants": ["zero", "zero"],
    "determinant": str(polynomial),
    "nine_dimensional_minor": str(minor),
    "positive_critical_bias": str(critical),
    "cokernel_second_variation": str(fold_curvature),
    "weak_tilt_magnitude": str(weak_tilt),
    "weak_dust_frame_bias": str(weak_bias),
    "critical_tilt_magnitude": str(strong_tilt),
    "critical_slice_field_square": "1/2",
    "critical_expansion_square": str((2 + root_two) / 6),
    "crossing_bias_derivative": "-2 H_C (1 + sqrt(2))",
    "critical_determinant_derivative_by_bias": str(det_slope),
    "energy_conservation_and_Hamiltonian_propagation": "zero residuals",
    "transported_clock_unit_norm": "one",
    "sufficient_coefficient_upper_bound": 27,
}, indent=2))
