"""Recover a nonaxial acoustic matrix by differentiating the specified energy."""
from fractions import Fraction as Q

I = [[int(i == j) for j in range(3)] for i in range(3)]
xi = (2, 3, 6)
rho, mu, k_ref = 2, 8, 6
tau = 14
h = Q(1, 997)


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def energy(s, a, bulk):
    # det(I+s*a*xi^T) = 1+s*(a.xi), so these samples lie in GL+(3).
    assert 1 + s * dot(a, xi) > 0
    F = [[I[i][j] + s * a[i] * xi[j] for j in range(3)] for i in range(3)]
    columns = list(zip(*F))
    E = [[(dot(x, y) - I[i][j]) / 2
          for j, y in enumerate(columns)] for i, x in enumerate(columns)]
    tr = sum(E[i][i] for i in range(3))
    dev_sq = sum((E[i][j] - tr * I[i][j] / 3) ** 2
                 for i in range(3) for j in range(3))
    return bulk * tr ** 2 / 2 + mu * dev_sq


def curvature(a, bulk):
    # Five-point second derivative is exact for the quartic energy polynomial.
    weights = (-1, 16, -30, 16, -1)
    return sum(w * energy(j * h, a, bulk)
               for w, j in zip(weights, range(-2, 3), strict=True)) / (12 * h ** 2)


def acoustic(bulk):
    return [[(curvature([x + y for x, y in zip(a, b)], bulk)
              - curvature(a, bulk) - curvature(b, bulk)) / 2
             for b in I] for a in I]


if __name__ == '__main__':
    for b in (Q(1, 2), Q(1), Q(2)):
        K = b * k_ref
        A = acoustic(K)
        M = [[A[i][j] - rho * tau**2 * I[i][j] for j in range(3)] for i in range(3)]
        for shear in ((3, -2, 0), (12, 18, -13)):
            assert dot(shear, xi) == 0
            assert all(dot(row, shear) == 0 for row in M)
        gap = (K + Q(mu, 3)) * dot(xi, xi)
        assert [dot(row, xi) for row in M] == [gap * x for x in xi]
        assert gap > 0
        print(f"b={b}  q_T=0  q_L={gap/rho}  transverse kernel dimension=2")
