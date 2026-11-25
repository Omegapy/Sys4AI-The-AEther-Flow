"""Exact arithmetic spot checks for the review. Run with Python 3 from any directory."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import permutations, product
import json


axes = range(4)
c = F(7, 3)  # non-unit test value exposes missing powers of c


def curvature(metric, first, second):
    """Evaluate the connection and curvature from a diagonal metric at one point.

    first[d,i,j] and second[e,d,i,j] are derivatives of covariant components.
    The metric need only be diagonal at the evaluation point.
    """
    inverse = [1 / F(value) for value in metric]
    connection = {}
    derivative = {}
    for a, b, d in product(axes, repeat=3):
        numerator = first[b, a, d] + first[d, a, b] - first[a, b, d]
        connection[a, b, d] = inverse[a] * numerator / 2
        for e in axes:
            inverse_term = sum(
                -inverse[a] * inverse[l] * first[e, a, l]
                * (first[b, l, d] + first[d, l, b] - first[l, b, d]) for l in axes)
            direct_term = inverse[a] * (second[e, b, a, d] + second[e, d, a, b] - second[e, a, b, d])
            derivative[e, a, b, d] = (inverse_term + direct_term) / 2
    riemann = {}
    for a, b, i, j in product(axes, repeat=4):
        riemann[a, b, i, j] = derivative[i, a, j, b] - derivative[j, a, i, b] + sum(
            connection[a, i, e] * connection[e, j, b] - connection[a, j, e] * connection[e, i, b]
            for e in axes)
    ricci = {(i, j): sum(riemann[a, i, a, j] for a in axes) for i, j in product(axes, repeat=2)}
    scalar = sum(inverse[i] * ricci[i, i] for i in axes)
    einstein = {(i, j): ricci[i, j] - (metric[i] * scalar / 2 if i == j else 0)
                for i, j in product(axes, repeat=2)}
    return connection, riemann, ricci, einstein


def action():
    from math import prod
    inv = [[F() for j in axes] for i in axes]
    cov = [-4, 9, 1, 16]
    for i in axes:
        inv[i][i] = F(1, cov[i])
    delta = [[F(1 + i + j, 7) for j in axes] for i in axes]
    derivative = F()
    for perm in permutations(axes):
        sign = (-1) ** sum(perm[i] > perm[j] for i in axes for j in axes if i < j)
        derivative += sign * sum(delta[q][perm[q]] * prod(inv[i][perm[i]] for i in axes if i != q) for q in axes)
    determinant = prod(inv[i][i] for i in axes)
    density = F(24)  # sqrt(-det cov)
    density_prime = -density * derivative / (2 * determinant)
    assert density_prime == -density * sum(cov[i] * delta[i][i] for i in axes) / 2
    pi_arg, grav = F(22, 7), F(5, 9)  # the coefficient identity is algebraic for any nonzero inputs
    factor = c**3 / (16 * pi_arg * grav)
    assert 1 / (2*c*factor) == 8*pi_arg*grav/c**4
    return dict(volume_density_derivative=str(density_prime), coefficient_ratio=str(1 / (2*c*factor)))


def flrw():
    a, velocity, acceleration = F(3), F(-1, 2), F(2, 5)
    report = {}
    for k in (-1, 0, 1):
        g = [-c*c, a*a, a*a, a*a]
        d, dd = defaultdict(F), defaultdict(F)
        # gamma_ij = delta_ij/(1+k |x|^2/4)^2, at the origin of a stereographic chart.
        for i in (1, 2, 3):
            d[0, i, i] = 2*a*velocity
            dd[0, 0, i, i] = 2*(velocity**2 + a*acceleration)
            for j in (1, 2, 3):
                dd[j, j, i, i] = -k*a*a
        _, _, ricci, einstein = curvature(g, d, dd)
        q = (velocity/a)**2 + k*c*c/(a*a)
        assert ricci[0, 0] == -3*acceleration/a
        assert einstein[0, 0] == 3*q
        for i, j in product(axes, repeat=2):
            if i != j:
                assert einstein[i, j] == 0
            elif i:
                assert einstein[i, i] == -(2*acceleration/a + q)*g[i]/(c*c)
        report[str(k)] = dict(G_tt=str(einstein[0, 0]), G_xx=str(einstein[1, 1]))
    return report


def lapse():
    n, slope = F(5, 4), F(2, 3)
    report = {}
    for bend in (F(), F(3, 7)):
        d, dd = defaultdict(F), defaultdict(F)
        g = [-c*c*n*n, F(1), F(1), F(1)]
        d[1, 0, 0] = -2*c*c*n*slope
        dd[1, 1, 0, 0] = -2*c*c*(slope*slope+n*bend)
        conn, riem, ricci, _ = curvature(g, d, dd)
        support = conn[1, 0, 0] / n**2
        focusing = ricci[0, 0] / n**2
        assert support == c*c*slope/n and focusing == c*c*bend/n
        assert all(v == 0 for v in riem.values()) == (bend == 0)
        report[str(bend)] = dict(support=str(support), Ric_uu=str(focusing), flat_at_point=not any(riem.values()))
    return report


def wave():
    rate, second_rate = F(2, 5), F(7, 11)
    pairs = {}
    for sign in (-1, 1):
        amplitude = F(sign, 17)
        d, dd = defaultdict(F), defaultdict(F)
        # At the point f=0 for h_+ = amplitude*f(t-z/c); the value of the metric is Minkowskian.
        for axis, polarization in [(1, 1), (2, -1)]:
            for i, derivative_i in [(0, 1), (3, -1/c)]:
                d[i, axis, axis] = polarization*amplitude*rate*derivative_i
                for j, derivative_j in [(0, 1), (3, -1/c)]:
                    dd[j, i, axis, axis] = polarization*amplitude*second_rate*derivative_i*derivative_j
        conn, riem, ricci, _ = curvature([-c*c, 1, 1, 1], d, dd)
        pairs[sign] = (c*c*conn[0, 1, 1], riem[1, 0, 1, 0], riem[2, 0, 2, 0], ricci)
    # The sampled curvature here is at most quadratic in amplitude. The odd part isolates order one exactly.
    def linear(positive, negative): return (positive-negative)*F(17, 2)
    shear, rxx, ryy = [linear(pairs[1][i], pairs[-1][i]) for i in range(3)]
    assert shear == rate/2 and rxx == -second_rate/2 and ryy == second_rate/2
    assert all(linear(pairs[1][3][i, j],pairs[-1][3][i, j]) == 0 for i, j in product(axes, repeat=2))
    return dict(shear_per_amplitude=str(shear),tide_x_per_separation_per_amplitude=str(-rxx),
                tide_y_per_separation_per_amplitude=str(-ryy), linear_ricci_zero=True)


if __name__ == '__main__':
    print(json.dumps(dict(action=action(), flrw=flrw(), static_lapse=lapse(), wave=wave()), indent=2))
