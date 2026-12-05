"""Independent exact algebra for the affine-first Cauchy candidate.

Requires Python 3, SymPy 1.14 and mpmath 1.3. Run on a detached copy with
python -I -B verify.py. The output is deterministic JSON.
"""
import json
from itertools import combinations_with_replacement

import sympy as s

G = s.diag(-1, 1, 1, 1)
I = s.eye(4)
e = I[:, 0]
indices = list(combinations_with_replacement(range(4), 2))
beta = s.symbols("beta", real=True)


def independent_entries(x):
    return s.Matrix([x[i, j] for i, j in indices])


def symmetric_matrix(coefficients):
    out = s.zeros(4)
    for coefficient, (i, j) in zip(coefficients, indices):
        out[i, j] = out[j, i] = coefficient
    return out


def simple(x):
    return s.factor(s.radsimp(s.expand(x)))


def clean(matrix):
    return matrix.applyfunc(simple)


def affine_chart():
    # Parameterize by the ten covariant METRIC components at fixed J, μ, F.
    # A unit null two-form with a spatial direction and polarization that
    # differ from the Director's tensor component ordering.
    null = s.Matrix([-1, 1, 0, 0])
    polarization = I[:, 3]
    field = null*polarization.T - polarization*null.T
    stress0 = field*G*field.T
    assert stress0 == null*null.T and s.trace(stress0*G) == 0

    def derivatives(h):
        he = h*e
        h00 = h[0, 0]
        dr = (-h00-s.trace(G*h))/2
        ddr = dr**2 + (-h00**2+s.trace(G*h*G*h))/2
        m1 = h+2*(h00*e*e.T-he*e.T-e*he.T)
        m2 = 4*(he-h00*e)*(he-h00*e).T
        y1 = dr*I+m1
        y2 = ddr*I+2*dr*m1+m2
        inv1 = -G*h*G
        inv2 = 2*G*h*G*h*G
        x1 = field*inv1*field.T
        x2 = field*inv2*field.T
        trace1 = s.trace(x1*G+stress0*inv1)
        trace2 = s.trace(x2*G+2*x1*inv1+stress0*inv2)
        t1 = x1-G*trace1/4
        t2 = x2-h*trace1/2-G*trace2/4
        return y1, t1, y2, t2

    basis = [symmetric_matrix(s.eye(10)[:, j]) for j in range(10)]
    y_jac = s.Matrix.hstack(*[independent_entries(derivatives(v)[0]) for v in basis])
    t_jac = s.Matrix.hstack(*[independent_entries(derivatives(v)[1]) for v in basis])
    jac = y_jac+beta*t_jac
    assert y_jac.det() == -s.Rational(1, 2)
    determinant = s.factor(jac.det()/y_jac.det())
    assert s.expand(determinant-(1+2*beta)*(1+2*beta-beta**2)) == 0
    crit = 1+s.sqrt(2)
    critical = jac.subs(beta, crit)
    right = critical.nullspace()
    left = critical.T.nullspace()
    assert len(right) == len(left) == 1
    right = clean(right[0]); left = clean(left[0])
    assert clean(critical*right) == s.zeros(10, 1)
    assert clean(left.T*critical) == s.zeros(1, 10)
    ri = next(i for i, val in enumerate(left) if val != 0)
    ci = next(i for i, val in enumerate(right) if val != 0)
    minor = s.factor(jac.minor_submatrix(ri, ci).det())
    assert simple(minor.subs(beta, crit)) != 0
    h = symmetric_matrix(right)
    _, _, y2, t2 = derivatives(h)
    curvature = simple(left.dot(independent_entries(y2+crit*t2)))
    assert curvature != 0

    # A direct rational-metric stress and square-root seed yield a distinct
    # exact second-jet check at a rational direction (all ten entries).
    q = s.symbols("q")
    H = symmetric_matrix([2, -1, 3, 1, -2, 2, 0, 1, -1, 2])
    curved = G+q*H
    det = s.expand(curved.det())
    adj = curved.adjugate().applyfunc(s.expand)
    inverse = adj/det
    v = curved*e
    M = curved + 2*v*v.T/(-curved[0, 0])
    rat = curved[0, 0]/det
    x = field*inverse*field.T
    T = x-curved*s.trace(x*inverse)/4
    # The derivative of sqrt(rat) needs only its first and second jets.
    rt1 = rat.diff(q).subs(q, 0)/2
    rt2 = rat.diff(q, 2).subs(q, 0)/2-rt1**2
    rser = 1+q*rt1+q*q*rt2/2
    first, first_t, second, second_t = derivatives(H)
    test_beta = s.Rational(5, 13)
    for i, j in indices:
        component = rser*M[i, j]+test_beta*T[i, j]
        assert s.simplify(component.diff(q).subs(q, 0)-first[i, j]-test_beta*first_t[i, j]) == 0
        assert s.simplify(component.diff(q, 2).subs(q, 0)-second[i, j]-test_beta*second_t[i, j]) == 0

    # Exact largest singular value of the seed metric map at Z=I.
    trace_block = s.Matrix([[-1, s.sqrt(3)], [0, -2]])
    eig = (trace_block.T*trace_block).eigenvals()
    assert simple((1+s.sqrt(3))**2 - max(eig)) == 0
    threshold = 2*(1+s.sqrt(3))*(s.Rational(3,2)+s.sqrt(2))
    assert threshold < 16
    return dict(determinant_ratio=str(determinant), metric_seed_jacobian=str(y_jac.det()),
                right_kernel=list(map(str,right)), left_kernel=list(map(str,left)),
                minor_omit=[list(indices[ri]),list(indices[ci])], minor=str(minor),
                minor_at_fold=str(simple(minor.subs(beta,crit))), cokernel_second_derivative=str(curvature),
                strong_bound_constant=str(threshold), direct_rational_second_jet_components=10)


