"""Exact nominal-stress checks for three-dimensional elastic acoustics.

Rows are placement components. Columns are material components. Material
covectors use the reference basis. All public inputs are integers, rational
strings, or Fractions. No symbolic package, numerical differentiation or
external data are required.
"""
from fractions import Fraction as R

AXES = tuple(tuple(R(i == j) for j in range(3)) for i in range(3))
IDENTITY = AXES
ZERO = tuple(tuple(R(0) for _ in range(3)) for _ in range(3))


def rational(x):
    if isinstance(x, float):
        raise TypeError("supply integers, rational strings, or Fractions")
    return R(x)


def vec(xs):
    v = tuple(rational(x) for x in xs)
    if len(v) != 3:
        raise ValueError("expected three components")
    return v


def mat(rows):
    a = tuple(vec(row) for row in rows)
    if len(a) != 3:
        raise ValueError("expected three rows")
    return a


def dot(u, v):
    return sum(a*b for a, b in zip(u, v, strict=True))


def transpose(a):
    return tuple(zip(*a, strict=True))


def mv(a, v):
    return tuple(dot(row, v) for row in a)


def product(a, b):
    columns = transpose(b)
    return tuple(tuple(dot(row, col) for col in columns) for row in a)


def outer(u, v):
    return tuple(tuple(x*y for y in v) for x in u)


def scale(c, a):
    return tuple(tuple(c*x for x in row) for row in a)


def add(a, b):
    return tuple(tuple(x+y for x,y in zip(row,col,strict=True))
                 for row,col in zip(a,b,strict=True))


def minus(a, b):
    return add(a, scale(-1, b))


def trace(a):
    return sum(a[j][j] for j in range(3))


def inner(a, b):
    return sum(dot(row, col) for row,col in zip(a,b,strict=True))


def cross(u, v):
    return (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])


def cofactors(f):
    return (cross(f[1], f[2]), cross(f[2], f[0]), cross(f[0], f[1]))


def det(f):
    return dot(f[0], cross(f[1],f[2]))


def vol_terms(j, bulk, mu, zeta):
    """Exact analytic g' and g'' for the calibrated log plus quartic law."""
    lam = bulk - 2*mu/3
    prime = -mu/j + lam*(j-1) + 4*zeta*mu*(j-1)**3
    double = mu/(j*j) + lam + 12*zeta*mu*(j-1)**2
    return prime, double


def parts(f, bulk, mu):
    c = cofactors(f)
    j = dot(f[0], c[0])
    if j <= 0 or bulk <= 0 or mu <= 0:
        raise ValueError("F must preserve orientation and moduli must be positive")
    strain = scale(R(1,2), minus(product(transpose(f),f), IDENTITY))
    lam = bulk - 2*mu/3
    s = add(scale(2*mu, strain), scale(lam*trace(strain), IDENTITY))
    return j, c, s


def cofactor_tangent(f, h):
    # Differentiating the two columns/rows of each signed minor needs no inverse.
    return tuple(tuple(left+right for left,right in zip(cross(h[j],f[k]),
                                                        cross(f[j],h[k]), strict=True))
                 for j,k in ((1,2),(2,0),(0,1)))


def piola(f, bulk, mu, eta=0, zeta=0):
    """Nominal stress of (1-eta) W_add,zeta + eta W_old."""
    f, bulk, mu = mat(f), rational(bulk), rational(mu)
    eta, zeta = rational(eta), rational(zeta)
    if not (0 <= eta <= 1 and zeta >= 0):
        raise ValueError("expected 0 <= eta <= 1 and zeta >= 0")
    j, c, s = parts(f, bulk, mu)
    prime, _ = vol_terms(j, bulk, mu, zeta)
    p_add = add(scale(mu,f), scale(prime,c))
    return add(scale(1-eta,p_add), scale(eta,product(f,s)))


