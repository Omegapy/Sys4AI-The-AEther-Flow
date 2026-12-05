"""Reopen the crossing target from its spacetime metric and matter tensors."""

import json
import sympy as sp


t, x, y, z = coordinates = sp.symbols("t x y z")
a = sp.Function("A", positive=True)(t)
c = sp.Function("C", positive=True)(t)
m, w, coupling = sp.symbols("M w lambda", positive=True)
g = sp.diag(-1, a**2, a**2, c**2)
inverse = g.inv()
indices = range(4)
connection = {}
for upper in indices:
    for i in indices:
        for j in indices:
            connection[upper, i, j] = sum(
                inverse[upper, l] * (sp.diff(g[l, i], coordinates[j])
                                     + sp.diff(g[l, j], coordinates[i])
                                     - sp.diff(g[i, j], coordinates[l])) / 2
                for l in indices
            )

ricci = sp.zeros(4)
for i in indices:
    for j in indices:
        ricci[i, j] = sum(
            sp.diff(connection[k, i, j], coordinates[k])
            - sp.diff(connection[k, i, k], coordinates[j])
            + sum(connection[k, k, l] * connection[l, i, j]
                  - connection[k, j, l] * connection[l, i, k] for l in indices)
            for k in indices
        )
ricci_mixed = inverse * ricci
einstein = ricci_mixed - sp.eye(4) * ricci_mixed.trace() / 2
ha, hc = sp.diff(a, t) / a, sp.diff(c, t) / c
transverse = -(sp.diff(ha + hc, t) + ha**2 + hc**2 + ha * hc)
axial = -(2 * sp.diff(ha, t) + 3 * ha**2)
expected = sp.diag(-(ha**2 + 2 * ha * hc), transverse, transverse, axial)
assert (einstein - expected).applyfunc(sp.simplify) == sp.zeros(4)

amplitude = sp.sqrt(m * w / coupling)
field = sp.zeros(4)
field[0, 1] = -amplitude / c
field[1, 0] = -field[0, 1]
field[3, 1] = amplitude
field[1, 3] = -amplitude
volume = a**2 * c
raised_density = volume * inverse * field * inverse
assert all(sum(sp.diff(raised_density[i, j], coordinates[i]) for i in indices) == 0
           for j in indices)
assert all(sp.diff(field[i, j], coordinates[k]) + sp.diff(field[j, k], coordinates[i])
           + sp.diff(field[k, i], coordinates[j]) == 0
           for i in indices for j in indices for k in indices if i < j < k)

gamma = sp.sqrt(1 + w**2 / c**2)
tilt = w / (gamma * c)
u = sp.Matrix([gamma, 0, 0, -w / c**2])
lower_u = g * u
density = m / (volume * gamma)
assert sp.simplify(u.dot(lower_u) + 1) == 0
assert sp.simplify(sum(sp.diff(volume * density * u[i], coordinates[i]) for i in indices)) == 0
for k in indices:
    acceleration = sum(u[i] * sp.diff(u[k], coordinates[i]) for i in indices)
    acceleration += sum(connection[k, i, j] * u[i] * u[j] for i in indices for j in indices)
    assert sp.simplify(acceleration) == 0

first = field * inverse * field.T
trace = sp.simplify((first * inverse).trace())
assert trace == 0 and field.det() == 0
stress = density * lower_u * lower_u.T + coupling * (first - g * trace / 4)
epsilon = density / (1 - tilt)
target = sp.diag(-epsilon, 0, 0, tilt * epsilon)
assert (inverse * stress - target).applyfunc(sp.simplify) == sp.zeros(4)
bias = sp.simplify(2 * coupling * (u.T * first * u)[0] / density)
assert sp.simplify(bias - 2 * tilt / (1 - tilt)**2) == 0
assert sp.simplify(sp.diff(bias, t) + hc * (1 + tilt)**2 * bias) == 0

print(json.dumps({
    "sympy": sp.__version__,
    "mixed_einstein_tensor": "All sixteen entries agree with the two scale-factor equations and the Hamiltonian constraint.",
    "maxwell": "Both exterior closure and densitized divergence vanish.",
    "dust": "The unit future velocity is geodesic and the densitized mass current is conserved.",
    "total_mixed_stress": "diag(-epsilon, 0, 0, s*epsilon), including cancellation of both mixed momentum entries.",
    "rest_frame": "The stress contraction with u twice gives beta=2s/(1-s)^2 and its derivative is -H_C(1+s)^2 beta.",
}, indent=2))