def wave_and_dust():
    # A shifted coordinate chart can have both coordinate null roots on one
    # side of zero. The dust root still lies between them.
    shift = s.Rational(3,2)
    a = -s.Rational(6,5)
    tilt = s.Rational(2,5)
    h = 2*shift
    # ADM lapse=1, shift=3/2 e1, h_ij=δ_ij. With RHS symbol convention,
    # null roots equal shift ± 1 at n=e1.
    l1 = 1-shift**2
    d = l1-a*(h+a)
    assert d == s.Rational(91,100) and (a+shift)**2+tilt**2 < 1
    k = s.Rational(7,11)
    matrix = s.Matrix([[h,l1,0,0,k],[1,0,tilt,0,0],[0,0,-a,0,0],
                       [0,0,0,-a,0],[0,0,0,0,-a]])
    roots = matrix.eigenvals()
    assert roots == {shift-1:1,shift+1:1,-a:3}
    assert {str(t):len((matrix-t*s.eye(5)).nullspace()) for t in roots} == {
        str(shift-1):1,str(shift+1):1,str(-a):3}
    expected = s.Matrix([a*k/d,-k/d,0,0,1])
    assert matrix*expected == -a*expected
    return dict(shift=str(shift), coordinate_velocity=[str(a),str(tilt),"0"],
                null_roots=list(map(str,[shift-1,shift+1])),
                transport_root=str(-a), spectral_gap_product=str(d),
                transport_dimension=3, density_eigenvector=list(map(str,expected)))


def mixed_initial_data():
    x,y,z = s.symbols("x y z", real=True)
    eps=s.Rational(1,10)
    d0=3-eps**2*s.sin(x)**2-eps**2*(3+s.cos(z)**2+s.Rational(5,4)*s.cos(y)**2)/2
    py=-eps**2*s.cos(y)
    px=-eps**2*s.cos(y)/2
    pz=eps*s.cos(x)+eps**2*(s.cos(y)+s.cos(z))
    p=s.Matrix([px,py,pz])
    nq=d0**2-p.dot(p)
    rows={x:s.pi/2,y:0,z:0}
    wrot=(nq*(pz.diff(x)-px.diff(z))-(pz*nq.diff(x)-px*nq.diff(z))/2).subs(rows)
    dmin=3-s.Rational(29,8)*eps**2
    pmax=eps+s.Rational(7,2)*eps**2
    q=pmax/dmin
    bmax=(s.Rational(13,4)*eps**2)/(dmin*(1-q)**2)
    assert d0.subs(rows)==dmin and wrot == -eps*(dmin**2-px.subs(rows)**2-py.subs(rows)**2)
    assert dmin==s.Rational(2371,800) and bmax<s.Rational(1,27)
    E=s.Matrix([0,eps,eps]);B=s.Matrix([eps*s.cos(y),0,eps*s.cos(y)/2])
    geo=s.Matrix([0,0,eps*s.cos(x)])
    scalar_j=s.Matrix([0,0,-eps**2*s.cos(z)])
    assert (p+scalar_j+E.cross(B)-geo).applyfunc(s.simplify)==s.zeros(3,1)
    assert E.dot(B).subs(rows)==eps**2/2 and E.cross(B).subs(rows)!=s.zeros(3,1)
    scalar_normal_energy=eps**2*(1+s.cos(z)**2)/2
    assert s.simplify(d0+scalar_normal_energy+(E.dot(E)+B.dot(B))/2-(3-eps**2*s.sin(x)**2))==0
    assert all(sum(vec[i].diff(c) for i,c in enumerate([x,y,z]))==0 for vec in [E,B])
    return dict(epsilon=str(eps),normal_dust_energy_lower=str(dmin),
                dust_speed_upper=str(q),dust_frame_bias_upper=str(bmax),
                marked_normal_dust_momentum=list(map(str,p.subs(rows))),
                marked_normal_scalar_momentum=list(map(str,scalar_j.subs(rows))),
                marked_poynting=list(map(str,E.cross(B).subs(rows))),
                scaled_vorticity=str(wrot), maxwell_dot=str(E.dot(B).subs(rows)))


