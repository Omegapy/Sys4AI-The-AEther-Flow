#!/usr/bin/env python3
"""Replay the balance derivation at exact finite inputs using rational arithmetic."""

from dataclasses import dataclass, replace
from fractions import Fraction as Q
from itertools import permutations
import json
from math import sqrt


I3 = tuple(tuple(Q(i == j) for j in range(3)) for i in range(3))
I4 = tuple(tuple(Q(i == j) for j in range(4)) for i in range(4))
ZERO = (Q(0),) * 3


@dataclass(frozen=True)
class Jet:
    """Background and law derivatives at one material event."""

    F: tuple
    theta: Q = Q(0)
    G: tuple = ZERO
    rho: Q = Q(1)
    mu: Q = Q(1)
    K: Q = Q(1)
    a: Q = Q(1)
    b: Q = Q(1)
    ap: Q = Q(0)
    app: Q = Q(0)
    bp: Q = Q(0)
    bpp: Q = Q(0)
    VJ: Q = Q(0)
    VJJ: Q = Q(0)
    rest_VJ: Q = Q(0)

    def volume_law(self):
        J = det(self.F)
        volumetric = self.K - 2 * self.mu / 3
        g1 = -self.mu / J + volumetric * (J - 1)
        g2 = self.mu / J**2 + volumetric
        q = g1 + self.VJ - self.ap * self.theta**2 / 2 + self.bp * dot(self.G, self.G) / 2
        alpha = g2 + self.VJJ - self.app * self.theta**2 / 2 + self.bpp * dot(self.G, self.G) / 2
        return q, alpha


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def plus(a, b):
    return tuple(x + y for x, y in zip(a, b, strict=True))


def cross(a, b):
    return tuple(a[j] * b[k] - a[k] * b[j] for j, k in ((1, 2), (2, 0), (0, 1)))


def transpose(matrix):
    return tuple(zip(*matrix, strict=True))


def contract(a, b):
    return sum(dot(row_a, row_b) for row_a, row_b in zip(a, b, strict=True))


def outer(a, b):
    return tuple(tuple(x * y for y in b) for x in a)


def matvec(matrix, vector):
    return tuple(dot(row, vector) for row in matrix)


def cofactor(F):
    c0, c1, c2 = transpose(F)
    return transpose((cross(c1, c2), cross(c2, c0), cross(c0, c1)))


def cofactor_increment(F, H):
    Fcols = transpose(F)
    Hcols = transpose(H)
    cols = []
    for j, k in ((1, 2), (2, 0), (0, 1)):
        cols.append(plus(cross(Hcols[j], Fcols[k]), cross(Fcols[j], Hcols[k])))
    return transpose(cols)


def det(matrix):
    n = len(matrix)
    result = Q(0)
    for terms in permutations(range(n)):
        inversions = sum(terms[i] > terms[j] for i in range(n) for j in range(i + 1, n))
        sign = (-1) ** inversions
        for i, j in enumerate(terms):
            sign *= matrix[i][j]
        result += sign
    return result


def symbol_from_balance(jet, xi, omega):
    """Apply frozen incremental stress and both scalar fluxes to each basis amplitude."""
    C = cofactor(jet.F)
    tau = -omega
    q, alpha = jet.volume_law()
    columns = []
    for mode in I4:
        p, psi = mode[:3], mode[3]
        H = outer(p, xi)
        delta_J = contract(C, H)
        delta_C = cofactor_increment(jet.F, H)
        delta_G = tuple(k * psi for k in xi)
        delta_theta = tau * psi
        delta_q = alpha * delta_J - jet.ap * jet.theta * delta_theta + jet.bp * dot(jet.G, delta_G)
        delta_P = tuple(
            tuple(jet.mu * H[i][j] + q * delta_C[i][j] + delta_q * C[i][j] for j in range(3))
            for i in range(3)
        )
        momentum = jet.a * delta_theta + jet.ap * jet.theta * delta_J
        flux = tuple(jet.b * d + jet.bp * g * delta_J for d, g in zip(delta_G, jet.G, strict=True))
        elastic = tuple(entry - jet.rho * tau**2 * pi for entry, pi in zip(matvec(delta_P, xi), p, strict=True))
        columns.append(elastic + (dot(xi, flux) - tau * momentum,))
    return transpose(columns)


