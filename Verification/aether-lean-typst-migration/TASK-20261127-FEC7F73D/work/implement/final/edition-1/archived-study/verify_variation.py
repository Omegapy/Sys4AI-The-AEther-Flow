#!/usr/bin/env python3
"""Recheck the candidate action and controls with exact second-order jets."""
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import permutations
import json
from math import prod, sqrt


@dataclass(frozen=True)
class Jet:
    value: Q
    linear: Q = Q(0)
    quadratic: Q = Q(0)

    @staticmethod
    def lift(x):
        return x if isinstance(x, Jet) else Jet(Q(x))

    def __add__(self, other):
        r = Jet.lift(other)
        return Jet(self.value + r.value, self.linear + r.linear,
                   self.quadratic + r.quadratic)

    __radd__ = __add__

    def __neg__(self):
        return Jet(-self.value, -self.linear, -self.quadratic)

    def __sub__(self, other):
        return self + -Jet.lift(other)

    def __rsub__(self, other):
        return Jet.lift(other) + -self

    def __mul__(self, other):
        r = Jet.lift(other)
        return Jet(self.value * r.value,
                   self.value * r.linear + self.linear * r.value,
                   self.value * r.quadratic + self.linear * r.linear
                   + self.quadratic * r.value)

    __rmul__ = __mul__


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def det(matrix):
    n = len(matrix)
    result = 0
    for p in permutations(range(n)):
        inversions = sum(p[i] > p[j] for i in range(n) for j in range(i + 1, n))
        result += (-1) ** inversions * prod(matrix[i][p[i]] for i in range(n))
    return result


def cofactor(matrix):
    n = len(matrix)
    return [[(-1) ** (i + j) * det([[matrix[k][l] for l in range(n) if l != j]
                                   for k in range(n) if k != i])
             for j in range(n)] for i in range(n)]


def diag(x, y, z):
    return ((x, 0, 0), (0, y, 0), (0, 0, z))


def expand_action(f, velocity, theta, gradient, phi, direction, mu, rho, bulk,
                  a, b, potential):
    df, dv, dtheta, dgradient, dphi = direction
    moved = [[Jet.lift(f[i][j]) + Jet(Q(0), Q(df[i][j])) for j in range(3)]
             for i in range(3)]
    jj = det(moved)
    jj_ratio = jj.linear / jj.value
    # The constant log(J) is irrelevant to the two derivative coefficients.
    log_increment = Jet(Q(0), jj_ratio, jj.quadratic / jj.value - jj_ratio**2 / 2)
    v = [Jet(Q(x), Q(dx)) for x, dx in zip(velocity, dv, strict=True)]
    th = Jet(Q(theta), Q(dtheta))
    gy = [Jet(Q(x), Q(dx)) for x, dx in zip(gradient, dgradient, strict=True)]
    pc = Jet(Q(phi), Q(dphi))
    deformation = jj - 1
    w = (sum(dot(row, row) for row in moved) - 3) * (mu / 2)
    # Multiplication by rationals suffices for the truncated polynomial.
    w += -mu * log_increment + ((bulk - 2 * mu / 3) / 2) * deformation * deformation
    return (rho / 2) * dot(v, v) - w + Q(1, 2) * a(jj) * th * th \
        - Q(1, 2) * b(jj) * dot(gy, gy) - potential(jj, pc)


def rank_one(u, xi):
    return [[p * d for d in xi] for p in u]


def plane_direction(amplitude, omega, xi):
    u, q = amplitude[:3], amplitude[3]
    return (rank_one(u, xi), [-omega * ui for ui in u],
            -omega * q, [q * d for d in xi], 0)


def matrix_from_action(state, omega, xi):
    basis = [tuple(1 if i == j else 0 for i in range(4)) for j in range(4)]

    def form(amp):
        return -2 * expand_action(*state[:5], plane_direction(amp, omega, xi),
                                  *state[5:]).quadratic

    diagonal = [form(e) for e in basis]
    return [[diagonal[i] if i == j else
             (form([x + y for x, y in zip(e, v, strict=True)]) - diagonal[i] - diagonal[j]) / 2
             for j, v in enumerate(basis)] for i, e in enumerate(basis)]