def nominal_tangent(f, h, bulk, mu, eta=0, zeta=0):
    """Differentiate nominal stress along an arbitrary incremental gradient H."""
    f, h, bulk, mu = mat(f), mat(h), rational(bulk), rational(mu)
    eta, zeta = rational(eta), rational(zeta)
    if not (0 <= eta <= 1 and zeta >= 0):
        raise ValueError("expected 0 <= eta <= 1 and zeta >= 0")
    j, c, s = parts(f, bulk, mu)
    prime, double = vol_terms(j,bulk,mu,zeta)
    dc = cofactor_tangent(f,h)
    p1 = add(scale(mu,h), add(scale(double*inner(c,h),c), scale(prime,dc)))
    fth = product(transpose(f),h)
    ds = add(scale(mu,add(fth,transpose(fth))),scale((bulk-2*mu/3)*trace(fth),IDENTITY))
    p2 = add(product(h,s),product(f,ds))
    return add(scale(1-eta,p1),scale(eta,p2))


def material_symbol(f, xi, bulk, mu, eta=0, zeta=0):
    """Return Q_R, built column by column as (DP[e_i tensor xi])xi."""
    xi = vec(xi)
    return transpose(tuple(mv(nominal_tangent(f,outer(e,xi),bulk,mu,eta,zeta),xi)
                           for e in AXES))


def spatial_symbol(f, k, bulk, mu, eta=0, zeta=0):
    """Return Q_E for the given (not necessarily unit) current covector."""
    f = mat(f)
    xi = mv(transpose(f),vec(k))
    return scale(1/det(f),material_symbol(f,xi,bulk,mu,eta,zeta))


def domain_residual_squared(f, bulk, mu, eta=0, zeta=0):
    """Squared 9-by-9 Frobenius distance of the adjusted tangent from rest."""
    f, bulk, mu = mat(f), rational(bulk), rational(mu)
    result = R(0)
    for e in AXES:
        for d in AXES:
            h = outer(e,d)
            adjusted = add(nominal_tangent(f,h,bulk,mu,eta,zeta),
                           scale(mu,cofactor_tangent(f,h)))
            rest = add(scale(mu,h),scale((bulk+mu/3)*trace(h),IDENTITY))
            diff = minus(adjusted,rest)
            result += inner(diff,diff)
    return result


def diagonal(a,b,c):
    return mat(((a,0,0),(0,b,0),(0,0,c)))


