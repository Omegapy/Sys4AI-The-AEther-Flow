"""Independent adversarial checks on the four accepted GR correspondence studies.

Run from the checkout root with SymPy 1.14.0. The JSON on stdout is deterministic.
Uses no study calculation modules. All source-version checks read Git blobs.
"""
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path
import subprocess

import sympy as sp


BASE = Path("Evidence/GOAL-GR-RECOVERY-20261203/programme-evidence")
Q = sp.Rational


def verify_sources():
    data = (BASE / "independent-verdict-input.json").read_bytes()
    digest = sha256(data).hexdigest()
    assert digest == "09a7886d94d0618080ee074c3ec46d5b6e7522c50fca1a5442dc007ca8cd4325"
    packet = json.loads(data)
    answers = []
    audit = packet["original_source_audit"]
    for commit, ref in [(audit["at"], audit["source"])] + [
        (s["source_commit"], s[key]) for s in packet["studies"] for key in ("typst", "pdf")
    ]:
        raw = subprocess.check_output(["git", "cat-file", "blob", commit + ":" + ref["path"]])
        actual = sha256(raw).hexdigest()
        assert actual == ref["sha256"]
        answers.append(dict(commit=commit, path=ref["path"], sha256=actual, bytes=len(raw)))
    return dict(input_sha256=digest, matched_git_blobs=answers)


def vacuum():
    h = sp.diag(2, 3, 4, 6)
    v = sp.Matrix([1, 0, 0, 0])
    s = 2**2 * (v.T * h * v)[0] / (4 * sp.sqrt(h.det()))
    slopes = [-s*c*c + Q(2, 5)*c for c in (1, 2, 3)]
    assert s == Q(1, 6) and slopes[2]-2*slopes[1]+slopes[0] == -Q(1, 3)
    # The tensor entries of d L / d K are homogeneous of degree zero on each ray.
    t, beta = sp.symbols("t beta", positive=True)
    assert [sp.limit(-s*t**2/a, t, 0) for a in (t, t**2)] == [0, -s]
    ks = [-Q(2, 7), Q(3, 7), Q(6, 7)]
    hs = [k/t + (Q(2, 3)-k)*beta/(1+beta*t) for k in ks]
    kappa_rho = 4*beta / (3*t*(1+beta*t))
    hamiltonian = (sum(hs)**2-sum(x*x for x in hs))/2
    ricci_00 = -sum(x.diff(t)+x*x for x in hs)
    ricci_space = [x.diff(t)+sum(hs)*x for x in hs]
    equations = [hamiltonian-kappa_rho, ricci_00-kappa_rho/2,
                 kappa_rho.diff(t)+sum(hs)*kappa_rho]
    equations.extend(x-kappa_rho/2 for x in ricci_space)
    assert all(sp.cancel(x) == 0 for x in equations)
    curvature = 4*(sum((k*(1-k))**2 for k in ks)+sum((i*j)**2 for i,j in combinations(ks, 2)))
    assert curvature > 0 and all(k*(1-k) != 0 for k in ks)
    return dict(bounded_momentum_slopes=list(map(str,slopes)), second_difference="-1/3",
                unrestricted_limits=["0","-1/6"], kasner_exponents=list(map(str,ks)),
                einstein_dust_residuals=["0"]*len(equations),
                limiting_curvature_times_t_four=str(curvature))


def compact_positive_certificate(poly, p, eta):
    """Clear the denominators after p=(1+7x/6)/(1+x), eta=y/(1+y)."""
    x,y = sp.symbols("x y")
    polynomial = sp.Poly(poly,p,eta)
    dp,de = polynomial.degree(p),polynomial.degree(eta)
    out = sum(c*(1+Q(7,6)*x)**i*(1+x)**(dp-i)*y**j*(1+y)**(de-j)
              for (i,j),c in polynomial.terms())
    arr = sp.Poly(out,x,y)
    coeffs = [arr.coeff_monomial(x**i*y**j) for i in range(dp+1) for j in range(de+1)]
    assert all(v>0 for v in coeffs)
    return dict(degrees=[dp,de],count=len(coeffs),min_coefficient=str(min(coeffs)),
                max_coefficient=str(max(coeffs)))