def symbol_from_factors(jet, xi, omega):
    """Assemble the predicted block and determinant without differentiating stresses."""
    w = matvec(cofactor(jet.F), xi)
    k2 = dot(xi, xi)
    alpha = jet.volume_law()[1]
    h = jet.mu * k2 - jet.rho * omega**2
    d = jet.b * k2 - jet.a * omega**2
    m = jet.ap * jet.theta * omega + jet.bp * dot(jet.G, xi)
    top = tuple(
        tuple(h * I3[i][j] + alpha * w[i] * w[j] for j in range(3)) + (m * w[i],)
        for i in range(3)
    )
    matrix = top + (tuple(m * wi for wi in w) + (d,),)
    w2 = dot(w, w)
    return matrix, h**2 * ((h + alpha * w2) * d - m**2 * w2)


def nullity(matrix):
    rows = [list(row) for row in matrix]
    rank = 0
    for column in range(len(rows[0])):
        pivot = next((i for i in range(rank, len(rows)) if rows[i][column]), None)
        if pivot is None:
            continue
        rows[pivot], rows[rank] = rows[rank], rows[pivot]
        for i in range(rank + 1, len(rows)):
            factor = rows[i][column] / rows[rank][column]
            rows[i] = [u - factor * v for u, v in zip(rows[i], rows[rank], strict=True)]
        rank += 1
    return len(rows[0]) - rank


def spatial_hessian_pivots(jet):
    """Exact elimination of the null-modified spatial Hessian on all 12 entries."""
    C = cofactor(jet.F)
    q, alpha = jet.volume_law()
    q += jet.mu - jet.rest_VJ
    basis = []
    for i in range(12):
        H = tuple(tuple(Q(i == 3 * r + k) for k in range(3)) for r in range(3))
        Z = tuple(Q(i == 9 + j) for j in range(3))
        basis.append((H, Z))

    def pair(lower, upper):
        H, Z = lower
        H1, Z1 = upper
        dJ, dJ1 = contract(C, H), contract(C, H1)
        return (
            jet.mu * contract(H, H1) + alpha * dJ * dJ1
            + q * contract(H, cofactor_increment(jet.F, H1))
            + jet.b * dot(Z, Z1)
            + jet.bp * (dJ * dot(jet.G, Z1) + dJ1 * dot(jet.G, Z))
        )

    rows = [[pair(x, y) for y in basis] for x in basis]
    assert rows == [list(row) for row in transpose(rows)]
    pivots = []
    for k in range(12):
        pivot = rows[k][k]
        assert pivot > 0
        pivots.append(pivot)
        for i in range(k + 1, 12):
            for j in range(k + 1, 12):
                rows[i][j] -= rows[i][k] * rows[k][j] / pivot
    return pivots


def check_symbol(jet, xi, frequencies):
    w = matvec(cofactor(jet.F), xi)
    transverse = next(cross(w, e) for e in I3 if cross(w, e) != ZERO)
    second = cross(w, transverse)
    for omega in frequencies:
        by_balance = symbol_from_balance(jet, xi, omega)
        by_factors, factored_det = symbol_from_factors(jet, xi, omega)
        assert by_balance == by_factors == transpose(by_balance)
        assert det(by_balance) == factored_det
        if jet.mu * dot(xi, xi) == jet.rho * omega**2:
            for v in (transverse, second):
                assert matvec(by_balance, v + (Q(0),)) == (Q(0),) * 4


