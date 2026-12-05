"""Verify the single axial sign transition on the connected affine magnetic branch."""

from fractions import Fraction as F
import json
import sympy as sp


def sign_identities():
    x, eta = sp.symbols("x eta", positive=True)
    p = sp.sqrt(x)
    z = 2 * (x - 1) / (x + 1) ** 2
    seed = 4 * p ** 3 / (x + 1) ** 2
    f = (1 - eta) * seed + eta * (1 + z)
    fp = (1 - eta) * p + eta
    fpp = (1 - eta) * (x + 1) ** 3 / (4 * p * (3 - x))
    n = fp ** 2 * (f - z * fp) - f * fpp * (f - 3 * z * fp)
    b0 = (3 * x ** 2 - 4 * x - 3) / (2 * (x - 3))
    b1 = (x ** 3 + 9 * x ** 2 - 21 * x - 5) / (8 * p * (x - 3))
    polynomial = (1 - eta) ** 2 * b0 + 2 * eta * (1 - eta) * b1 + eta ** 2
    assert sp.simplify(sp.diff(f, x) / sp.diff(z, x) - fp) == 0
    assert sp.simplify(sp.diff(fp, x) / sp.diff(z, x) - fpp) == 0
    assert sp.factor(n - eta * polynomial) == 0
    slope0 = 3 * (x - 5) * (x - 1) / (2 * (x - 3) ** 2)
    slope1 = slope0 * (x ** 2 + 4 * x - 1) / (8 * x ** sp.Rational(3, 2))
    assert sp.simplify(sp.diff(b0, x) - slope0) == 0
    assert sp.simplify(sp.diff(b1, x) - slope1) == 0
    assert b0.subs(x, 1) == b1.subs(x, 1) == 1
    assert sp.limit((3 - x) * b0, x, 3) == -6
    assert sp.limit((3 - x) * b1, x, 3) == -5 / sp.sqrt(3)
    u = sp.symbols("u", positive=True)
    gap = ((u - 1) ** 2 * (u ** 4 - 10 * u ** 3 - 12 * u ** 2 + 2 * u - 5)
           / (8 * u * (u ** 2 - 3)))
    assert sp.simplify((b1 - b0).subs(x, u ** 2) - gap) == 0
    lower_limit = (2 + sp.sqrt(13)) / 3
    assert sp.simplify(b0.subs(x, lower_limit)) == 0
    half = polynomial.subs({eta: sp.Rational(1, 2), x: u ** 2})
    half_factor = (u + 1) ** 4 * (u ** 2 + 2 * u - 5) / (16 * u * (u ** 2 - 3))
    assert sp.factor(half - half_factor) == 0
    # The continuous regularization H=(3-x)N/eta vanishes at (eta,x)=(1,3).
    h = sp.factor((3 - x) * polynomial)
    assert sp.simplify(sp.diff(h, x).subs({x:3, eta:1})) == -1
    assert sp.simplify(sp.diff(h, eta).subs({x:3, eta:1})) == 10 / sp.sqrt(3)
    return {"normalized_sign_factor": "N / eta",
            "coefficient_derivatives": [str(slope0), str(slope1)],
            "residues_in_3_minus_x": ["-6", "-5/sqrt(3)"],
            "critical_P_at_half_direct_fraction": "sqrt(6)-1",
            "critical_x_limit_eta_to_zero_from_above": "(2+sqrt(13))/3",
            "limit_of_(3-xcrit)/(1-eta)_at_eta_one": "10/sqrt(3)"}


def normalized_n(p, eta):
    x = p * p
    b0 = (3 * x ** 2 - 4 * x - 3) / (2 * (x - 3))
    b1 = (x ** 3 + 9 * x ** 2 - 21 * x - 5) / (8 * p * (x - 3))
    return (1 - eta) ** 2 * b0 + 2 * eta * (1 - eta) * b1 + eta ** 2


def bias_fourth_power(p, eta):
    x = p * p
    z = 2 * (x - 1) / (x + 1) ** 2
    f = (1 - eta) * 4 * p ** 3 / (x + 1) ** 2 + eta * (1 + z)
    d = f - 2 * z * ((1 - eta) * p + eta)
    return z ** 4 * f / d ** 3


def decimal_bounds(lower, upper, places=7):
    scale = 10 ** places
    lower_n = lower.numerator * scale // lower.denominator
    upper_n = -(-upper.numerator * scale // upper.denominator)
    def fmt(n):
        return f"{n // scale}.{n % scale:0{places}d}"
    return [fmt(lower_n), fmt(upper_n)]


def fourth_root_interval(value):
    lo, hi = F(0), F(2)
    assert lo ** 4 <= value < hi ** 4
    for _ in range(48):
        middle = (lo + hi) / 2
        if middle ** 4 <= value:
            lo = middle
        else:
            hi = middle
    return lo, hi


def transition(eta):
    lo, hi = F(1), F(173205, 100000)
    assert hi ** 2 < 3 and normalized_n(lo, eta) > 0 > normalized_n(hi, eta)
    for _ in range(48):
        middle = (lo + hi) / 2
        if normalized_n(middle, eta) > 0:
            lo = middle
        else:
            hi = middle
    assert normalized_n(lo, eta) > 0 and normalized_n(hi, eta) <= 0
    b_lo, _ = fourth_root_interval(bias_fourth_power(lo, eta))
    _, b_hi = fourth_root_interval(bias_fourth_power(hi, eta))
    return {"eta": str(eta), "critical_P": decimal_bounds(lo, hi),
            "critical_b": decimal_bounds(b_lo, b_hi)}


if __name__ == "__main__":
    sample = [transition(e) for e in (F(1,8), F(1,2), F(7,8), F(31,32))]
    print(json.dumps({"symbolic":sign_identities(), "enclosed_thresholds":sample}, indent=2))
