"""Independent exact checks. Uses only the Python standard library and writes to stdout."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
import json
from math import isqrt


def transpose(a):
    return list(map(list, zip(*a)))


def mm(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in transpose(b)] for row in a]


def linear(*terms):
    return [[sum(c*a[i][j] for c, a in terms) for j in range(len(terms[0][1][0]))]
            for i in range(len(terms[0][1]))]


def diag(*entries):
    return [[Q(v if i == j else 0) for j in range(len(entries))] for i, v in enumerate(entries)]


def trace(a):
    return sum(row[i] for i, row in enumerate(a))


def mv(a, v):
    return [sum(x*y for x, y in zip(row, v)) for row in a]


def bilinear(g, u, v):
    return sum(x*y for x, y in zip(u, mv(g, v)))


def dyad(x):
    return [[v*w for w in x] for v in x]


def gauss(a):
    """Return inverse and determinant using exact row reduction."""
    n = len(a)
    u = [list(map(Q, row)) + list(diag(*([1]*n))[i]) for i, row in enumerate(a)]
    d = Q(1)
    for j in range(n):
        k = next(i for i in range(j, n) if u[i][j] != 0)
        if j != k:
            u[j], u[k] = u[k], u[j]
            d *= -1
        v = u[j][j]
        d *= v
        u[j] = [entry/v for entry in u[j]]
        for i in range(n):
            if i != j:
                s = u[i][j]
                u[i] = [x-s*y for x, y in zip(u[i], u[j])]
    return [row[n:] for row in u], d


def unit(g, v):
    s = -bilinear(g, v, v)
    assert s > 0
    root = Q(isqrt(s.numerator), isqrt(s.denominator))
    assert root*root == s
    return [x/root for x in v]


def selector(g, covariant_tensor, timelike_probe):
    """Independent tensor-to-vector implementation with the stated input probe."""
    a = mm(gauss(g)[0], covariant_tensor)
    identity = diag(1, 1, 1, 1)
    b = linear((1, a), (-trace(a)/4, identity))
    b2 = mm(b,b)
    q, j = trace(b2), trace(mm(b,b2))
    if q == 0:
        return None
    h = -2*j/q
    p = (trace(a)+h)/4
    projector = linear((p/h, identity), (-1/h, a))
    assert mm(projector, projector) == projector
    return h, p, unit(g, mv(projector, timelike_probe))


def pull(covariant, jac):
    return mm(transpose(jac), mm(covariant, jac))


def flat_and_control():
    g = diag(-1,1,1,1)
    ttox = [[1,1,0,0], [1,-1,0,0], [0,0,1,0], [0,0,0,1]]
    cartesian = mm(gauss(ttox)[0], mm(diag(2,Q(1,2),1,1),ttox))
    assert cartesian == [[Q(5,4),Q(3,4),0,0], [Q(3,4),Q(5,4),0,0], [0,0,1,0], [0,0,0,1]]
    assert pull(g,cartesian)==g
    assert gauss(cartesian)[1] == 1
    block = linear((1,cartesian),(-1,diag(1,1,1,1)))
    _, det = gauss([r[:2] for r in block[:2]])
    assert det == Q(-1,2)
    assert all(x==0 for row in block[2:] for x in row)
    v = [Q(4), 0, 0, 0]
    assert unit(g,mv(cartesian,v)) == mv(cartesian,unit(g,v))
    e = [1,0,0,0]
    assert mv(cartesian,e) != e
    return {"cartesian_boost_first_row": list(map(str,cartesian[0])), "fixed_longitudinal_determinant": str(det),
            "transverse_metric_eigenvalues": [1,1], "control_normalization_commutes": True}


def stress_signs_and_degeneracy():
    g = diag(-1,1,1,1)
    u = [Q(5,4),0,Q(3,4),0]
    probes = [[Q(1),0,0,0],[Q(5,3),Q(4,3),0,0]]
    assert bilinear(g,u,u) == -1
    for probe in probes:
        assert bilinear(g,probe,probe) == -1 and bilinear(g,u,probe) < 0
    jac = [[1,2,0,0],[0,1,1,0],[0,0,1,1],[0,0,0,1]]
    inv = gauss(jac)[0]
    for density, pressure in [(Q(4,7),Q(5,11)),(Q(2,7),Q(-13,11))]:
        h = density + pressure
        t = linear((pressure,g),(h,dyad(mv(g,u))))
        assert t == linear((pressure,g),(h,dyad(mv(g,[-x for x in u]))))
        for v in probes:
            assert selector(g,t,v) == (h,pressure,u)
            assert selector(pull(g,jac),pull(t,jac),mv(inv,v)) == (h,pressure,mv(inv,u))
    p=Q(15,7)
    for witness in (u,probes[0]):
        tensor=linear((p,g),(Q(0),dyad(mv(g,witness))))
        assert tensor==linear((p,g)) and selector(g,tensor,probes[0]) is None
    return {"enthalpies":[str(Q(4,7)+Q(5,11)),str(Q(2,7)-Q(13,11))],"frame_changes":2,
            "hidden_sign_and_future_probes":True,"pure_trace_gives_same_tensor_for_distinct_timelike_lines":True}


# Coefficients of homogeneous quadratics in (1,x,y,z) represent polynomials of
# degree at most two. This checks identities of coefficients, not fitted data.
monomials = list(combinations_with_replacement(range(4), 2))


def monomial(i,j):
    key = tuple(sorted((i,j)))
    return [Q(m == key) for m in monomials]


def combine(*terms):
    return [sum(c*p[j] for c,p in terms) for j in range(len(monomials))]


def sphere_all_points():
    one = monomial(0,0)
    d = combine(*[(1,monomial(i,i)) for i in range(4)])
    # For g = exp(2f) delta in three dimensions, f=log(2L)-log(D).
    # These are D^2 f_ij and D^2 f_i f_j respectively.
    def hessian(i,j):
        return combine((-2*(i==j),d),(4,monomial(i,j)))
    def gradient_product(i,j):
        return combine((4,monomial(i,j)))
    trace_sum = combine(*[(1,hessian(k,k)) for k in (1,2,3)], *[(1,gradient_product(k,k)) for k in (1,2,3)])
    for i,j in product((1,2,3),repeat=2):
        ric = combine((-1,hessian(i,j)),(1,gradient_product(i,j)),(-int(i==j),trace_sum))
        assert ric == combine((8*(i==j),one))
    # Independent invertibility test for the candidate's finite determining set.
    vec = [(1,0,0), (0,1,0), (0,0,1)]
    pts = [(0,0,0)] + [tuple(s*z for z in v) for v in vec for s in (-1,1)]
    pts += [tuple(a+b for a,b in zip(vec[i],vec[j])) for i in range(3) for j in range(i+1,3)]
    vandermonde = [[(1,*pt)[i]*(1,*pt)[j] for i,j in monomials] for pt in pts]
    _,det = gauss(vandermonde)
    assert abs(det)==8
    return {"spatial_ricci_polynomials":9,"coefficients_per_polynomial":10,"stencil_determinant":str(det)}


def cylinder_einstein_and_both_flows():
    L,kappa = Q(11,7), Q(5,13)
    x = (Q(-2,3),Q(5,7),Q(7,11))
    d = 1+sum(s*s for s in x)
    phi = (2*L/d)**2
    g = diag(-1,phi,phi,phi)
    ric = diag(0,8/d**2,8/d**2,8/d**2)
    scalar = trace(mm(gauss(g)[0],ric))
    assert scalar == 6/L**2
    einstein = linear((1,ric),(-scalar/2,g))
    epsilon,p = 3/(kappa*L**2),-1/(kappa*L**2)
    u = [1,0,0,0]
    stress = linear((p,g),(epsilon+p,dyad(mv(g,u))))
    assert einstein == linear((kappa,stress))
    # Off-diagonal coordinate chart replaces every input by its actual pullback.
    jac = [[1,Q(1,4),0,0],[Q(1,3),1,0,0],[Q(1,7),0,1,0],[0,0,0,1]]
    inv = gauss(jac)[0]
    g1 = pull(g,jac)
    curvature1 = pull(ric,jac)
    trace1 = trace(mm(gauss(g1)[0],curvature1))
    g_tensor = linear((1/kappa,curvature1),(-trace1/(2*kappa),g1))
    stress1 = pull(stress,jac)
    probe = mv(inv,[Q(2),Q(1,9),0,0])
    assert bilinear(g1,probe,probe)<0
    expected=(epsilon+p,p,mv(inv,u))
    assert selector(g1,stress1,probe)==expected
    assert selector(g1,g_tensor,probe)==expected
    assert bilinear(g1,expected[2],expected[2])==-1
    assert mv(jac,expected[2])==u
    return {"test_point":list(map(str,x)),"L":str(L),"kappa":str(kappa),"scalar_curvature":str(scalar),
            "energy_density":str(epsilon),"pressure":str(p),"recovered_chart_components":list(map(str,expected[2])),
            "both_maps_agree":True,"inverse_chart_gives_dt_direction":True}


if __name__ == "__main__":
    print(json.dumps({"flat":flat_and_control(),"stress":stress_signs_and_degeneracy(),
                      "sphere":sphere_all_points(),"Einstein_solution":cylinder_einstein_and_both_flows()},indent=2))