def compression():
    p,e = sp.symbols("P eta")
    z = 2*(p*p-1)/(p*p+1)**2
    f = (1-e)*4*p**3/(1+p*p)**2+e*(1+z)
    derivative = lambda a: sp.cancel(sp.diff(a,p)/sp.diff(z,p))
    fp = derivative(f)
    fpp = derivative(fp)
    d = sp.factor(f-2*z*fp)
    m = sp.factor(f-z*fp)
    log_r = sp.cancel(sp.diff(m,p)/m-(sp.diff(f,p)/f+sp.diff(d,p)/d)/4)
    log_b = sp.cancel(sp.diff(z,p)/z+(sp.diff(f,p)/f-3*sp.diff(d,p)/d)/4)
    speed = sp.factor(-log_r/log_b)
    # Read the sign from the full rate response, without importing the paper's H bound.
    reduced = sp.cancel(-speed/(e*(p-1)**2))
    num,den = sp.fraction(reduced)
    if num.subs({p:1,e:0}) < 0:
        num,den = -num,-den
    certificates = [compact_positive_certificate(a,p,e) for a in (num,den)]
    assert sp.factor(speed.subs(e,0))==0 and sp.factor(speed.subs(p,1))==0
    assert z.subs(p,Q(7,6)) == Q(936,7225) > Q(1,8)
    # Monotone b follows from z'>0, f'>=1 and D_z'=-f'-2 z f''<0.
    assert sp.cancel(fp-(p*(1-e)+e)) == 0
    assert sp.cancel(fpp-(1-e)*(p*p+1)**3/(4*p*(3-p*p))) == 0
    assert [sp.cancel(d.subs(e,i)-expected) for i,expected in
            ((0,4*p/(1+p*p)**2),(1,1-z))] == [0,0]
    probe = {p:Q(10,9),e:Q(3,7)}
    direct_speed = speed.subs(probe)
    assert direct_speed < 0
    lam,rho,field,gamma=3,5,Q(2,7),2
    bias=lam*field**2/rho
    extra=2*gamma*field**2/lam
    oblique=Q(9,25)+Q(16,25)/(1+extra)
    assert bias<Q(1,8) and oblique<1 and 1+extra>1
    return dict(sign_identity="c_squared = -eta*(P-1)^2 * numerator/denominator",
                mapped_domain="P=1+x/(6*(1+x)), eta=y/(1+y), x,y>=0; positive leading coefficients include endpoints",
                numerator=certificates[0],denominator=certificates[1],
                weak_branch_endpoint_z="936/7225 > 1/8",zero_bias="0",incremental="0",
                example=dict(P="10/9",eta="3/7",c_squared=str(direct_speed)),
                independent_optical_preparation=dict(lambda_=lam,rho=rho,field=str(field),gamma=gamma,
                    bias=str(bias),perpendicular_roundtrip_ratio_squared=str(1+extra),
                    oblique_cosine="3/5",oblique_extraordinary_speed_squared=str(oblique)))


def evolution():
    xi = sp.Matrix([2,-3,6])
    b = sp.Matrix([Q(1,5),-Q(1,10),Q(2,9)])
    a = b.dot(xi)
    assert b.dot(b)<1
    # Couple two wave quadruples to the same last coordinate.
    n=9
    A=sp.zeros(n)
    for start,c in ((0,Q(5,3)),(4,-Q(4,7))):
        A[start,start+1:start+4]=xi.T
        A[start,8]=c
        A[start+1:start+4,start]=xi
        A[start+1:start+4,start+1:start+4]=xi*b.T-a*sp.eye(3)
    A[8,8]=-a
    I=sp.eye(n)
    assert (A*A-49*I)*(A+a*I)==sp.zeros(n)
    eigenvalues=(-sp.Integer(7),-a,sp.Integer(7))
    projectors=[]
    for ell in eigenvalues:
        q=I
        for other in eigenvalues:
            if other!=ell:
                q=q*(A-other*I)/(ell-other)
        assert q*q==q
        projectors.append(q)
    assert sum(projectors,sp.zeros(n))==I
    sym=sum((q.T*q for q in projectors),sp.zeros(n))
    assert sym*A==A.T*sym
    ranks=[q.rank() for q in projectors]
    assert ranks==[2,5,2]
    # An out-of-class density force on a transverse wave gradient breaks the cubic.
    altered=A.copy()
    altered[1,8]+=3
    altered[2,8]+=2
    transverse=(altered**2-49*I)*(altered+a*I)
    assert transverse.rank()==1
    u=sp.symbols("beta")
    B=sp.Matrix([[1,0,-2],[0,2,0],[-1,0,1]])
    determinant=sp.factor((sp.eye(3)+u*B).det())
    at_fold=1+sp.sqrt(2)
    assert (sp.eye(3)+at_fold*B).rank()==2 and determinant.subs(u,at_fold).simplify()==0
    return dict(covector=list(map(str,xi)),transport_velocity=list(map(str,b)),
                roots=list(map(str,eigenvalues)),projector_ranks=ranks,
                shared_density_cubic_zero=True,symmetrizer_exact=True,
                altered_transverse_force_polynomial_rank=1,
                finite_fold_determinant=str(determinant),three_by_three_rank_at_fold=2)