def controls():
    bulk = mu = rho = R(1)
    delta = min(mu,bulk+mu/3)/4
    eps = R(1,256)
    eye = IDENTITY
    ext = diagonal(1+eps,1,1)
    comp = diagonal(1-eps,1,1)
    shear = add(eye,scale(eps,outer(AXES[0],AXES[1])))
    unequal = diagonal(1+eps,1-eps,1)
    states = (eye,ext,comp,shear,unequal)
    variants = ((0,0),(1,0),(0,1))
    residuals = [domain_residual_squared(f,bulk,mu,eta,zeta)
                 for f in states for eta,zeta in variants]
    assert max(residuals) < delta**2
    assert all(vol_terms(det(f),bulk,mu,0)[1] > (bulk+mu/3)/2 for f in states)
    # Whole straight paths to the five displayed states. All constants are
    # upward rational bounds; sqrt(3) < 7/4 and the two matrix defects < 3 eps/2.
    e = 3*eps/2
    rt3 = R(7,4)
    old_bound = ((2+rt3/3)*(e+e*e/2) + (2*rt3+e)*e/3 + 2*(2+e)*e + 2*e)
    g2_defect = 1/(1-eps)**2 - 1 + 12*eps**2
    g1_defect = eps/(1-eps) + eps/3 + 4*eps**3
    updated_bound = (R(21,10)*eps*(rt3+e)**2 + (bulk+mu/3)*(2*rt3+e)*e
                     + R(27,10)*eps*(rt3+e))
    assert g1_defect < R(135,100)*eps and g2_defect < R(21,10)*eps
    assert old_bound < 15*eps and updated_bound < 19*eps and 57*eps < delta
    assert bulk+mu/3-g2_defect > (bulk+mu/3)/2
    print("common open set: five gradients x three endpoint laws; max squared defect",
          max(residuals), "<", delta**2)
    for eta in [0,R(1,1024),1]:
        assert piola(eye,bulk,mu,eta)==ZERO
        for e in AXES:
            for d in AXES:
                h = outer(e,d)
                want = add(scale(mu,add(h,transpose(h))),
                           scale((bulk-2*mu/3)*trace(h),eye))
                assert nominal_tangent(eye,h,bulk,mu,eta)==want
    print("rest: stress and complete arbitrary-increment tangent checked by basis")
    for f in (ext,comp):
        ell = f[0][0]
        strain = ell**2-1
        lam = bulk-2*mu/3
        gp,_ = vol_terms(ell,bulk,mu,0)
        assert piola(f,bulk,mu,1)==diagonal(ell*(lam+2*mu)*strain/2,lam*strain/2,lam*strain/2)
        assert piola(f,bulk,mu,0)==diagonal(mu*ell+gp,mu+ell*gp,mu+ell*gp)
        for eta in (0,R(1,1024),1):
            q = material_symbol(f,AXES[1],bulk,mu,eta)
            assert q==diagonal(q[0][0],q[1][1],q[2][2])
            diff = (q[0][0]-q[2][2])/rho
            assert diff==eta*mu*strain/rho
            print("axial stretch",ell,"mixture",eta,"signed squared-speed difference",diff)
    n = vec((R(3,5),R(4,5),0))
    proj = minus(eye,outer(n,n))
    for f in states:
        j = det(f)
        c = cofactors(f)
        for normal in (n,vec((R(2,3),R(-1,3),R(2,3)))):
            xi = mv(transpose(f),normal)
            u = mv(scale(1/j,c),xi)
            assert u==normal
            assert dot(normal,normal)==1
            plane = minus(eye,outer(normal,normal))
            assert trace(plane)==2 and product(plane,plane)==plane
            for zeta in (0,1):
                _,gpp=vol_terms(j,bulk,mu,zeta)
                q = material_symbol(f,xi,bulk,mu,0,zeta)
                qs = spatial_symbol(f,normal,bulk,mu,0,zeta)
                qt = mu*dot(xi,xi)
                assert q==add(scale(qt,eye),scale(j*j*gpp,outer(u,u)))
                assert scale(j,qs)==q and product(qs,plane)==scale(qt/j,plane)
                assert mv(qs,normal)==tuple((qt/j+j*gpp)*v for v in normal)
                assert scale(1/(rho/j),qs)==scale(1/rho,q)
                assert det(minus(q,scale(qt,eye)))==0
            q0 = spatial_symbol(f,normal,bulk,mu)
            q1 = spatial_symbol(f,normal,bulk,mu,0,1)
            assert minus(q1,q0)==scale(12*j*mu*(j-1)**2,outer(normal,normal))
            old = material_symbol(f,xi,bulk,mu,1)
            _,_,s = parts(f,bulk,mu)
            b = product(f,transpose(f))
            fx = mv(f,xi)
            target = add(scale(dot(xi,mv(s,xi)),eye),
                         add(scale(mu*dot(xi,xi),b),scale(bulk+mu/3,outer(fx,fx))))
            assert old==target
    f = ext
    longitudinal_change = 12*mu*det(f)**2*(det(f)-1)**2/rho
    assert longitudinal_change>0
    print("volume variation, same extension: longitudinal squared-speed change",longitudinal_change)
    f = shear
    v = vec((R(1,8),R(-1,7),R(1,9)))
    k = n
    xi = mv(transpose(f),k)
    assert mv(proj,k)==(0,0,0)
    for p in (AXES[2],vec((R(-4,5),R(3,5),0)),n):
        assert inner(cofactors(f),outer(p,xi)) == det(f)*dot(p,k)
        for offset in (R(-2,7), R(3,8)):
            linear_increment = scale(offset,outer(p,xi))
            assert det(add(f,linear_increment)) == det(f)*(1+offset*dot(p,k))
    # Evaluate both dispersion polynomials at an arbitrary nonsingular trial frequency.
    omega = R(7,5)
    freq_material = omega-dot(v,k)
    b = product(f,transpose(f))
    material = -freq_material**2 + mu*dot(xi,xi)/rho
    current = -(omega-dot(v,k))**2 + mu*dot(k,mv(b,k))/rho
    assert material==current and current!= -omega**2 + mu*dot(k,mv(b,k))/rho
    assert vol_terms(R(2),R(1,3),mu,0)[1]==-R(1,12)
    assert material_symbol(diagonal(R(1,2),R(1,2),R(1,2)),AXES[1],bulk,mu,1)[0][0]==-R(7,8)
    print("oblique sheared front: material spatial norm squared",dot(xi,xi),
          "advection",dot(v,k),"common characteristic residual",current)
    print("all exact controls passed; adverse large-strain and missing-advection controls distinguished")


if __name__ == "__main__":
    controls()