def scalar_derivatives(law, j, phi=None, move_phi=False):
    jet = Jet(j, Q(0) if move_phi else Q(1))
    phi_jet = Jet(phi, Q(int(move_phi))) if phi is not None else None
    z = law(jet, phi_jet) if phi_jet is not None else law(jet)
    z = Jet.lift(z)
    return z.value, z.linear, 2 * z.quadratic


def asserted_matrix(state, omega, xi):
    f, _, theta, y, phi, mu, rho, bulk, a, b, potential = state
    j = Q(det(f))
    w = [dot(row, xi) for row in cofactor(f)]
    a0, a1, a2 = scalar_derivatives(a, j)
    b0, b1, b2 = scalar_derivatives(b, j)
    _, _, v2 = scalar_derivatives(potential, j, phi)
    cap = mu / j**2 + bulk - 2 * mu / 3 + v2 - a2 * theta**2 / 2 + b2 * dot(y, y) / 2
    d = mu * dot(xi, xi) - rho * omega**2
    s = b0 * dot(xi, xi) - a0 * omega**2
    m = a1 * theta * omega + b1 * dot(y, xi)
    matrix = [[d * (i == k) + cap * w[i] * w[k] for k in range(3)] + [m * w[i]]
              for i in range(3)] + [[m * wi for wi in w] + [s]]
    return matrix, d**2 * ((d + cap * dot(w, w)) * s - m**2 * dot(w, w))


def energy_control():
    stretch, epsilon, gamma = Q(101, 100), Q(1, 10), Q(1, 20)
    shear, bore = Q(1), 1 + 1 / stretch**2
    scalar = 1 + epsilon * (stretch - 1)
    off = epsilon * gamma
    shifted_stress = 1 - 1 / stretch + epsilon * gamma**2 / 2
    # The published bound uses |cof(F)| < 2 and the largest column s.
    assert 1 + 2 * stretch**2 < 4
    lower = min(1 - 2 * stretch * shifted_stress, scalar) - 2 * epsilon * gamma
    assert lower > Q(96, 100)
    assert bore > shear and scalar > shear and (bore - shear) * (scalar - shear) > off**2
    discr = (bore - scalar)**2 + 4 * off**2
    low = (float(bore + scalar) - sqrt(float(discr))) / 2
    high = (float(bore + scalar) + sqrt(float(discr))) / 2
    t = -1 / stretch + epsilon * gamma**2 / 2
    return {"J": str(stretch), "scalar_gradient": str(gamma),
            "stress_diagonal": [str(stretch + t), str(1 + t * stretch),
                                str(1 + t * stretch)],
            "scalar_flux_on_e1": str(scalar * gamma),
            "constant_scalar_speed_square_split": str(scalar - shear),
            "mixed_block_C_squared_diagonal": [str(bore), str(scalar)],
            "mixed_block_off_diagonal": str(off),
            "frozen_squared_speeds_approx": [low, high],
            "dimensionless_energy_lower_bound": str(lower)}


def matrix_rank(matrix):
    data = [[Q(x) for x in row] for row in matrix]
    nrows, ncols = len(data), len(data[0])
    pivots = 0
    for column in range(ncols):
        pivot = next((i for i in range(pivots, nrows) if data[i][column]), None)
        if pivot is None:
            continue
        data[pivot], data[pivots] = data[pivots], data[pivot]
        for i in range(pivots + 1, nrows):
            scale = data[i][column] / data[pivots][column]
            data[i] = [x - scale * y for x, y in zip(data[i], data[pivots], strict=True)]
        pivots += 1
        if pivots == nrows:
            break
    return pivots


