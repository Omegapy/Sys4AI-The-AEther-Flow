"""Exact three-dimensional elastic energy curvatures in reference-volume units."""

from fractions import Fraction as Q
from itertools import combinations
import json


def rational(x):
    if isinstance(x, float):
        raise TypeError("Use integers, fractions or rational strings for exact input.")
    return Q(x)


def vector(v):
    if len(v) != 3:
        raise ValueError("Expected three components.")
    return tuple(rational(x) for x in v)


def matrix(m):
    if len(m) != 3:
        raise ValueError("Expected a three-by-three matrix.")
    return tuple(vector(row) for row in m)


I = matrix(((1, 0, 0), (0, 1, 0), (0, 0, 1)))
E1, E2, E3 = I


def transpose(m):
    return tuple(zip(*m))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def mv(m, v):
    return tuple(dot(row, v) for row in m)


def mul(a, b):
    return tuple(tuple(dot(row, col) for col in transpose(b)) for row in a)


def plus(a, b):
    return tuple(tuple(x + y for x, y in zip(row, col)) for row, col in zip(a, b))


def scale(c, a):
    return tuple(tuple(c * x for x in row) for row in a)


def outer(v, w):
    return tuple(tuple(x * y for y in w) for x in v)


def trace(m):
    return sum(m[i][i] for i in range(3))


def frobenius(a, b):
    return sum(dot(row, col) for row, col in zip(a, b))


def det(m):
    (a, b, c), (d, e, f), (g, h, i) = m
    return a * (e*i - f*h) - b * (d*i - f*g) + c * (d*h - e*g)


def green(f):
    return scale(Q(1, 2), plus(mul(transpose(f), f), scale(-1, I)))


def determinant_terms(f, h):
    """Linear and quadratic coefficients of det(F+sH) by column multilinearity."""
    fc, hc = transpose(f), transpose(h)

    def coeff(order):
        value = Q(0)
        for cols in combinations(range(3), order):
            value += det(tuple(hc[j] if j in cols else fc[j] for j in range(3)))
        return value

    return coeff(1), coeff(2)


def volume_derivatives(j, k, mu, zeta):
    lam = k - Q(2, 3) * mu
    return (-mu/j + lam*(j-1) + 4*zeta*mu*(j-1)**3,
            mu/j**2 + lam + 12*zeta*mu*(j-1)**2)


def curvature(f, h, k, mu, law="add", eta=0, zeta=0, *, augmented=False):
    """D²W(F)[H,H] for arbitrary H. The augmented term is optional."""
    f, h = matrix(f), matrix(h)
    k, mu, eta, zeta = map(rational, (k, mu, eta, zeta))
    j = det(f)
    if min(j, k, mu) <= 0 or not 0 <= eta <= 1 or zeta < 0:
        raise ValueError("Require J,K,mu positive, eta in [0,1], and zeta nonnegative.")
    if law not in ("add", "old", "mixture"):
        raise ValueError("Expected add, old, or mixture.")
    if law != "add" and zeta:
        raise ValueError("The prescribed mixture uses the original g; zeta belongs to add.")

    e = green(f)
    ft_h = mul(transpose(f), h)
    d = scale(Q(1, 2), plus(ft_h, transpose(ft_h)))
    hth = mul(transpose(h), h)
    lam = k - Q(2, 3)*mu
    old = 2*mu*(frobenius(d, d) + frobenius(e, hth))
    old += lam*(trace(d)**2 + trace(e)*trace(hth))

    j1, j2 = determinant_terms(f, h)
    gp, gpp = volume_derivatives(j, k, mu, zeta)
    additive = mu*frobenius(h, h) + gpp*j1**2 + 2*gp*j2
    weight = {"add": Q(0), "old": Q(1), "mixture": eta}[law]
    value = weight*old + (1-weight)*additive
    return value + 2*mu*j2 if augmented else value


def polarize(directions, quadratic):
    diagonal = [quadratic(h) for h in directions]
    m = [[Q(0) for _ in directions] for _ in directions]
    for i, di in enumerate(diagonal):
        m[i][i] = di
        for j in range(i):
            v = (quadratic(plus(directions[i], directions[j])) - di - diagonal[j])/2
            m[i][j] = m[j][i] = v
    return tuple(tuple(row) for row in m)


def acoustic(f, xi, k, mu, law="add", eta=0, zeta=0):
    """Full material acoustic stiffness for a material covector xi; no density factor."""
    xi = vector(xi)
    if dot(xi, xi) == 0:
        raise ValueError("A wave covector must have a nonzero spatial part.")
    return polarize([outer(p, xi) for p in I],
                    lambda h: curvature(f, h, k, mu, law, eta, zeta))


def augmented_matrix(f, k, mu, law, zeta=0):
    directions = [outer(p, q) for p in I for q in I]
    return polarize(directions, lambda h: curvature(f, h, k, mu, law, zeta=zeta,
                                                     augmented=True))


def domain_bound(f, k, mu, zmax):
    """Exact maximum row-sum distance from the common augmented resting Hessian."""
    rest = augmented_matrix(I, k, mu, "add")
    bounds = []
    for law, z in (("old", 0), ("add", 0), ("add", zmax)):
        c = augmented_matrix(f, k, mu, law, z)
        bounds.append(max(sum(abs(x-y) for x,y in zip(row, ref))
                          for row, ref in zip(c, rest)))
    return max(bounds)


def old_energy(f, k, mu):
    e = green(f)
    return mu*frobenius(e, e) + (k-Q(2, 3)*mu)*trace(e)**2/2


