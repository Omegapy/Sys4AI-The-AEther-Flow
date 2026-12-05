"""Verify the oscillator primitive and a closed, constrained Einstein-dust example."""
import json
import sympy as sp

m, omega = sp.symbols("m omega", positive=True)
p, q, x = sp.symbols("p q x", real=True)
mu = m + (p**2 + omega**2*q**2)/2
primitive_p = -q / (2*m*mu)
primitive_q = p / (2*m*mu)
curvature = sp.factor(sp.diff(primitive_q, p) - sp.diff(primitive_p, q))
assert sp.simplify(curvature - 1/mu**2) == 0

# Hamiltonian and momentum constraints use k = -1/2 L_n h, kappa = 1.
a = sp.Rational(1, 8)
shear_y, shear_z = a*sp.sin(x), -a*sp.cos(x)
k = sp.Matrix([[-1, shear_y, shear_z], [shear_y, -1, 0], [shear_z, 0, -1]])
energy = sp.trigsimp((sp.trace(k)**2 - sp.trace(k*k))/2)
momentum = k.row(0).diff(x).T
speed2 = sp.trigsimp(momentum.dot(momentum)/energy**2)
rho = sp.factor(energy*(1-speed2))
lorentz = 1/sp.sqrt(1-speed2)
velocity_form = sp.simplify(lorentz*momentum/energy)
assert energy == sp.Rational(191, 64) and speed2 == sp.Rational(64, 36481)
assert rho > 0 and sp.simplify(rho*lorentz**2 - energy) == 0
assert (rho*lorentz**2*momentum/energy - momentum).applyfunc(sp.simplify) == sp.zeros(3,1)
curl = sp.Matrix([0, -sp.diff(velocity_form[2], x), sp.diff(velocity_form[1], x)])
helicity_density = sp.trigsimp(velocity_form.dot(curl))
helicity = sp.factor((2*sp.pi)**2 * sp.integrate(helicity_density, (x, 0, 2*sp.pi)))
assert helicity == -512*sp.pi**3/36417
assert (curl + velocity_form).applyfunc(sp.simplify) == sp.zeros(3, 1)

# Revised contact action with two advected angular labels on the material torus.
I = sp.symbols("I", positive=True)
tau = sp.symbols("tau", real=True)
alpha = omega*tau
q_field = sp.sqrt(2*I/omega)*sp.sin(alpha)
p_field = sp.sqrt(2*I*omega)*sp.cos(alpha)
theta = m*tau - I*sp.sin(alpha)*sp.cos(alpha)
mu_const = m + I*omega
assert sp.simplify(sp.diff(theta,tau) + p_field*sp.diff(q_field,tau) - mu_const) == 0
assert sp.simplify(sp.diff(q_field,tau) - p_field) == 0
assert sp.simplify(sp.diff(p_field,tau) + omega**2*q_field) == 0
labels_momenta = -mu_const*velocity_form
assert labels_momenta.diff(tau) == sp.zeros(3,1)
print(json.dumps({
    "energy": str(energy), "proper_density": str(rho), "speed_squared": str(speed2),
    "vorticity_amplitude_squared": str(-helicity_density), "helicity": str(helicity),
    "clock_primitive_curvature": "1/mu**2",
    "augmented_contact_in_material_coordinates": "-mu*u_flat",
}, indent=2, sort_keys=True))
