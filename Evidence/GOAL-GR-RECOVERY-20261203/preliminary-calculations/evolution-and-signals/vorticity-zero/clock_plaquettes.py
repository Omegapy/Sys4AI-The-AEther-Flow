"""Evaluate the boundary clock offset and the finite-difference vorticity matrix."""
import json
from fractions import Fraction

import mpmath as mp


mp.mp.dps = 32
EPSILON = mp.mpf(1) / 8


def density_factor(x, y, z):
    transverse = mp.sin(x)**2 + mp.sin(y)**2
    energy = 3 - EPSILON**2 * transverse * (1 - mp.cos(z))**2
    momentum_sq = EPSILON**2 * transverse * mp.sin(z)**2
    return mp.sqrt(energy**2 - momentum_sq)


def material_velocity(x, y, z):
    factor = EPSILON * mp.sin(z) / density_factor(x, y, z)
    return (factor * mp.sin(y), -factor * mp.sin(x), 0)


def clock_offset(normal, center, radius, velocity=material_velocity):
    first, second = (normal + 1) % 3, (normal + 2) % 3

    def edge(tangent, fixed, side):
        def reading(s):
            point = list(center)
            point[tangent] += s
            point[fixed] += side * radius
            return velocity(*point)[tangent]

        return mp.quad(reading, [-radius, radius])

    return (edge(first, second, -1) + edge(second, first, 1)
            - edge(first, second, 1) - edge(second, first, -1))


def measure(radius):
    origin = [mp.mpf(0)] * 3
    matrix = mp.matrix(3)
    for along in range(3):
        shifted = origin.copy()
        shifted[along] = radius
        for normal in range(3):
            positive = clock_offset(normal, shifted, radius)
            negative = clock_offset(normal, [-x for x in shifted], radius)
            matrix[normal, along] = (positive - negative) / (8 * radius**3)
    average_inverse = mp.quad(lambda t: 1 / density_factor(radius, t, radius),
                              [-radius, radius]) / (2 * radius)
    slope = EPSILON * (mp.sin(radius) / radius)**2 * average_inverse
    assert mp.mnorm(matrix - mp.diag([slope, slope, -2 * slope])) < mp.mpf("1e-28")
    assert all(abs(clock_offset(i, origin, radius)) < mp.mpf("1e-28") for i in range(3))
    # Spatially varying clock offsets B = d(x*y + y*z + z*x) give zero circulation.
    exact = lambda x, y, z: (y + z, x + z, x + y)
    assert all(abs(clock_offset(i, shifted, radius, exact)) < mp.mpf("1e-28") for i in range(3))
    assert abs(slope - EPSILON / 3) <= EPSILON * radius**2 / 9
    return {"radius": mp.nstr(radius, 5), "diagonal": [mp.nstr(matrix[i, i], 16) for i in range(3)],
            "determinant": mp.nstr(mp.det(matrix), 16),
            "largest_off_diagonal": mp.nstr(max(abs(matrix[i, j]) for i in range(3)
                                                for j in range(3) if j != i), 3)}


if __name__ == "__main__":
    eps, rmax = Fraction(1, 8), Fraction(1, 4)
    assert 9 - 5 * eps**2 * rmax**4 > 4  # The lower bound ensures f > 2.
    assert eps**2 * rmax**2 / 6 <= Fraction(1, 9)
    rows = [measure(mp.mpf(1) / n) for n in (4, 8, 16)]
    print(json.dumps({"measurements": rows, "limiting_diagonal": ["1/24", "1/24", "-1/12"],
                      "limit_determinant": "-1/6912",
                      "uniform_diagonal_coefficient_error_bound": "r^2/72 for 0<r<=1/4",
                      "exact_clock_gauge_control": "zero circulation"}, indent=2, sort_keys=True))
