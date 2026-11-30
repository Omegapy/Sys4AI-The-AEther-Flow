"""Independent exact checks for the affine rank-crossing candidate.

Run python3 -I -B review_checks.py. No data files or nonstandard modules are needed.
Matrices use real rational components in a non-orthogonal basis. Mode series
are ordinary Taylor coefficients in cosmic time at the prescribed event.
"""
from fractions import Fraction as F
from itertools import combinations_with_replacement, permutations
import json

N = 4


def transpose(m):
    return list(map(list, zip(*m)))


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def matmul(x, y):
    return [[dot(r, c) for c in transpose(y)] for r in x]


def mul(s, m):
    return [[s * e for e in row] for row in m]


def plus(m, n):
    return [[x + y for x, y in zip(r, s)] for r, s in zip(m, n)]


def outer(v):
    return [[x * y for y in v] for x in v]


def trace(m):
    return sum(m[i][i] for i in range(N))


def pair(m, n):
    return sum(dot(r, s) for r, s in zip(m, n))


def determinant(m):
    out = F(0)
    for p in permutations(range(len(m))):
        parity = sum(p[j] < p[i] for i in range(len(p)) for j in range(i + 1, len(p)))
        product = F((-1)**parity)
        for i, j in enumerate(p):
            product *= m[i][j]
        out += product
    return out


def adjugate(m):
    def minor(remove_row, remove_col):
        return [[e for j, e in enumerate(row) if j != remove_col]
                for i, row in enumerate(m) if i != remove_row]
    return [[(-1)**(i+j) * determinant(minor(j, i)) for j in range(N)] for i in range(N)]


def quadratic(m, v):
    return dot(v, [dot(row, v) for row in m])


def matrix_test():
    # det(M) = -2. This change of basis mixes time and all spatial components.
    M = [[2, 1, -1, 1], [0, 1, 1, 0], [0, 0, 1, 1], [0, 0, 0, -1]]
    eta = [[(-1 if i == 0 else 1) * int(i == j) for j in range(N)] for i in range(N)]
    K = matmul(matmul(transpose(M), eta), M)
    D = determinant(K)
    assert D == -4
    L = abs(determinant(M))
    A = mul(1 / D, adjugate(K))
    P = mul(L, A)
    cases = list(combinations_with_replacement(range(N), 2))
    for i, j in cases:
        X = [[F((s == i and t == j) or (s == j and t == i)) for t in range(N)] for s in range(N)]
        AX = matmul(A, X)
        B = mul(L, plus(mul(trace(AX)/2, A), mul(-1, matmul(AX, A))))
        KB = matmul(K, B)
        reconstructed = mul(1/L, plus(mul(trace(KB)/2, K), mul(-1, matmul(KB, K))))
        assert reconstructed == X

    rows = []
    probes = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1], [3, -1, 2, 4]]
    for volume in (F(3, 4), F(1), F(4, 3)):
        f = 1 / volume
        u = [f * m for m in M[0]]
        S = plus(K, outer(u))
        ds = determinant(S)
        assert ds / D == 1 - f*f
        adj = adjugate(S)
        for w in probes:
            # For a rank-one update, det(S-uu^T)=det S-u^T adj(S) u,
            # including at det S=0. Differentiate sqrt(-det K) exactly.
            b = dot(w, [dot(row, u) for row in adj])
            c = quadratic(adj, w)
            direct = c/L - b*b/L**3
            assert direct == -(ds / D) * quadratic(P, w)
            # Finite differences of the partial Legendre transform at constant P.
            def density(t):
                shifted = [a + t*b for a, b in zip(u, w)]
                curve_S = plus(K, outer(shifted))
                return L - pair(P, curve_S)/2
            assert density(1) - 2*density(0) + density(-1) == -quadratic(P, w)
        rows.append(dict(volume=str(volume), det_S=str(ds), det_K=str(D)))
    return dict(cases=rows, symmetric_basis_directions=len(cases), gradient_probes_per_case=len(probes))


def series_sub(x, y):
    return [a-b for a, b in zip(x, y)]


def series_add(x, y):
    return [a+b for a, b in zip(x, y)]


def series_scale(s, x):
    return [s*a for a in x]


def series_mul(x, y):
    return [sum(x[j]*y[i-j] for j in range(i+1)) for i in range(min(len(x), len(y)))]


def reciprocal(x):
    result = [F(1) / x[0]]
    for i in range(1, len(x)):
        result.append(-sum(x[j]*result[i-j] for j in range(1, i+1))/x[0])
    return result


def conformal_derivative(x, a):
    return series_mul(a, [i*x[i] for i in range(1, len(x))])


def longitudinal_mode(q, v0, vp0, order):
    # Newtonian-gauge potential Phi and its cosmic derivative Pi; q=k^2.
    # Einstein 00 and spatial trace equations give ddot Phi + 7H dot Phi
    # + (q/a^2 + 4)Phi = 0 for this constant-potential background.
    phi0 = F(v0+vp0)/q
    phi, pi = [phi0], [F(-v0)-2*phi0]
    a, H, f = [F(1)], [F(1)], [F(1)]
    for n in range(order):
        aH = series_mul(a, H)
        fH = series_mul(f, H)
        f2 = series_mul(f, f)
        inverse_a = reciprocal(a)
        freq = series_scale(q, series_mul(inverse_a, inverse_a))
        freq[0] += 4
        acceleration = series_sub(series_scale(-7, series_mul(H, pi)), series_mul(freq, phi))
        rates = [aH[n], -f2[n], -3*fH[n], pi[n], acceleration[n]]
        for series, rate in zip((a, H, f, phi, pi), rates):
            series.append(rate / (n+1))
    # The momentum constraint in Newtonian gauge fixes delta-phi; the field
    # transformation to uniform phi fixes the curvature. No v equation is an input.
    R = series_scale(-1, series_add(phi, series_mul(series_mul(H, reciprocal(series_mul(f, f))),
                                                     series_add(pi, series_mul(H, phi)))))
    z = series_mul(a, series_mul(f, reciprocal(H)))
    v = series_mul(z, R)
    vp = conformal_derivative(v, a)
    assert (v[0], vp[0]) == (v0, vp0)
    return a, v, vp, phi0, -v0-2*phi0


def mode_test(q):
    order = 7
    a, v1, p1, phi1, pi1 = longitudinal_mode(q, 1, 0, order)
    _, v2, p2, phi2, pi2 = longitudinal_mode(q, 0, 1, order)
    W = series_sub(series_mul(v1, p2), series_mul(v2, p1))
    assert W == [F(1)] + [F(0)]*(order-1)
    accelerations = [conformal_derivative(p, a)[0] for p in (p1, p2)]
    assert accelerations == [-q-3, 0]
    return dict(k_squared=str(q), potential_data=[[str(phi1),str(pi1)],[str(phi2),str(pi2)]],
                canonical_accelerations=[str(n) for n in accelerations],
                wronskian_taylor=[str(c) for c in W])


if __name__ == "__main__":
    print(json.dumps(dict(matrix=matrix_test(), longitudinal=[mode_test(q) for q in (F(1,16), F(4), F(9))]),
                     sort_keys=True, indent=2))
