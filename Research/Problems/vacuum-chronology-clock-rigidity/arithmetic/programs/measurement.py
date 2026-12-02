"""Exact clock, tensor and light-signal checks. Run with Python 3 from any directory."""

from fractions import Fraction as Q
from itertools import product
import json


SIGN = (-1, 1, 1, 1)
INDICES = range(4)
DIMS = tuple(product(INDICES, repeat=4))
PAST, FUTURE = -1, Q(17, 4)


def eta(i, j):
    return SIGN[i] if i == j else 0


def connection_numerator(p, a, i, j):
    """S Gamma^a_ij of g' = eta / S² from the metric derivative."""
    return -(a == i) * p[j] - (a == j) * p[i] + eta(i, j) * SIGN[a] * p[a]


def full_curvature(constant, linear, h):
    """For S=c+b.x+(h/2)eta(x,x), certify every coefficient of S² R."""
    # The coordinate polynomial S² R^a_bij has degree at most two in each
    # variable. Three distinct nodes per axis certify the polynomial identity
    # by one-variable interpolation successively on all four axes.
    hessian = [[h * eta(i, j) for j in INDICES] for i in INDICES]
    derivative_c = {
        (i, a, j, b): connection_numerator(hessian[i], a, j, b)
        for i, a, j, b in DIMS
    }
    component_checks = 0
    # Coordinates are n/8, so S64=64 S, p8=8 dS, C8=8 S Gamma.
    for n in product((8, 16, 24), (-1, 0, 1), (-1, 0, 1), (-1, 0, 1)):
        s64 = (64 * constant + 8 * sum(v * u for v, u in zip(linear, n))
               + (h // 2) * sum(s * u * u for s, u in zip(SIGN, n)))
        p8 = [8 * linear[i] + h * SIGN[i] * n[i] for i in INDICES]
        assert s64 > 0 and sum(s * v * v for s, v in zip(SIGN, p8)) == 2 * h * s64
        c8 = [[[connection_numerator(p8, a, i, j) for j in INDICES]
               for i in INDICES] for a in INDICES]
        for a, b, i, j in DIMS:
            derivative = (s64 * (derivative_c[i, a, j, b] - derivative_c[j, a, i, b])
                          - p8[i] * c8[a][j][b] + p8[j] * c8[a][i][b])
            products = sum(c8[a][i][e] * c8[e][j][b] - c8[a][j][e] * c8[e][i][b]
                           for e in INDICES)
            assert derivative + products == 0, (n, a, b, i, j, derivative, products)
            component_checks += 1
    return component_checks


def changed_record():
    def m(t):
        return Q(9 + 5 * t, 9 - 2 * t)

    def q_without_log(t):
        return Q((9 + 5 * t) * (9 - 2 * t), 63)

    # M'/M = [5(9-2t)+2(9+5t)]/[(9+5t)(9-2t)].
    assert (5 * 9 + 2 * 9, 5 * -2 + 2 * 5) == (63, 0)
    assert [m(t) for t in (0, 1, 3, 4)] == [1, 2, 8, 29]
    assert m(1) / m(0) == 2**1 and m(3) / m(1) == 2**2
    assert 2**1 < m(4) / m(3) < 2**2
    center_t, center_x = Q(27, 20), Q(63, 20)
    assert max(center_t - PAST, FUTURE - center_t) == Q(29, 10) < center_x
    assert center_x - Q(29, 10) == Q(1, 4)
    assert 10 * (center_x**2 - center_t**2) == 81
    assert 20 * center_t == 27 and -20 * center_x == -63
    ends = [q_without_log(t) for t in (PAST, FUTURE)]
    assert ends == [Q(44, 63), Q(121, 504)]
    assert all(0 < v < 1 for v in ends)  # multiply by 0 < ln 2 < 1
    return {"base_two_primitive_arguments": ["1", "2", "8", "29"],
            "source_intervals": ["1", "2", "1"],
            "target_intervals": ["1", "2", "log2(29/8)"],
            "third_interval_bounds": ["1", "2"],
            "tip_scales_divided_by_ln_two": list(map(str, ends)),
            "normalized_target_proper_acceleration": "ln(2)"}


def shared_geodesic():
    k = Q(1, 6)

    def elapsed(t, u):
        return Q(u - t, 1) / (k * (t + 2) * (u + 2))

    assert elapsed(0, 1) == 1 and elapsed(1, 3) == Q(4, 5)
    tip_scales = [k * (t + 2)**2 for t in (PAST, FUTURE)]
    assert tip_scales == [Q(1, 6), Q(625, 96)]
    assert tip_scales[0] * tip_scales[1] == Q(25, 24)**2
    target_diameter = (FUTURE - PAST) * Q(24, 25)
    assert target_diameter == Q(126, 25) < FUTURE - PAST
    return {"source_intervals": ["1", "2"], "target_intervals": ["1", "4/5"],
            "tip_scales": list(map(str, tip_scales)), "source_diameter": str(FUTURE - PAST),
            "target_diameter": str(target_diameter), "target_proper_acceleration": "0"}


def radar():
    L, r, eps = 3, 4, Q(1, 2)
    hypotenuse = 5
    assert L**2 + r**2 == hypotenuse**2
    f = eps * (hypotenuse - L)
    emit, reflect, receive, clock_event = -r, 0, r, Q(1, 2)
    assert reflect < clock_event < reflect + f
    assert r**2 - (reflect - clock_event)**2 == Q(63, 4)
    legs = (reflect + f - emit, receive - (reflect + f))
    assert legs == (5, 3) and sum(legs) == receive - emit == 8
    assert -1 + (eps * r / hypotenuse)**2 == Q(-21, 25)
    assert eps / L == Q(1, 6)
    return {"t_P_Q": ["0", "1/2"], "T_P_Q": ["1", "1/2"], "squared_separation": "63/4",
            "central_echo": 8, "t_coordinate_legs": [4, 4], "T_coordinate_legs": [5, 3],
            "gradient_norm_squared_at_P": "-21/25", "center_principal_curvature_magnitude": "1/6"}


def main():
    results = {"asymmetric": changed_record(), "both_geodesic": shared_geodesic(), "radar": radar()}
    results["riemann"] = {
        "system": "four space-time variables, 3 nodes on each axis, 256 tensor components",
        "asymmetric_zero_numerators": full_curvature(81, (27, -63, 0, 0), 20),
        "both_geodesic_zero_numerators": full_curvature(4, (4, 0, 0, 0), -2),
        "certification": "degree at most two in each variable; tensor product interpolation",
    }
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