def speed_controls():
    s = Q(65, 64)
    eps = Q(1, 32)
    F = ((s, Q(0), Q(0)), I3[1], I3[2])
    matched_at_rest = Jet(I3)
    split_at_rest = replace(matched_at_rest, bp=eps)
    for xi, frequencies in ((I3[0], (-1, 1)), ((Q(2), Q(1), Q(-2)), (-3, 3))):
        for omega in frequencies:
            assert symbol_from_balance(matched_at_rest, xi, Q(omega)) == symbol_from_balance(
                split_at_rest, xi, Q(omega)
            )
            assert nullity(symbol_from_balance(matched_at_rest, xi, Q(omega))) == 3

    matched = Jet(F)
    stationary_split = Jet(F, b=1 + eps * (s - 1), bp=eps)
    mixed = replace(stationary_split, G=(Q(1, 64), Q(0), Q(0)))
    results = {}
    for name, jet, multiplicity in (
        ("matched", matched, 3),
        ("stationary_split", stationary_split, 2),
        ("mixed", mixed, 2),
    ):
        assert jet.b > 0 and jet.a > 0 and det(jet.F) == s
        check_symbol(jet, I3[0], (-Q(1), Q(1), Q(3, 2)))
        for omega in (-Q(1), Q(1)):
            assert nullity(symbol_from_balance(jet, I3[0], omega)) == multiplicity
        results[name] = {
            "shear_eigenspace_dimension": multiplicity,
            "full_spatial_hessian_minimum_positive_elimination_pivot": str(min(spatial_hessian_pivots(jet))),
        }

    gap = eps * (s - 1)
    assert (stationary_split.b / stationary_split.a) - 1 == gap == Q(1, 2048)
    C = cofactor(F)
    q, alpha = mixed.volume_law()
    mode = symbol_from_balance(mixed, I3[0], Q(0))
    gamma = eps / 64
    assert alpha > Q(1, 3) and 0 < q + 1 < Q(1, 32)
    assert contract(C, C) < 4
    assert mode[0][0] == 1 + alpha and mode[3][3] == 1 + gap
    assert mode[0][3] == mode[3][0] == gamma
    assert alpha * gap - gamma**2 > 0
    assert symbol_from_balance(mixed, I3[1], Q(0))[3][:3] == ZERO
    spread = sqrt(float((alpha - gap) ** 2 + 4 * gamma**2))
    trace = float(2 + alpha + gap)
    results["mixed"].update({
        "diagonal_gap": str(gap),
        "normalized_coupling": str(gamma),
        "squared_speeds_approximate": [(trace - spread) / 2, (trace + spread) / 2],
        "both_reduced_squared_speeds_above_shear_exact": True,
    })
    results["stationary_split"]["scalar_minus_shear_squared_speed"] = str(gap)
    return results


def main():
    oblique = (Q(2), Q(1), Q(-2))
    F = ((Q(65, 64), Q(1, 40), Q(0)), (Q(0), Q(1), Q(1, 100)), I3[2])
    jet = Jet(
        F, theta=Q(1, 17), G=(Q(1, 64), Q(1, 91), Q(1, 133)),
        a=Q(5, 4), b=Q(5, 4), ap=Q(1, 32), app=-Q(1, 45),
        bp=Q(1, 21), bpp=Q(1, 33), VJ=Q(1, 64), VJJ=Q(1, 17),
    )
    frequencies = (-Q(3), Q(3), Q(0), -Q(11, 10), Q(11, 10))
    check_symbol(jet, oblique, frequencies)
    for omega in (-Q(3), Q(3)):
        assert nullity(symbol_from_balance(jet, oblique, omega)) == 2
    assert symbol_from_balance(jet, oblique, Q(3))[0][3] != symbol_from_balance(jet, oblique, -Q(3))[0][3]

    base = symbol_from_balance(jet, oblique, Q(3))
    assert symbol_from_balance(replace(jet, VJ=jet.VJ + 1), oblique, Q(3)) == base
    varied = symbol_from_balance(replace(jet, VJJ=jet.VJJ + 1), oblique, Q(3))
    w = matvec(cofactor(F), oblique) + (Q(0),)
    assert varied == tuple(plus(x, y) for x, y in zip(base, outer(w, w), strict=True))
    result = {
        "case_status": "passed",
        "pointwise_mixed_signs_and_determinant": "exact",
        "oblique_direction": [str(value) for value in oblique],
        "frequencies": [str(value) for value in frequencies],
        "VJ_rank_one_cancellation_and_VJJ_tangent": "exact",
        "controls": speed_controls(),
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

