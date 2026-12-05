"""Check oscillator transport while two material label pairs preserve its initial data."""
import json

import sympy as sp


q0, p0, time = sp.symbols("q0 p0 t", real=True)
mass, frequency = sp.symbols("m w", positive=True)
phase = frequency * time
q = q0 * sp.cos(phase) + p0 * sp.sin(phase) / frequency
p = p0 * sp.cos(phase) - frequency * q0 * sp.sin(phase)
mu = mass + (p0**2 + frequency**2 * q0**2) / 2
theta_change = (mass * time - (p0**2 - frequency**2 * q0**2)
                * sp.sin(2 * phase) / (4 * frequency) + p0 * q0 * sp.sin(phase)**2)


def zero(expr):
    return sp.simplify(sp.trigsimp(sp.expand_trig(expr))) == 0


assert q.subs(time, 0) == q0 and p.subs(time, 0) == p0
assert theta_change.subs(time, 0) == 0
assert zero(q.diff(time) - p) and zero(p.diff(time) + frequency**2 * q)
assert zero(theta_change.diff(time) - (mu - p**2))
for prepared, expected in [(q0, p0), (p0, 0)]:
    assert zero(theta_change.diff(prepared) + p * q.diff(prepared) - expected)

# For k=2 a coordinate antiderivative of D_z, with the two residual components,
# gives all three coefficients for any D. Test a preparation with nonzero D_z.
x, y, z = sp.symbols("x y z", real=True)
spatial = (x, y, z)
D = (sp.sin(y*z) + x**2, sp.cos(x*z) - y, x*y + z**2)
initial_potential = sp.integrate(D[2], z) + sp.sin(x*y)
coefficients = (D[0] - initial_potential.diff(x), D[1] - initial_potential.diff(y))
contact = [initial_potential.diff(axis) + coefficients[0] * x.diff(axis)
           + coefficients[1] * y.diff(axis) for axis in spatial]
assert all(zero(a - b) for a, b in zip(contact, D))

# A smooth fixed-energy phase profile cannot contribute a spatial two-form.
phase0 = sp.sin(x*y) + z
amplitude = sp.symbols("A", positive=True)
uniform_q = amplitude * sp.sin(phase0)
uniform_p = frequency * amplitude * sp.cos(phase0)
for i, a in enumerate(spatial):
    for b in spatial[i+1:]:
        assert zero(uniform_p.diff(a)*uniform_q.diff(b) - uniform_p.diff(b)*uniform_q.diff(a))
linear = sp.diag(sp.Rational(1,24), sp.Rational(1,24), -sp.Rational(1,12))
assert zero((-mu * linear).det() - mu**3/6912)
print(json.dumps({"arbitrary_initial_clock": "preserved for all real q0,p0",
                  "proper_time_residual": 0, "spatial_contact_transport_residuals": [0,0],
                  "two_label_pair_test_residuals": [0,0,0],
                  "fixed_energy_two_form_components": [0,0,0],
                  "fixed_energy_obstruction_determinant": "mu^3/6912"},
                 indent=2, sort_keys=True))
