"""Check the initial constraints and their first derivatives on an analytic dust slab."""
import json
import sympy as sp

x, y, z = coords = sp.symbols("x y z", real=True)
epsilon = sp.Rational(1, 8)
metric = sp.eye(3)
k = -metric
gradient = sp.Matrix([0, epsilon*sp.cos(y), 0])
potential = epsilon*sp.sin(x)
magnetic = sp.Matrix([0, -sp.diff(potential, x), 0])
magnetic2, scalar2 = magnetic.dot(magnetic), gradient.dot(gradient)
rho = 3 - (magnetic2 + scalar2)/2
energy = sp.simplify(rho + (magnetic2+scalar2)/2)
stress = (gradient*gradient.T - scalar2*metric/2
          + magnetic2*metric/2 - magnetic*magnetic.T)
hdot = -2*k
inversedot = -hdot
kdot = (sp.trace(k)*k - 2*k*k - stress
        + (sp.trace(stress)-energy)*metric/2)
mixed_dot = inversedot*k + kdot
k_trace_dot = sp.trace(mixed_dot)
assert sp.trace(k)**2 - sp.trace(k*k) - 2*energy == 0
assert all(sum(sp.diff(k[j,i],coords[j]) for j in range(3))
           - sp.diff(sp.trace(k),coords[i]) == 0 for i in range(3))

# The scalar velocity and densitized electric field vanish at t=0.
phi_velocity_dot = sp.diff(gradient[1], y)
electric_z_dot = -sp.diff(potential, x, 2)
assert phi_velocity_dot == -epsilon*sp.sin(y)
assert electric_z_dot == epsilon*sp.sin(x)
assert sp.diff(electric_z_dot,z) == 0 and sp.diff(magnetic[1],y) == 0

# Here hdot is spatially constant, so variation of the spatial Christoffels
# and of the spatial curvature drops out only on this slice.
energy_dot = -3*rho - scalar2 - 2*magnetic2
hamiltonian_dot = 2*sp.trace(k)*k_trace_dot - 2*sp.trace(k*mixed_dot) - 2*energy_dot
momentum_dot = sp.Matrix([electric_z_dot*sp.diff(potential,x),
                          -phi_velocity_dot*gradient[1], 0])
residual = sp.Matrix([sum(sp.diff(mixed_dot[j,i],coords[j]) for j in range(3))
                      - sp.diff(k_trace_dot,coords[i]) for i in range(3)]) - momentum_dot
assert sp.expand(hamiltonian_dot) == 0 and residual.applyfunc(sp.simplify) == sp.zeros(3,1)
rho_min = 3 - epsilon**2
bias_max = epsilon**2/rho_min
assert rho_min == sp.Rational(191,64) and bias_max == sp.Rational(1,191)
assert 1-2*bias_max > 0 and 1-bias_max > 0
print(json.dumps({
    "amplitude": str(epsilon), "density_lower_bound": str(rho_min),
    "bias_upper_bound": str(bias_max),
    "initial_scalar_velocity_derivative": str(phi_velocity_dot),
    "initial_densitized_electric_derivative_z": str(electric_z_dot),
    "einstein_constraint_values": [0,0,0,0],
    "einstein_constraint_time_derivatives": [0,0,0,0],
    "maxwell_constraint_values_and_time_derivatives": [0,0,0,0],
}, indent=2, sort_keys=True))