def tests():
    k, mu, rho, zmax = map(Q, (2, 1, 3, 1))
    a = k + mu/3
    eps = min(mu, a)/4
    delta = Q(1, 1000)
    stretch = lambda lam: matrix(((lam, 0, 0), (0, 1, 0), (0, 0, 1)))
    shear = plus(I, scale(delta, outer(E1, E2)))
    states = {"rest": I, "compression": stretch(1-delta),
              "extension": stretch(1+delta), "simple_shear": shear,
              "unequal_stretches": matrix(((1+delta,0,0),(0,1-delta,0),(0,0,1)))}
    bounds = {name:domain_bound(f,k,mu,zmax) for name,f in states.items()}
    assert all(b < eps for b in bounds.values())
    assert all(volume_derivatives(det(f),k,mu,0)[1] > 0 for f in states.values())

    cstar = augmented_matrix(I, k, mu, "add")
    matrix_units = [outer(p, q) for p in I for q in I]
    ref = tuple(tuple(mu*frobenius(x, y) + a*trace(x)*trace(y) for y in matrix_units)
                for x in matrix_units)
    assert cstar == ref == augmented_matrix(I,k,mu,"old")
    assert acoustic(I,E2,k,mu) == plus(scale(mu,I),scale(a,outer(E2,E2)))

    n = (Q(2,3), Q(-2,3), Q(1,3))
    ptest = (Q(1), Q(2), Q(-1))
    transverse = plus(I, scale(-1, outer(n,n)))
    assert dot(n,n) == 1 and mul(transverse,transverse) == transverse
    assert trace(transverse) == 2
    for f in states.values():
        j = det(f)
        xi = mv(transpose(f), n)
        h = outer(ptest, xi)
        j1, j2 = determinant_terms(f,h)
        assert j2 == 0 and det(h) == 0 and j1 == j*dot(ptest,n)
        for s in (Q(-3,7), Q(2,5)):
            assert det(plus(f,scale(s,h))) == j+s*j1
        for z in (0,zmax):
            qr = acoustic(f,xi,k,mu,zeta=z)
            qe = scale(1/j,qr)
            qt = mu*dot(xi,xi)/j
            long_increment = j*volume_derivatives(j,k,mu,z)[1]
            assert qe == plus(scale(qt,I),scale(long_increment,outer(n,n)))
            assert mul(qe,transverse) == scale(qt,transverse)
            assert mv(qe,n) == tuple((qt+long_increment)*x for x in n)
            assert scale(j/rho,qe) == scale(1/rho,qr)
        # Compare the polarized old energy to its fully expanded bilinear form.
        e = green(f)
        lam = k - Q(2,3)*mu
        s_tensor = plus(scale(2*mu,e),scale(lam*trace(e),I))
        b = mul(f,transpose(f))
        r = mv(f,xi)
        analytic_old = plus(scale(dot(xi,mv(s_tensor,xi)), I),
                            plus(scale(mu*dot(xi,xi), b),scale(a,outer(r,r))))
        assert acoustic(f,xi,k,mu,"old") == analytic_old
        # Quartic exact second derivative of the old energy around the actual F.
        step = Q(1,64)
        values = [old_energy(plus(f,scale(i*step,h)),k,mu) for i in (-2,-1,0,1,2)]
        second = dot((-1,16,-30,16,-1),values)/(12*step**2)
        assert second == curvature(f,h,k,mu,"old")
    eta_probe = Q(1,10**6)
    splits = {}
    for tag in ("compression","extension"):
        f = states[tag]
        lam = f[0][0]
        for eta in (Q(0),eta_probe,Q(1)):
            qr = acoustic(f,E2,k,mu,"mixture",eta=eta)
            assert all(qr[i][j] == 0 for i in range(3) for j in range(3) if i!=j)
            difference = (qr[0][0]-qr[2][2])/rho
            assert difference == eta*mu*(lam**2-1)/rho
            splits[tag+" eta="+str(eta)] = str(difference)
    f = states["extension"]
    base = acoustic(f,E2,k,mu)
    changed = acoustic(f,E2,k,mu,zeta=zmax)
    diff = plus(changed,scale(-1,base))
    expected = 12*zmax*mu*(det(f)-1)**2*det(f)**2
    assert diff == scale(expected,outer(E2,E2)) and expected > 0

    # Choose c0=1, |F^T k|=1 and a translating background for a rational null covector.
    f = states["simple_shear"]
    lab_k = (Q(1), -delta, Q(0))
    v = (Q(1,3), Q(-1,4), Q(2))
    material_xi = mv(transpose(f),lab_k)
    omega = 1+dot(v,lab_k)
    assert material_xi == E1 and (omega-dot(v,lab_k))**2 == dot(material_xi,material_xi)
    assert omega**2 != dot(material_xi,material_xi)
    assert volume_derivatives(Q(2),Q(1,12),mu,0)[1] < 0
    return {"status":"passed","state_bounds":{name:str(b) for name,b in bounds.items()},
            "required_upper_bound":str(eps), "full_rest_hessian_entries":81,
            "signed_squared_speed_differences":splits,
            "volume_variation_longitudinal_delta_speed_squared":str(expected/rho),
            "cofactor_projector_density_and_kinematic_controls":"passed",
            "outside_domain_gpp":str(volume_derivatives(Q(2),Q(1,12),mu,0)[1])}


if __name__ == "__main__":
    print(json.dumps(tests(),indent=2,sort_keys=True))
