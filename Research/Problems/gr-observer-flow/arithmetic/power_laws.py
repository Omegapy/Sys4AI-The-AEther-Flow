"""Reproduce the Project Director's predeclared observer checks with rational arithmetic."""
from fractions import Fraction as Q
from itertools import combinations, product
import json
from math import isqrt

AXES = range(4)
SIGN = (-1, 1, 1, 1)


def matrix(entry):
    return [[entry(i, j) for j in AXES] for i in AXES]


IDENTITY = matrix(lambda i, j: int(i == j))


def times(A, B):
    return matrix(lambda i, j: sum(A[i][m] * B[m][j] for m in AXES))


def transpose(A):
    return matrix(lambda i, j: A[j][i])


def apply(A, v):
    return [sum(A[i][j] * v[j] for j in AXES) for i in AXES]


def trace(A):
    return sum(A[i][i] for i in AXES)


def inner(g, v, w):
    return sum(x * y for x, y in zip(v, apply(g, w)))


def exact_sqrt(x):
    assert x > 0
    root = Q(isqrt(x.numerator), isqrt(x.denominator))
    assert root**2 == x
    return root


def metric_curvature(n, eta):
    """Evaluate g, its first two derivatives, Ricci and the Einstein endomorphism."""
    k = int(2*n)
    assert k == 2*n and eta > 0
    f, df, ddf = eta**k, k * eta**(k-1), k * (k-1) * eta**(k-2)
    g = matrix(lambda i, j: SIGN[i] * f if i == j else 0)
    inv = matrix(lambda i, j: Q(SIGN[i], 1) / f if i == j else 0)

    def d(t, i, j):
        return SIGN[i] * df if t == 0 and i == j else 0

    def dd(t, v, i, j):
        return SIGN[i] * ddf if t == v == 0 and i == j else 0

    def d_inv(t, i, j):
        return -SIGN[i] * df / f**2 if t == 0 and i == j else 0

    def lower(m, i, j):
        return d(i, m, j) + d(j, m, i) - d(m, i, j)

    def gamma(a, i, j):
        return sum(inv[a][m] * lower(m, i, j) for m in AXES) * Q(1, 2)

    def d_gamma(t, a, i, j):
        return Q(1, 2) * sum(
            d_inv(t, a, m) * lower(m, i, j)
            + inv[a][m] * (dd(t, i, m, j) + dd(t, j, m, i) - dd(t, m, i, j))
            for m in AXES)

    def ricci(i, j):
        derivative = sum(d_gamma(a, a, i, j) - d_gamma(j, a, a, i) for a in AXES)
        quadratic = sum(gamma(a, a, b) * gamma(b, i, j) - gamma(a, j, b) * gamma(b, a, i)
                        for a, b in product(AXES, repeat=2))
        return derivative + quadratic

    mixed_ricci = times(inv, matrix(ricci))
    scalar = trace(mixed_ricci)
    einstein = matrix(lambda i, j: mixed_ricci[i][j] - Q(1, 2) * scalar * IDENTITY[i][j])
    return g, einstein, scalar


def projector(A):
    """On a perfect-fluid input, recover its signed eigenvalue gap and timelike projector."""
    S = matrix(lambda i, j: A[i][j] - trace(A) * Q(1, 4) * IDENTITY[i][j])
    S2 = times(S, S)
    if trace(S2) == 0:
        # All declared degenerate controls are scalar endomorphisms.
        assert all(value == 0 for row in S for value in row)
        return None, Q(0)
    gap = -2 * trace(times(S2, S)) / trace(S2)
    P = matrix(lambda i, j: Q(1, 4) * IDENTITY[i][j] - S[i][j] / gap)
    assert times(P, P) == P and trace(P) == 1
    for (i, j), (k, l) in product(combinations(AXES, 2), repeat=2):
        assert P[i][k] * P[j][l] == P[i][l] * P[j][k]
    return P, gap


def boost(off_diagonal):
    M = matrix(lambda i, j: Q(IDENTITY[i][j]))
    M[0][0] = M[1][1] = Q(5, 3)
    M[0][1] = M[1][0] = off_diagonal
    return M


def test_case(n, eta, coupling, counts):
    g, G, scalar = metric_curvature(n, eta)
    h = eta**(int(2*n) + 2)
    rho, pressure = 3*n*n/(coupling*h), n*(2-n)/(coupling*h)
    predicted = (-rho, pressure, pressure, pressure)
    T = matrix(lambda i, j: G[i][j] / coupling)
    assert T == matrix(lambda i, j: predicted[i] * IDENTITY[i][j])
    assert scalar == coupling * (rho - 3*pressure)
    a = exact_sqrt(g[1][1])
    rest_velocity = [1/a, 0, 0, 0]
    frames = [(IDENTITY, IDENTITY), (boost(Q(4, 3)), boost(Q(-4, 3)))]
    for M, inverse in frames:
        assert times(M, inverse) == IDENTITY
        frame_metric = times(transpose(inverse), times(g, inverse))
        expected = apply(M, rest_velocity)
        projectors = []
        for A, factor in ((T, 1), (G, coupling)):
            P, gap = projector(times(M, times(A, inverse)))
            projectors.append(P)
            assert gap == factor * (rho + pressure)
            if gap == 0:
                assert P is None
                counts['scalar_stress_controls'] += 1
                continue
            for witness in ([1/a, 0, 0, 0], [Q(13, 5)/a, 0, Q(12, 5)/a, 0]):
                assert inner(frame_metric, witness, witness) == -1
                projected = apply(P, witness)
                unit = exact_sqrt(-inner(frame_metric, projected, projected))
                selected = [x/unit for x in projected]
                assert selected == expected and inner(frame_metric, selected, witness) < 0
                counts['future_unit_vector_checks'] += 1
        assert projectors[0] == projectors[1]
    return {'scalar_curvature': str(scalar), 'density': str(rho), 'pressure': str(pressure),
            'density_plus_pressure': str(rho + pressure)}


def main():
    counts = {'future_unit_vector_checks': 0, 'scalar_stress_controls': 0}
    cases = {}
    for n in (Q(1), Q(-1, 2), Q(-1), Q(0)):
        cases[str(n)] = {str(eta): test_case(n, Q(eta), Q(5), counts) for eta in (1, 4, 9)}
    assert counts == {'future_unit_vector_checks': 48, 'scalar_stress_controls': 24}
    assert all(x['scalar_curvature'] == '0' for x in cases['1'].values())
    assert all(Q(x['density_plus_pressure']) < 0 for x in cases['-1/2'].values())
    print(json.dumps({'counts': counts, 'cases': cases}, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
