"""Rational bounds for the reception time and frequency between two fixed dust observers."""

from fractions import Fraction as F
import json


def distance_partial(root_time, epsilon, degree):
    """Integrate the finite geometric series after the change of variable x = y³."""
    total = F(0)
    for power in range(degree + 1):
        exponent = 3 * power + 4
        total += (-epsilon) ** power * (root_time ** exponent - 1) / exponent
    return 3 * (1 + epsilon) * total


def ratio(root_time, epsilon):
    return root_time * (1 + epsilon) / (1 + epsilon * root_time ** 3)


def round_outwards(lower, upper, places):
    scale = 10 ** places
    low = int(lower * scale)
    high = -(-upper.numerator * scale // upper.denominator)

    def formatted(n):
        return f"{n // scale}.{n % scale:0{places}d}"

    return [formatted(low), formatted(high)]


def fixed_distance_example():
    epsilon, distance = F(1, 64), F(45, 4)
    lo, hi = F(2), F(21, 10)
    assert distance_partial(lo, epsilon, 20) < distance
    assert distance_partial(hi, epsilon, 21) > distance
    for _ in range(35):
        middle = (lo + hi) / 2
        low_d = distance_partial(middle, epsilon, 21)
        high_d = distance_partial(middle, epsilon, 20)
        if high_d < distance:
            lo = middle
        elif low_d > distance:
            hi = middle
        else:
            raise ArithmeticError("Use a higher degree to certify the distance sign.")
    assert distance_partial(lo, epsilon, 20) < distance < distance_partial(hi, epsilon, 21)
    assert 2 * epsilon * hi ** 3 < 1
    return {"epsilon": "1/64", "fixed_dimensionless_distance": "45/4",
            "arrival_time_T_over_Tstar": round_outwards(lo ** 3, hi ** 3, 8),
            "received_over_emitted": round_outwards(ratio(lo, epsilon), ratio(hi, epsilon), 8),
            "integration_degrees": [20, 21], "bisections": 35}


def variation_bounds():
    # I(y,e) is integrated up to the unknown arrival y; f = I_y.
    e, cube_root_upper = F(1, 64), F(21, 10)
    assert cube_root_upper ** 3 > 9
    assert F(65, 73) * F(3, 4) * (18 - 1) > F(45, 4)
    f_lower = 2 * F(65, 73)
    i_e = cube_root_upper * 32
    i_ee = 2 * 9 * cube_root_upper * 32
    f_e = cube_root_upper * 8
    f_y = (1 + e) * (F(1, 12) + e * cube_root_upper)
    f_ye = F(8, 12) + cube_root_upper + 2 * e * f_e
    f_ee = 2 * 9 * cube_root_upper * 8
    f_yy = (1 + e) * (F(2, 9 * 32) + 2 * e / 12 + 2 * e ** 2 * cube_root_upper)
    assert i_e / f_lower < 38 and f_y < F(1, 8)
    assert (i_ee + 2 * f_e * 38 + f_y * 38 ** 2) / f_lower < 1600
    assert f_ye < F(10, 3) and f_ee < 303 and f_yy < F(1, 90)
    bound = (f_ee + 2 * f_ye * 38 + f_yy * 38 ** 2 + f_y * 1600) / 2
    assert bound < 400
    arrival_prime = (F(3, 7) * (128 - 1) - F(45, 4)) / 2
    frequency_prime = arrival_prime / 12 + 2 * (1 - 8)
    assert arrival_prime == F(1209, 56) and frequency_prime == -F(2733, 224)
    return {"epsilon_interval": ["0", "1/64"], "arrival_at_zero": "8",
            "arrival_derivative_at_zero": str(arrival_prime), "ratio_at_zero": "2",
            "ratio_derivative_at_zero": str(frequency_prime),
            "uniform_upper_bound_on_absolute_ratio_remainder_over_epsilon_squared": "400"}


if __name__ == "__main__":
    print(json.dumps({"variation": variation_bounds(), "sample": fixed_distance_example()}, indent=2))
