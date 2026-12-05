"""Reproduce the torus momentum, rotation jet and sampling geometry for a finite loop challenge."""
from itertools import product

import sympy as sp


def geometry():
    coordinates = sp.symbols("x y z", real=True)
    x, y, z = coordinates
    eta = sp.symbols("eta", real=True)
    a = eta*sp.sin(y)*(1-sp.cos(z))
    b = -eta*sp.sin(x)*(1-sp.cos(z))
    perturbation = sp.Matrix([[0, 0, a], [0, 0, b], [a, b, 0]])
    curvature = -sp.eye(3) + perturbation
    energy = (sp.trace(curvature)**2 - sp.trace(curvature*curvature))/2
    assert sp.expand(energy - (3 - a*a - b*b)) == 0

    def divergence(matrix):
        return sp.Matrix([sum(matrix[i, j].diff(coordinates[i]) for i in range(3)) for j in range(3)])

    momentum = divergence(curvature)
    assert momentum == eta*sp.sin(z)*sp.Matrix([sp.sin(y), -sp.sin(x), 0])
    cutoff = sp.Function("cutoff")(*coordinates)
    gradient = sp.Matrix([cutoff.diff(t) for t in coordinates])
    assert (divergence(cutoff*perturbation) - cutoff*momentum - perturbation*gradient).applyfunc(sp.expand).is_zero_matrix
    for axis in range(3):
        other = {t: 0 for i, t in enumerate(coordinates) if i != axis}
        assert perturbation.subs(other).is_zero_matrix and momentum.subs(other).is_zero_matrix

    origin = dict.fromkeys(coordinates, 0)
    number = sp.sqrt(energy**2 - momentum.dot(momentum))
    velocity_form = momentum / number
    curl = sp.Matrix([velocity_form[(i+2)%3].diff(coordinates[(i+1)%3])
                      - velocity_form[(i+1)%3].diff(coordinates[(i+2)%3]) for i in range(3)])
    assert curl.subs(origin).is_zero_matrix
    jet = curl.jacobian(coordinates).subs(origin)
    assert jet == eta*sp.diag(1, 1, -2)/3
    return jet.det()


def sampled_edges():
    # Every coordinate is divided by the positive loop radius.
    axes = sp.eye(3)
    through_origin, outside = 0, 0
    for normal, shift, sign in product(range(3), range(3), (-1, 1)):
        tangents = [i for i in range(3) if i != normal]
        center = sign*axes.col(shift)
        for tangent in tangents:
            fixed = next(i for i in tangents if i != tangent)
            for side in (-1, 1):
                edge_center = center + side*axes.col(fixed)
                distance_squared = sum(edge_center[i]**2 for i in range(3) if i != tangent)
                if distance_squared == 0:
                    assert edge_center[tangent] == 0
                    through_origin += 1
                else:
                    assert distance_squared >= 1
                    outside += 1
    assert (through_origin, outside) == (12, 60)
    return through_origin, outside


if __name__ == "__main__":
    print("determinant of original rotation derivative =", geometry())
    print("edges on coordinate axes, edges at distance at least r =", sampled_edges())
    r = sp.Rational(1, 8)
    eta_magnitude = sp.Rational(1, 8)
    lower = 4*eta_magnitude*(1-r*r/6)**2/(3*r*r)
    print("lower bound on a competing third-derivative bound at r = 1/8 =", lower)