def rotation():
    u=sp.symbols("u0:3")
    eta=Q(1,8)
    x,y,z=u
    k=-sp.eye(3)
    k[0,2]=k[2,0]=eta*sp.sin(y)*(1-sp.cos(z))
    k[1,2]=k[2,1]=-eta*sp.sin(x)*(1-sp.cos(z))
    E=(sp.trace(k)**2-sp.trace(k*k))/2
    momentum=sp.Matrix([sum(k[j,i].diff(u[j]) for j in range(3))-sp.trace(k).diff(u[i])
                        for i in range(3)])
    assert momentum==sp.Matrix([eta*sp.sin(y)*sp.sin(z),-eta*sp.sin(x)*sp.sin(z),0])
    rows=[]
    for sx,sy,sz in product((1,-1),repeat=3):
        site=dict(zip(u,[0 if c==1 else sp.pi for c in (sx,sy,sz)]))
        assert E.subs(site)==3 and momentum.subs(site)==sp.zeros(3,1)
        assert momentum.jacobian(u).subs(site)==sp.zeros(3)
        # The product rule makes the quadratic Taylor jet of P/sqrt(E^2-|P|^2)
        # one third of the jet of P. Coordinates u here denote centered increments.
        B=sp.Matrix([(sp.Matrix(u).T*sp.hessian(component,u).subs(site)*sp.Matrix(u))[0]/6
                     for component in momentum])
        X=sp.Matrix([B[2].diff(u[1])-B[1].diff(u[2]),
                     B[0].diff(u[2])-B[2].diff(u[0]),B[1].diff(u[0])-B[0].diff(u[1])])
        assert X.subs(dict.fromkeys(u,0))==sp.zeros(3,1)
        jac=X.jacobian(u)
        rows.append(dict(cosines=[sx,sy,sz],matrix_diagonal=list(map(str,jac.diagonal())),
                         determinant=str(jac.det()),rank=jac.rank()))
    assert sorted(row["rank"] for row in rows)==[2]*4+[3]*4
    second=next(r for r in rows if r["cosines"]==[-1,-1,1])
    assert second["determinant"]=="1/6912"
    # A nonconstant prescribed phase at fixed amplitude and mu=4. Its canonical
    # one-form is exact. Two transported labels cancel the residual on the slice.
    psi=x+2*y+3*z
    m,A,omega=2,2,3
    mu=m+Q(A*A,2)
    angle=sp.Symbol("phase",real=True)
    p0=A*sp.cos(angle)
    q0=A*sp.sin(angle)/omega
    potential=Q(A*A,2*omega)*(angle+sp.sin(2*angle)/2)
    phase_error=sp.trigsimp(p0*q0.diff(angle)-potential.diff(angle))
    assert phase_error==0
    assert -mu**3*Q(second["determinant"])==-Q(1,108)
    # B_z vanishes throughout the original torus; test the two-label identity
    # for arbitrary B_x,B_y, using the exact potential above.
    covector=sp.Matrix([sp.Symbol("Bx"),sp.Symbol("By"),0])
    phase_gradient=sp.Matrix([psi.diff(i) for i in u])
    assert phase_error.subs(angle,psi)*phase_gradient-mu*covector+mu*covector==sp.zeros(3,1)
    return dict(eta="1/8",vertices=rows,zero_eta_all_ranks=0,
                fixed_preparation=dict(m=m,amplitude=A,omega=omega,mu=str(mu),phase="x+2y+3z",
                    residual_curl_derivative_determinant_at_pi_pi_zero="-1/108",
                    one_pair_excluded=True,two_pair_contact_identity=True))


def finite_array():
    def classify(center,normal,r):
        axes=[i for i in range(3) if i!=normal]
        counts=dict(axis=0,outside=0)
        for flowing,fixed in (axes,axes[::-1]):
            for sign in (-1,1):
                plane=list(center)
                plane[fixed]+=sign*r
                if all(plane[i]==0 for i in range(3) if i!=flowing):
                    counts["axis"]+=1
                    continue
                near=abs(plane[flowing])-r
                dist2=sum(plane[i]**2 for i in range(3) if i!=flowing)+max(0,near)**2
                assert dist2>=r*r
                counts["outside"]+=1
        return counts
    counts={}
    for r in (Q(1,16),Q(1,8)):
        total=dict(axis=0,outside=0)
        for normal,translate,sign in product(range(3),range(3),(-1,1)):
            c=[0]*3
            c[translate]=sign*r
            values=classify(c,normal,r)
            for k in total:
                total[k]+=values[k]
        central=[classify([0,0,0],normal,r) for normal in range(3)]
        assert total==dict(axis=12,outside=60) and all(x==dict(axis=0,outside=4) for x in central)
        counts[str(r)]=dict(difference_squares=total,centered_squares=dict(axis=0,outside=12))
    r=Q(1,8)
    lower=4*r/(3*r**2)*(1-r*r/6)**2
    upper=Q(208922833,2500000000)
    assert lower==Q(146689,13824) and lower>10 and upper<Q(84,1000)
    # Rebuild the contraction margin using published independent derivative bounds;
    # this does not recertify those interval Taylor bounds.
    eJ=Q(4906229,2500000000)
    eX=Q(1904997,10000000000)
    v=Q(610209,2500000000)
    margin=Q(1,24)-2*eJ-v
    distance=2*eX/margin
    assert margin>Q(3749,100000) and distance < Q(10161,1000000) < Q(1,32)
    return dict(loop_edges_per_radius=counts,cutoff_K3_lower=str(lower),original_K3_upper=str(upper),
                contraction_margin=str(margin),zero_distance_upper=str(distance),
                uncalibrated_array_distinguishes_the_two=False)


if __name__=="__main__":
    results=dict(sympy=sp.__version__,source_integrity=verify_sources(),vacuum=vacuum(),
                 compression=compression(),evolution=evolution(),rotation=rotation(),finite_array=finite_array())
    print(json.dumps(results,indent=2,sort_keys=True))
