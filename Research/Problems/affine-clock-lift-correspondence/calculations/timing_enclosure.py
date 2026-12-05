"""Enclose derivatives of the signed material covector by rational Taylor arithmetic."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import factorial, isqrt, prod
import json

DEGREE = 4
ZERO = (0, 0, 0)
INDICES = sorted([idx for idx in product(range(DEGREE + 1), repeat=3)
                  if sum(idx) <= DEGREE], key=sum)


def box(a, b=None):
    return Q(a), Q(a if b is None else b)


def plus(x, y):
    return x[0] + y[0], x[1] + y[1]


def negative(x):
    return -x[1], -x[0]


def times(x, y):
    corners = [a * b for a in x for b in y]
    return min(corners), max(corners)


def magnitude(x):
    return max(-x[0], x[1])


def upper_root(x):
    n = 10**10
    lower = Q(isqrt(x.numerator * n * n // x.denominator), n)
    return lower if lower * lower == x else lower + Q(1, n)


def lower_root(x):
    n = 10**10
    return Q(isqrt(x.numerator * n * n // x.denominator), n)


def advance(idx, dimension):
    out = list(idx)
    out[dimension] += 1
    return tuple(out)


@lru_cache(maxsize=None)
def splits(idx):
    return [(j, tuple(v - u for u, v in zip(j, idx)))
            for j in INDICES if all(u <= v for u, v in zip(j, idx))]


def constant(value):
    return {ZERO: box(value)}


def sum_jet(a, b):
    return {idx: plus(a.get(idx, box(0)), b.get(idx, box(0))) for idx in a.keys() | b.keys()}


def difference(a, b):
    return sum_jet(a, {idx: negative(z) for idx, z in b.items()})


def product_jet(a, b):
    out = {}
    for idx in INDICES:
        terms = [times(a[j], b[k]) for j, k in splits(idx) if j in a and k in b]
        if terms:
            out[idx] = (sum(v[0] for v in terms), sum(v[1] for v in terms))
    return out


def trig_jets(axis, radius):
    sin_bound = box(-radius, radius)
    cos_bound = box(1 - radius**2 / 2, 1)
    s, c = {}, {}
    for order in range(DEGREE + 1):
        idx = tuple(order if i == axis else 0 for i in range(3))
        for jet, seq in [(s, [sin_bound, cos_bound, negative(sin_bound), negative(cos_bound)]),
                         (c, [cos_bound, negative(sin_bound), negative(cos_bound), sin_bound])]:
            jet[idx] = times(seq[order % 4], box(Q(1, factorial(order))))
    return s, c


def reciprocal_sqrt(q):
    """For q(x)>0, expand q(p+h)^(-1/2) about each possible p in the cube."""
    q0 = q[ZERO]
    assert q0[0] > 0
    invq0 = box(1 / q0[1], 1 / q0[0])
    leading = box(1 / upper_root(q0[1]), 1 / lower_root(q0[0]))
    tail = {idx: times(c, invq0) for idx, c in q.items() if idx != ZERO}
    power, total, choose = constant(1), constant(1), Q(1)
    for order in range(1, DEGREE + 1):
        power = product_jet(power, tail)
        choose *= (Q(-1, 2) - order + 1) / order
        total = sum_jet(total, product_jet(constant(choose), power))
    return {idx: times(v, leading) for idx, v in total.items()}


def spatial_covector(eta, radius):
    (sx, _), (sy, _), (sz, cz) = [trig_jets(i, radius) for i in range(3)]
    eta = constant(eta)
    a = product_jet(eta, sy)
    b = product_jet(difference({}, eta), sx)
    one_minus_c = difference(constant(1), cz)
    kxz, kyz = [product_jet(j, one_minus_c) for j in (a, b)]
    e = difference(difference(constant(3), product_jet(kxz, kxz)), product_jet(kyz, kyz))
    px, py = [product_jet(j, sz) for j in (a, b)]
    q = difference(difference(product_jet(e, e), product_jet(px, px)), product_jet(py, py))
    g = reciprocal_sqrt(q)
    return [product_jet(px, g), product_jet(py, g), {}]


def derivative(jet, index):
    return times(jet.get(index, box(0)), box(prod(factorial(j) for j in index)))


def vorticity_derivatives(eta, radius):
    B = spatial_covector(eta, radius)
    X = {}
    for i in range(3):
        a, b = (i + 1) % 3, (i + 2) % 3
        for idx in INDICES:
            if sum(idx) > 3:
                continue
            X[i, idx] = plus(derivative(B[b], advance(idx, a)),
                             negative(derivative(B[a], advance(idx, b))))
    return X


def rational_outward_upper(x):
    denominator = 10**10
    return Q(-(-x.numerator * denominator // x.denominator), denominator)


def magnitude_at_order(X, order):
    return rational_outward_upper(max(magnitude(v) for (i, idx), v in X.items() if sum(idx) == order))


def run(eta, r, R, delta):
    sampled = vorticity_derivatives(eta, 2 * r)
    neighborhood = vorticity_derivatives(eta, R)
    exact = vorticity_derivatives(eta, Q(0))
    K2, K3 = magnitude_at_order(sampled, 2), magnitude_at_order(sampled, 3)
    Jrows = [[eta / 3 if i == j < 2 else -2 * eta / 3 if i == j == 2 else Q(0)
              for j in range(3)] for i in range(3)]
    for i, row in enumerate(Jrows):
        assert exact[i, ZERO] == box(0)
        for j, entry in enumerate(row):
            assert exact[i, advance(ZERO, j)] == box(entry)
    variation = 3 * max(magnitude(plus(neighborhood[i, advance(ZERO, j)], box(-Jrows[i][j])))
                        for i in range(3) for j in range(3))
    derivative_error = Q(3, 2) * K3 * r**2 + 3 * delta / (4 * r**3)
    # Three component errors enter the Euclidean norm; 7/4 is a rational upper bound on sqrt(3).
    center_error = Q(7, 4) * (K2 * r**2 / 3 + delta / (4 * r**2))
    s = abs(eta) / 3
    # Synthetic reference readings may have any per-loop error inside the allowance.
    # A singular value also always has the independent lower bound zero.
    measured_s_lower = max(Q(0), s - derivative_error)
    uniform_error = derivative_error + rational_outward_upper(variation)
    denominator = measured_s_lower - uniform_error
    displacement = (2 * center_error / denominator) if denominator > 0 else None
    return {"eta": str(eta), "loop_half_side": str(r), "zero_search_radius": str(R),
            "per_loop_clock_error": str(delta), "K2": str(K2), "K3": str(K3),
            "center_vorticity_error": str(rational_outward_upper(center_error)),
            "central_jacobian_error": str(rational_outward_upper(derivative_error)),
            "true_jacobian_variation": str(rational_outward_upper(variation)),
            "measured_minimum_singular_lower": str(measured_s_lower),
            "zero_displacement_upper": None if displacement is None else str(rational_outward_upper(displacement)),
            "passes_contraction": bool(displacement is not None and displacement < R)}


if __name__ == "__main__":
    print(json.dumps([run(eta, Q(1, 16), Q(1, 32), Q(1, 10**8))
                      for eta in (Q(-1, 8), Q(0), Q(1, 8))], indent=2))