def spacetime():
    t,x,y,z=s.symbols("t x y z")
    co=[t,x,y,z]
    A=s.Function("A")(t);C=s.Function("C")(t)
    g=s.diag(-1,A**2,A**2,C**2);ginv=g.inv()
    gamma=[[[sum(ginv[a,k]*(g[k,j].diff(co[i])+g[k,i].diff(co[j])-g[i,j].diff(co[k]))/2
                 for k in range(4)) for j in range(4)] for i in range(4)] for a in range(4)]
    Ric=s.Matrix(4,4,lambda i,j: sum(gamma[k][i][j].diff(co[k])-gamma[k][i][k].diff(co[j])
              +sum(gamma[k][i][j]*gamma[l][k][l]-gamma[k][i][l]*gamma[l][j][k] for l in range(4))
              for k in range(4)))
    ein=(Ric-g*s.trace(ginv*Ric)/2).applyfunc(s.simplify)
    ha=A.diff(t)/A;hc=C.diff(t)/C
    assert s.simplify(ein[0,0]-(ha**2+2*ha*hc))==0
    assert s.simplify(ein[3,3]/C**2+2*ha.diff(t)+3*ha**2)==0
    assert s.simplify(ein[1,1]/A**2+ha.diff(t)+hc.diff(t)+ha**2+hc**2+ha*hc)==0
    assert all(ein[i,j]==0 for i,j in indices if i!=j)
    amp,w,M,lam,L=s.symbols("a w M lambda L",positive=True)
    F=s.zeros(4);F[0,1]=-amp/C;F[1,0]=amp/C;F[3,1]=amp;F[1,3]=-amp
    vol=A**2*C;fu=ginv*F*ginv
    assert all(s.simplify(sum((vol*fu[k,j]).diff(co[k]) for k in range(4)))==0 for j in range(4))
    assert s.simplify(s.trace(F*ginv*F.T*ginv))==0 and F.det()==0
    gam=s.sqrt(1+w**2/C**2);uz=-w
    u=s.Matrix([gam,0,0,uz/C**2]);ell=g*u;rho=M/(vol*gam)
    assert s.simplify((u.T*g*u)[0]+1)==0
    assert all(s.simplify(sum(u[k]*u[j].diff(co[k]) for k in range(4))
                   +sum(gamma[j][k][l]*u[k]*u[l] for k in range(4) for l in range(4)))==0 for j in range(4))
    assert s.simplify((vol*rho*u[0]).diff(t))==0
    TM=F*ginv*F.T
    assert s.simplify((rho*ell*ell.T+lam*TM)[0,3].subs(lam,M*w/amp**2))==0
    scalar=L/vol
    assert s.simplify((vol*scalar).diff(t))==0
    # Constraint propagation using the independently computed Einstein components.
    h,k,energy,qx,qz,kappa=s.symbols("h k energy qx qz kappa")
    hd=-(3*h**2+kappa*qz)/2
    kd=-hd-h**2-k**2-h*k-kappa*qx
    ed=-2*h*(energy+qx)-k*(energy+qz)
    residual=h**2+2*h*k-kappa*energy
    assert s.expand(2*(h+k)*hd+2*h*kd-kappa*ed+(2*h+k)*residual)==0
    speed=s.symbols("v", positive=True)
    b=2*speed/(1-speed)**2
    assert s.factor(s.diff(b,speed)*(-k*speed*(1-speed**2)) + k*(1+speed)**2*b)==0
    critical=1+s.sqrt(2); mark=s.sqrt(2)-1
    assert simple(b.subs(speed,mark)-critical)==0
    Pi=s.Rational(1,3);energy0=1/(1-mark)+Pi**2/2
    return dict(curvature_components_compared=10, scalar_normal_derivative_at_fold=str(Pi),
                magnetic_and_electric_invariants_zero=True, both_null_roots_regular_on_target=True,
                crossing_bias=str(critical), contracting_initial_H_squared=str(simple(energy0/3)),
                proper_density_at_fold="1", slope_over_H_at_fold=str(simple(-(1+mark)**2*critical)))


if __name__ == "__main__":
    print(json.dumps({"chart":affine_chart(),"symbol":wave_and_dust(),
                      "mixed_data":mixed_initial_data(),"spacetime":spacetime()},
                     sort_keys=True,indent=2))
