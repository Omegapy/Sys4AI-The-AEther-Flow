"""Enclose the short-return scalar-only ratio and material-clock ratio at the same fields."""
from fractions import Fraction as Q
from math import isqrt
import json


def invert_bias(bias):
    lo, hi = Q(0), Q(1)
    for _ in range(64):
        t = (lo + hi) / 2
        if t**4 * (1 + t) <= bias**4 * (1 - t)**3:
            lo = t
        else:
            hi = t
    return lo, hi


def speed_squared(t):
    return (1 + t + 2 * t**2) / ((1 + t) * (1 + 2 * t))


def outward_root(value, denominator, degree):
    scaled = value * denominator**degree
    root = isqrt(scaled.numerator // scaled.denominator)
    if degree == 4:
        root = isqrt(root)
    assert Q(root, denominator)**degree <= value < Q(root + 1, denominator)**degree
    return Q(root, denominator), Q(root + 1, denominator)


def bounds(bias):
    t1lo, t1hi = invert_bias(bias)
    t2lo, t2hi = invert_bias(4 * bias)
    assert 0 < t1lo < t1hi < t2lo < t2hi and 2 * t2hi**2 < 1
    # On the stated interval the direct axial speed decreases.
    scalar_squared_low = speed_squared(t1hi) / speed_squared(t2lo)
    scalar_squared_high = speed_squared(t1lo) / speed_squared(t2hi)
    material_fourth_low = (1 - t1hi**2) / (1 - t2lo**2)
    material_fourth_high = (1 - t1lo**2) / (1 - t2hi**2)
    denominator = 10**12
    scalar = [outward_root(scalar_squared_low, denominator, 2)[0],
              outward_root(scalar_squared_high, denominator, 2)[1]]
    material = [outward_root(material_fourth_low, denominator, 4)[0],
                outward_root(material_fourth_high, denominator, 4)[1]]
    assert scalar[0] > material[1] > 1
    return {
        "low_field_bias": str(bias),
        "high_field_bias": str(4 * bias),
        "incremental_scalar_and_material_limits": "1",
        "direct_scalar_only": [str(q) for q in scalar],
        "direct_phase_per_scalar": [str(q) for q in material],
        "direct_scalar_decimals": [f"{float(q):.12f}" for q in scalar],
        "direct_material_decimals": [f"{float(q):.12f}" for q in material],
    }


if __name__ == "__main__":
    print(json.dumps([bounds(x) for x in (Q(1, 16), Q(1, 18), Q(1, 10000))], indent=2))
