"""Replay an exact mixed scalar, Maxwell and rotating-dust constraint witness."""

from fractions import Fraction as Q
from itertools import product
import json


def dot(left, right):
    return sum(a * b for a, b in zip(left, right))


def cross(a, b):
    return (a[1]*b[2] - a[2]*b[1], a[2]*b[0] - a[0]*b[2],
            a[0]*b[1] - a[1]*b[0])


epsilon = Q(1, 8)
minimum_energy = 3 - epsilon**2 - 5 * epsilon**2 / 2
maximum_momentum = epsilon + 2 * epsilon**2
velocity_bound = maximum_momentum / minimum_energy
minimum_density = minimum_energy * (1 - velocity_bound**2)
bias_bound = (1 + velocity_bound) / (1 - velocity_bound) * 3 * epsilon**2 / minimum_density
assert minimum_energy == Q(377, 128) and velocity_bound == Q(20, 377)
assert bias_bound == Q(2262, 127449) < Q(1, 27)


def frame_data(sinx, cosx, cosy):
    shear = epsilon * cosx
    second_fundamental = ((-1, shear, 0), (shear, -1, 0), (0, 0, -1))
    trace = sum(second_fundamental[i][i] for i in range(3))
    square = sum(dot(row, row) for row in second_fundamental)
    geometric_energy = Q(trace**2 - square, 2)
    geometric_momentum = (0, -epsilon*sinx, 0)
    electric = (epsilon, epsilon, 0)
    magnetic = (0, epsilon*cosx, 0)
    scalar_gradient = (0, epsilon*cosy, 0)
    scalar_momentum = tuple(-epsilon*x for x in scalar_gradient)
    scalar_energy = (epsilon**2 + dot(scalar_gradient, scalar_gradient)) / 2
    flux = cross(electric, magnetic)
    em_energy = (dot(electric, electric) + dot(magnetic, magnetic)) / 2

    energy = geometric_energy - scalar_energy - em_energy
    momentum = tuple(geometric_momentum[i] - scalar_momentum[i] - flux[i] for i in range(3))
    velocity = tuple(p/energy for p in momentum)
    speed_squared = dot(velocity, velocity)
    lorentz_squared = 1/(1-speed_squared)
    density = energy/lorentz_squared
    assert energy >= minimum_energy and speed_squared <= velocity_bound**2
    assert density >= minimum_density
    assert density*lorentz_squared + scalar_energy + em_energy == geometric_energy
    assert tuple(density*lorentz_squared*velocity[i] + scalar_momentum[i] + flux[i]
                 for i in range(3)) == geometric_momentum

    # Contract the normal-frame Maxwell stress with the dust four-velocity.
    spatial_stress_vv = em_energy*speed_squared - dot(electric, velocity)**2 - dot(magnetic, velocity)**2
    em_dust_energy = lorentz_squared*(em_energy - 2*dot(flux, velocity) + spatial_stress_vv)
    bias = 2*em_dust_energy/density
    assert 0 < bias <= bias_bound
    return energy, momentum, density, bias


angles = [(Q(0), Q(1)), (Q(3,5), Q(4,5)), (Q(-4,5), Q(-3,5)), (Q(1), Q(0))]
for (sinx, cosx), (_, cosy) in product(angles, repeat=2):
    frame_data(sinx, cosx, cosy)
energy, momentum, density, bias = frame_data(Q(0), Q(1), Q(1))
det = energy**2 - dot(momentum, momentum)
# At the marked point D' = P_z' = 0. For U_y=P_y/sqrt(det),
# det**(3/2) * partial_x U_y = partial_x P_y * (D**2-P_z**2).
vorticity_numerator = -epsilon*(energy**2 - momentum[2]**2)
assert vorticity_numerator < 0 and momentum[0] == 0
result = {
    "units": "kappa=lambda=1",
    "exact_phase_pairs_replayed": len(angles)**2,
    "uniform_dust_normal_energy_lower": str(minimum_energy),
    "uniform_dust_3_speed_upper": str(velocity_bound),
    "uniform_proper_dust_density_lower": str(minimum_density),
    "uniform_rest_field_bias_upper": str(bias_bound),
    "sufficient_chart_threshold": "1/27",
    "marked_point": {
        "normal_dust_momentum": [str(p) for p in momentum],
        "normal_electric_dot_magnetic": str(epsilon**2),
        "normal_poynting_z": str(epsilon**2),
        "proper_dust_density": str(density),
        "actual_dust_frame_bias": str(bias),
        "spatial_vorticity_component_times_det_to_three_halves": str(vorticity_numerator),
    },
}
print(json.dumps(result, indent=2, sort_keys=True))
