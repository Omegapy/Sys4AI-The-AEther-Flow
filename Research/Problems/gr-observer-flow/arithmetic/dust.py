"""Independent exact checks. Run with any Python 3 containing fractions."""

from fractions import Fraction as F
import json


DIM = range(4)
SIGNS = (-1, 1, 1, 1)


def diagonal(entries):
    return [[F(entries[i]) if i == j else F(0) for j in DIM] for i in DIM]


def product(left, right):
    return [[sum(left[i][k] * right[k][j] for k in DIM) for j in DIM] for i in DIM]


def transpose(matrix):
    return [list(column) for column in zip(*matrix)]


def rational_boost():
    metric = diagonal(SIGNS)
    boost = diagonal([1] * 4)
    cosh, sinh = F(17, 8), F(15, 8)
    boost[0][:2] = [cosh, sinh]
    boost[1][:2] = [sinh, cosh]
    assert product(transpose(boost), product(metric, boost)) == metric
    assert cosh > 0 and cosh * cosh - sinh * sinh == 1
    # The only fixed components in the t,x plane solve (B-I)(t,x) = 0.
    fixed_block_determinant = (cosh - 1) ** 2 - sinh**2
    assert fixed_block_determinant == F(-9, 4)
    return {"boost_time_component": str(cosh), "boost_space_component": str(sinh),
            "fixed_block_determinant": str(fixed_block_determinant)}


def conformal_dust():
    # g_ab = eta^4 M_ab on eta>0. Each entry below is a coefficient;
    # the powers of eta follow exactly from the displayed metric.
    metric_coefficient = diagonal(SIGNS)

    def metric_derivative(k, i, j):
        # Coefficient of eta^3 in partial_k g_ij.
        return 4 * metric_coefficient[i][j] if k == 0 else F(0)

    # g^ab = eta^-4 M^ab. Gamma^a_bc has power eta^-1.
    gamma = [[[sum(metric_coefficient[a][j] * (metric_derivative(b, c, j)
                      + metric_derivative(c, b, j) - metric_derivative(j, b, c))
                    for j in DIM) / 2 for c in DIM] for b in DIM] for a in DIM]

    def connection_derivative(k, a, b, c):
        # Coefficient of eta^-2 in partial_k Gamma^a_bc.
        return -gamma[a][b][c] if k == 0 else F(0)

    ricci = [[F(0) for _ in DIM] for _ in DIM]
    for i in DIM:
        for j in DIM:
            for k in DIM:
                ricci[i][j] += connection_derivative(k, k, j, i)
                ricci[i][j] -= connection_derivative(j, k, k, i)
                for m in DIM:
                    ricci[i][j] += gamma[k][k][m] * gamma[m][j][i]
                    ricci[i][j] -= gamma[k][j][m] * gamma[m][k][i]
    assert ricci == diagonal([6, 6, 6, 6])
    scalar = sum(metric_coefficient[i][j] * ricci[i][j] for i in DIM for j in DIM)
    assert scalar == 12  # Scalar curvature has power eta^-6.
    einstein = [[ricci[i][j] - metric_coefficient[i][j] * scalar / 2
                 for j in DIM] for i in DIM]
    assert einstein == diagonal([12, 0, 0, 0])  # Covariant components have power eta^-2.
    mixed = product(metric_coefficient, einstein)
    assert mixed == diagonal([-12, 0, 0, 0])  # Mixed components have power eta^-6.
    # For kappa>0, rho=12/(kappa eta^6), u=eta^-2 d/deta and p=0.
    # Then kappa rho u_a u_b has the same eta^-2 coefficients as G_ab.
    lowered_unit_coefficients = [-1, 0, 0, 0]
    geometric_stress = [[F(12 * lowered_unit_coefficients[i] * lowered_unit_coefficients[j])
                         for j in DIM] for i in DIM]
    assert geometric_stress == einstein
    return {"metric": "eta^4 diag(-1,1,1,1), eta>0",
            "Ricci_covariant": "eta^-2 diag(6,6,6,6)",
            "scalar_curvature": "12 eta^-6",
            "Einstein_mixed": "eta^-6 diag(-12,0,0,0)",
            "density": "12/(kappa eta^6)", "future_unit_rest": "eta^-2 partial_eta"}


def fluid_tensor():
    rho, pressure = F(7, 3), F(-1, 6)
    u = [F(5, 3), F(4, 3), F(0), F(0)]
    lowered = [s * v for s, v in zip(SIGNS, u)]
    assert sum(v * w for v, w in zip(u, lowered)) == -1
    identity = diagonal([1] * 4)
    stress = [[(rho + pressure) * u[i] * lowered[j] + pressure * identity[i][j]
               for j in DIM] for i in DIM]
    projector = [[(stress[i][j] - pressure * identity[i][j]) / (-rho - pressure)
                  for j in DIM] for i in DIM]
    assert all(projector[i][j] == -u[i] * lowered[j] for i in DIM for j in DIM)
    assert product(projector, projector) == projector
    assert [sum(stress[i][j] * u[j] for j in DIM) for i in DIM] == [-rho * v for v in u]
    degenerate = [[(rho - rho) * u[i] * lowered[j] - rho * identity[i][j]
                   for j in DIM] for i in DIM]
    assert degenerate == diagonal([-rho] * 4)
    return {"rho": str(rho), "pressure": str(pressure), "future_unit_velocity": list(map(str, u)),
            "verified": ["normalized eigenvector", "rank-one idempotent", "degenerate scalar stress"]}


if __name__ == "__main__":
    print(json.dumps({"Minkowski": rational_boost(), "dust": conformal_dust(),
                      "stress": fluid_tensor()}, indent=2))
