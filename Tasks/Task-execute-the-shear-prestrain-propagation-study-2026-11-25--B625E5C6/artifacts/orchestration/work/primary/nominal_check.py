"""Exact finite checks of nominal-stress differentiation and spectral identities."""

from fractions import Fraction as F
from itertools import product


def diagonal(values):
    return [[v if i == j else F(0) for j in range(3)] for i, v in enumerate(values)]


def transpose(a):
    return list(map(list, zip(*a)))


def dot(u, v):
    return sum(x * y for x, y in zip(u, v))


def multiply(a, b):
    return [[dot(row, col) for col in transpose(b)] for row in a]


def matvec(a, v):
    return [dot(row, v) for row in a]


def add(a, b, weight=F(1)):
    return [[x + weight * y for x, y in zip(row, other)] for row, other in zip(a, b)]


def outer(u, v):
    return [[x * y for y in v] for x in u]


def det(a):
    (x, y, z), (p, q, r), (s, t, u) = a
    return x * (q * u - r * t) - y * (p * u - r * s) + z * (p * t - q * s)


def stress(f, bulk, shear):
    # P = F[(K-2mu/3) tr(E) I + 2mu E].
    gram = multiply(transpose(f), f)
    twice_e = add(gram, diagonal([F(1)] * 3), -1)
    trace_e = sum(twice_e[i][i] for i in range(3)) / 2
    second = add(diagonal([(bulk - 2 * shear / 3) * trace_e] * 3), twice_e, shear)
    return multiply(f, second)


def nominal_acoustic(stretch, n, bulk, shear):
    f0 = diagonal([stretch, F(1), F(1)])
    step = F(1, 16)
    columns = []
    for basis in diagonal([F(1)] * 3):
        h = outer(basis, n)
        values = {}
        for j in (-2, -1, 1, 2):
            f = add(f0, h, j * step)
            assert det(f) > 0
            values[j] = matvec(stress(f, bulk, shear), n)
        # Centered four-node expression differentiates each cubic in s exactly.
        columns.append([
            (8 * (values[1][i] - values[-1][i]) - values[2][i] + values[-2][i])
            / (12 * step)
            for i in range(3)
        ])
    return transpose(columns)


def test_case(stretch, n, bulk, shear):
    lam = bulk - 2 * shear / 3
    a = lam + shear
    longitudinal = a + shear
    d = stretch * stretch - 1
    b = shear * d
    bound = longitudinal / 2 + 3 * max(3 * bulk, 2 * shear)
    assert abs(d) < min(F(1, 2), min(shear, a) / (4 * bound))
    x = n[0] ** 2
    y = dot(n[1:], n[1:])
    h = x + y
    q = shear * h + d * (lam * h + 2 * shear * x) / 2
    w = [stretch * n[0], n[1], n[2]]
    predicted = add(diagonal([q + b * h, q, q]), outer(w, w), a)
    observed = nominal_acoustic(stretch, n, bulk, shear)
    assert observed == predicted

    trace = b * h + a * dot(w, w)
    product_roots = a * b * h * y
    discriminant = trace**2 - 4 * product_roots
    ax = a + longitudinal * d
    eq = a - b
    assert discriminant == (ax * x + eq * y) ** 2 + 4 * shear * longitudinal * d**2 * x * y
    assert ax > 0 and eq > 0 and q > 0
    # Exact characteristic cubic (four distinct points suffice for degree at most three).
    for z in (F(-2), F(0), F(1, 3), F(3)):
        t = z - q
        assert det(add(diagonal([z] * 3), observed, -1)) == t * (t**2 - trace * t + product_roots)

    if not d:
        assert trace == a * h and product_roots == 0
    if not y:
        assert product_roots == 0 and observed == diagonal([q + ax * h, q, q])
    elif not x:
        assert matvec(observed, [F(1), F(0), F(0)]) == [q + b * h, 0, 0]
        assert matvec(observed, n) == [(q + a * h) * v for v in n]
        assert (b > 0) == (d > 0)
    if y:
        azimuth = [F(0), -n[2], n[1]]
        assert matvec(observed, azimuth) == [q * t for t in azimuth]
        current_k = [n[0] / stretch, n[1], n[2]]
        assert dot(azimuth, current_k) == 0
        assert [stretch * current_k[0], *current_k[1:]] == n
        assert dot(w, current_k) == h
        if x and d:
            assert product_roots * d > 0 and discriminant > (ax * x + eq * y) ** 2
    if x and y and not n[2]:
        # For eigenvalue q+t, the vector (H12,t-H11) kills the first row.
        # The second residual is -(t^2-trace*t+product_roots), checked coefficient-wise.
        a11 = observed[0][0] - q
        a22 = observed[1][1] - q
        a12 = observed[0][1]
        assert a12 and a11 + a22 == trace and a11 * a22 - a12**2 == product_roots
        current_k = [n[0] / stretch, n[1], F(0)]
        zero_volume = [-n[1], n[0] / stretch, F(0)]
        assert dot(zero_volume, matvec(observed, current_k)) == -longitudinal * d * h * n[0] * n[1] / stretch


if __name__ == "__main__":
    normals = [
        [F(1), F(0), F(0)], [F(-1), F(0), F(0)], [F(0), F(1), F(0)],
        [F(3, 5), F(4, 5), F(0)], [F(-3, 5), F(4, 5), F(0)],
        [F(3, 5), F(12, 25), F(16, 25)], [F(0), F(3, 5), F(4, 5)],
    ]
    laws = [(F(2, 3), F(1)), (F(1, 6), F(1)), (F(7, 3), F(1))]
    stretches = [F(1), F(401, 400), F(400, 401)]
    total = 0
    for (bulk, shear), stretch, normal in product(laws, stretches, normals):
        test_case(stretch, normal, bulk, shear)
        total += 1
    print(f"PASS: {total} exact nominal-stress, determinant, polarization, and coordinate cases.")