def verify():
    f_oblique = ((Q(101, 100), Q(1, 37), 0),
                 (Q(1, 53), Q(99, 100), Q(1, 71)),
                 (0, Q(-1, 67), Q(201, 200)))
    axis = (Q(1), Q(0), Q(0))
    zero = (Q(0),) * 3
    mu = rho = a0 = Q(1)
    bulk = Q(2, 3)
    constant_a = lambda _: a0
    constant_b = lambda _: a0
    zero_v = lambda j, phi: Q(0)
    perturbed_b = lambda j: a0 * (1 + Q(1, 10) * (j - 1))
    def nonconstant_a(j):
        d = j - 1
        return 2 + Q(1, 5) * d + Q(2, 7) * d * d

    def nonconstant_b(j):
        d = j - 1
        return 2 - Q(1, 13) * d + Q(1, 8) * d * d

    def nonzero_v(j, phi):
        d = j - 1
        return Q(2, 9) * d * d + Q(1, 5) * j * phi * phi

    rest = diag(1, 1, 1)
    stretch = diag(Q(101, 100), 1, 1)
    common = (mu, rho, bulk)
    states = [
        (rest, zero, Q(0), zero, Q(0), *common, constant_a, constant_b, zero_v),
        (rest, zero, Q(0), zero, Q(0), *common, constant_a, perturbed_b, zero_v),
        (stretch, zero, Q(0), zero, Q(0), *common, constant_a, perturbed_b, zero_v),
        (stretch, zero, Q(0), (Q(1, 20), 0, 0), Q(0), *common,
         constant_a, perturbed_b, zero_v),
        (f_oblique, (Q(1, 23), 0, 0), Q(1, 47), (Q(1, 31), Q(-1, 79), Q(1, 61)),
         Q(1, 43), *common, nonconstant_a, nonconstant_b, nonzero_v),
    ]
    matrix_cases = 0
    for state in states:
        for omega in (Q(-7, 5), Q(7, 5), Q(1)):
            for xi in (axis, (Q(3, 5), Q(4, 5), 0), (Q(1, 2), Q(-2, 3), Q(3, 7))):
                observed = matrix_from_action(state, omega, xi)
                expected, characteristic = asserted_matrix(state, omega, xi)
                assert observed == expected, (state, omega, xi)
                assert det(observed) == characteristic, (state, omega, xi)
                matrix_cases += 1

    for sign in (-1, 1):
        pos, neg = [matrix_from_action(state, Q(sign), axis) for state in states[:2]]
        assert pos == neg and 4 - matrix_rank(pos) == 3
        for state in states[2:4]:
            assert 4 - matrix_rank(matrix_from_action(state, Q(sign), axis)) == 2

    # Check nominal stress directly against a full-action first variation.
    state = states[-1]
    f, vel, theta, y, phi, mu, rho, bulk, a, b, pot = state
    j = Q(det(f))
    _, a1, _ = scalar_derivatives(a, j)
    _, b1, _ = scalar_derivatives(b, j)
    _, v1, _ = scalar_derivatives(pot, j, phi)
    cof = cofactor(f)
    d = -mu / j + (bulk - 2 * mu / 3) * (j - 1) + v1 \
        - a1 * theta**2 / 2 + b1 * dot(y, y) / 2
    for i in range(3):
        for k in range(3):
            df = [[int((u, v) == (i, k)) for v in range(3)] for u in range(3)]
            observed = -expand_action(f, vel, theta, y, phi, (df, zero, 0, zero, 0),
                                      mu, rho, bulk, a, b, pot).linear
            assert observed == mu * f[i][k] + d * cof[i][k]

    return {"status": "pass", "matrix_and_determinant_cases": matrix_cases,
            "rest_control_rank_both_sheets": 1,
            "split_control_rank_both_sheets": 2,
            "potential_dependent_nominal_stress_components": 9,
            "affine_witness": energy_control()}


if __name__ == "__main__":
    print(json.dumps(verify(), indent=2))
