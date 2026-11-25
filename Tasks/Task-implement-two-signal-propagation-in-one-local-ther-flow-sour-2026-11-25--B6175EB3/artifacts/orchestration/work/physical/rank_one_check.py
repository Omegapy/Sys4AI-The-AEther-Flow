"""Rest acoustic response from stored-energy evaluations along rank-one paths."""
from fractions import Fraction as F
from itertools import product


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def energy(s, p, n, K, mu):
    # Column j of the placement gradient I + s p ⊗ n.
    cols = [[int(i == j) + s * p[i] * n[j] for i in range(3)] for j in range(3)]
    E = [[(dot(cols[i], cols[j]) - int(i == j)) / 2 for j in range(3)] for i in range(3)]
    tr = sum(E[i][i] for i in range(3))
    devnorm = sum((E[i][j] - int(i == j) * tr / 3) ** 2 for i, j in product(range(3), repeat=2))
    return K * tr**2 / 2 + mu * devnorm


def curvature(p, n, K, mu):
    def even(s):
        return (energy(s, p, n, K, mu) + energy(-s, p, n, K, mu) - 2 * energy(F(0), p, n, K, mu)) / s**2
    # W along this line is quartic, so cancel the fourth-degree coefficient.
    return (4 * even(F(1, 64)) - even(F(1, 32))) / 3


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    rho, mu, K0 = F(2), F(18), F(15)
    base = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    directions = base + [(1, 2, 2), (2, -3, 1), (2, 1, -2), (1, 1, 1)]
    amplitudes = [(i, j, k) for i, j, k in product((-1, 0, 1), repeat=3) if (i, j, k) != (0, 0, 0)]
    rows, checked = [], 0
    for b in (F(1, 2), F(1), F(2)):
        K = b * K0
        for n in directions:
            for p in amplitudes:
                value = mu * dot(n, n) * dot(p, p) + (K + mu / 3) * dot(p, n)**2
                assert curvature(p, n, K, mu) == value > 0
                checked += 1
        n, p1, p2 = (1, 2, 2), (2, -1, 0), (2, 4, -5)
        assert dot(p1, p2) == dot(n, p1) == dot(n, p2) == 0
        assert all(curvature(p, n, K, mu) / (rho * dot(p, p)) == 81 for p in (p1, p2))
        gap = curvature(n, n, K, mu) / (rho * dot(n, n)) - 81
        assert gap == (K + mu / 3) * 9 / rho and gap > 0
        rows.append((str(b), str(gap)))
    print("Rank-one energy curvatures checked:", checked)
    print("Oblique covector (-9, 1, 2, 2); q_T=0 for both transverse slots; (b, q_L) =", rows)
    nx = (F(1, 2), F(4), F(2))
    assert sum(x*x*h for x, h in zip(nx, [F(4), F(1, 4), F(1)], strict=True)) == 9
    print("Common volume-preserving spatial chart stretch retains |xi|^2 = 9.")
    for a in (F(1, 2), F(1), F(2)):
        # For a Pauli pencil, the traceless part squares to
        # (a² xi1² + xi2² + xi3²) I. Here -det at (1,1,0,0).
        matrix = ((F(1), a), (a, F(1)))
        negdet = matrix[0][1]*matrix[1][0] - matrix[0][0]*matrix[1][1]
        assert negdet == a*a - 1
    print("Pauli trial: a=1 gives 0; a=1/2 gives -3/4; a=2 gives 3.")
