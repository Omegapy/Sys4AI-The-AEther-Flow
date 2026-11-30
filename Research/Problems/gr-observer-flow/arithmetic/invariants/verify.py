"""Exact checks for the null boost, the rest projector and the Einstein cylinder."""
from fractions import Fraction as F
from itertools import combinations, product
import json


def multiply(left, right):
    return [[sum(a * b for a, b in zip(row, col)) for col in zip(*right)] for row in left]


def eye(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def scale(s, m):
    return [[s * a for a in row] for row in m]


def plus(a, b):
    return [[v + w for v, w in zip(av, bv)] for av, bv in zip(a, b)]


def trace(m):
    return sum(m[i][i] for i in range(len(m)))


def recover(a):
    ident = eye(4)
    s = plus(a, scale(-trace(a) / 4, ident))
    s2 = multiply(s, s)
    q, r = trace(s2), trace(multiply(s2, s))
    if q == 0:
        return None
    h = -2 * r / q
    p = (trace(a) + h) / 4
    projector = scale(1 / h, plus(scale(p, ident), scale(-1, a)))
    return h, p, projector


def fluid_checks():
    ident = eye(4)
    u = [3, 2, 2, 0]
    covector = [-u[0], *u[1:]]
    assert sum(a * b for a, b in zip(covector, u)) == -1
    outer = [[F(y * x) for x in covector] for y in u]
    projector = scale(-1, outer)
    assert multiply(projector, projector) == projector
    for density, pressure in [(F(7), F(2)), (F(1), F(-5))]:
        h = density + pressure
        stress = plus(scale(pressure, ident), scale(h, outer))
        found_h, found_p, found_projector = recover(stress)
        assert (found_h, found_p, found_projector) == (h, pressure, projector)
        for observer in ([1, 0, 0, 0], [3, 0, 2, 2]):
            assert -observer[0]**2 + sum(x*x for x in observer[1:]) == -1
            image = [sum(a*b for a, b in zip(row, observer)) for row in projector]
            factor = -sum(a*b for a,b in zip(covector, observer))
            assert factor > 0 and image == [factor*x for x in u]
    assert recover(scale(F(3), ident)) is None
    return {"boosted_fluid_velocity": u, "signs_of_enthalpy": [1, -1], "degenerate_trace_square": 0}


def boost_checks():
    # Coordinates (t+x,t-x,y,z); twice the metric has null block [[0,-1],[-1,0]].
    b = [[F(0)]*4 for _ in range(4)]
    for i, v in enumerate((F(2), F(1, 2), F(1), F(1))):
        b[i][i] = v
    g = [[0, -1, 0, 0], [-1, 0, 0, 0], [0, 0, 2, 0], [0, 0, 0, 2]]
    assert multiply(multiply(list(zip(*b)), g), b) == g
    shift = plus(b, scale(-1, eye(4)))
    assert [shift[i][i] for i in range(4)] == [1, F(-1,2), 0, 0]
    assert b[0][0] * b[1][1] == 1 and min(b[0][0], b[1][1]) > 0
    return {"null_boost": ["2", "1/2", "1", "1"], "fixed_plane_metric": [1, 1]}


def delta(i, j):
    return int(i == j)


def spatial_ricci(points):
    dims = range(3)
    for x in points:
        d = 1 + sum(t*t for t in x)

        def linear(k, i, j):
            return delta(k,j)*x[i] + delta(k,i)*x[j] - delta(i,j)*x[k]

        def gamma(k, i, j):
            return F(-2*linear(k,i,j), d)

        def derivative(l, k, i, j):
            dl = delta(k,j)*delta(i,l) + delta(k,i)*delta(j,l) - delta(i,j)*delta(k,l)
            return F(-2*dl, d) + F(4*x[l]*linear(k,i,j), d*d)

        for i, j in product(dims, repeat=2):
            ric = sum(derivative(k,k,i,j) - derivative(j,k,i,k) for k in dims)
            ric += sum(gamma(k,k,l)*gamma(l,i,j)-gamma(k,j,l)*gamma(l,i,k)
                       for k,l in product(dims, repeat=2))
            assert d*d*ric == 8*delta(i,j), (x, i, j, ric)
    return len(points)


def cylinder_checks():
    # These ten nodes are unisolvent for three-variable degree-at-most-two polynomials.
    nodes = [(0,0,0)] + [tuple(s*delta(i,j) for j in range(3))
                           for i in range(3) for s in (-1,1)]
    nodes += [tuple(delta(i,k) + delta(j,k) for k in range(3))
              for i,j in combinations(range(3),2)]
    n = spatial_ricci(nodes)
    for a, kappa in ((F(3,2), F(8)), (F(7), F(3,5))):
        ric = [[F(0)] * 4 for _ in range(4)]
        for i in (1,2,3):
            ric[i][i] = 2/a**2
        scalar = trace(ric)
        einstein = plus(ric, scale(-scalar/2, eye(4)))
        density, pressure = 3/(kappa*a**2), -1/(kappa*a**2)
        stress = [[F(0)]*4 for _ in range(4)]
        for i, t in enumerate((-density,pressure,pressure,pressure)):
            stress[i][i] = t
        assert scale(kappa,stress) == einstein
        h, p, proj = recover(scale(1/kappa,einstein))
        assert (h,p) == (density+pressure,pressure)
        assert proj == [[int(i==j==0) for j in range(4)] for i in range(4)]
    return {"interpolation_nodes": n, "spatial_Ricci_components": 9,
            "checked_polynomial_identities": 9, "two_exact_scale_and_coupling_pairs": True}


if __name__ == "__main__":
    print(json.dumps({"vacuum": boost_checks(), "fluid": fluid_checks(),
                      "ultrastatic_round_sphere": cylinder_checks()}, indent=2))
