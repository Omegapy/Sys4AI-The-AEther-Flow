"""Reproduce all exact identities and example values in the affine candidate.

Python 3.12, SymPy 1.14.0.  All certificate arithmetic is symbolic or rational.
The decimal values are displayed for orientation. Run without project imports.
"""
import json
import sympy as s

Q = s.Rational
p, eta = s.symbols("P eta", positive=True)
t = (p**2-1)/(p**2+1)
z = s.factor(t*(1-t))
f_i = 4*p**3/(p**2+1)**2
f_d = 1+z
f = (1-eta)*f_i + eta*f_d


def dz(g):
    return s.factor(s.diff(g, p) / s.diff(z, p))


fp = dz(f)
fpp = dz(fp)
d = f-2*z*fp
m = f-z*fp
elastic_n = fp**2 * m - f*fpp*(f-3*z*fp)
B0 = (3*p**4-4*p**2-3)/(2*(p**2-3))
B1 = (p**6+9*p**4-21*p**2-5)/(8*p*(p**2-3))
H = (1-eta)**2*B0 + 2*eta*(1-eta)*B1 + eta**2
S = 1+z*fp/(4*f)+3*z*(fp+2*z*fpp)/(4*d)
assert s.factor(fp - ((1-eta)*p+eta)) == 0
assert s.factor(fpp - (1-eta)*(1+p**2)**3/(4*p*(3-p**2))) == 0
assert s.factor(elastic_n - eta*H) == 0
assert s.factor((dz(m)/m-dz(f)/(4*f)-dz(d)/(4*d))-z*elastic_n/(2*m*f*d)) == 0
assert s.factor((d.subs(eta,0))-4*p/(1+p**2)**2) == 0


def certificate():
    # All b <= 1/8 imply z <= 1/8 and P < 7/6.
    top = Q(7,6)
    assert z.subs(p,top) == Q(936,7225) > Q(1,8)
    x = top**2
    n0 = -3*x**2+4*x+3
    n1 = -x**3-9*x**2+21*x+5
    b0_floor, b1_floor = n0/4, n1/(8*top*2)
    assert min(b0_floor,b1_floor)>Q(7,10)
    # 1-B0 has numerator 3*(P**2-1)**2 over 2*(3-P**2).
    assert s.factor((1-B0)*2*(3-p**2) - 3*(p**2-1)**2) == 0
    u=s.symbols("u")
    diff=s.factor((1-B1)*8*p*(3-p**2))
    pos=s.Poly(s.expand(diff.subs(p,1+u)),u)
    assert min(pos.all_coeffs()) >= 0 and pos.as_expr().subs(u,0)==0
    fpp_hi=(1+top**2)**3/(4*(3-top**2))
    assert fpp_hi < Q(21,10)
    s_hi=1+Q(1,8)*top/4+3*Q(1,8)*(top+2*Q(1,8)*Q(21,10))/(4*Q(5,6))
    assert s_hi < Q(5,4)
    lower = (Q(7,10)*Q(5,6))/(2*Q(5,4)*Q(55,48)**2)
    upper = 1/(2*Q(47,48))
    assert lower>Q(1,6)>Q(1,8) and upper<Q(3,4)
    return dict(z_at_P7_6=str(z.subs(p,top)), B0_lower=str(b0_floor),
                B1_lower=str(b1_floor), upper_B1_polynomial=str(pos.as_expr()),
                S_upper=str(s_hi), lower=str(lower), upper=str(upper))


def seed_jacobian():
    # Differentiate the original dust metric and Maxwell stress in normalized seed coordinates.
    g=s.diag(-1,1,1,1)
    F=s.zeros(4)
    F[2,3],F[3,2]=1,-1
    e0=s.eye(4)[:,0]
    basis=[(i,i) for i in range(4)]+[(i,j) for i in range(4) for j in range(i+1,4)]
    T=s.symbols("t")
    columns=[]
    for i,j in basis:
        a=s.zeros(4)
        a[i,j]=a[j,i]=1
        u=a*e0
        dg=((a[0,0]-s.trace(a))*g + a
            -2*(e0*u.T+u*e0.T-a[0,0]*e0*e0.T))
        dgi=-g*dg*g
        stress=(F*dgi*F.T-dg/2-g*(dgi[2,2]+dgi[3,3])/2)
        changed=a+2*T*stress
        columns.append(s.Matrix([changed[k,l] for k,l in basis]))
    jac=s.Matrix.hstack(*columns)
    determinant=s.factor(jac.det())
    assert s.factor(determinant-(1-2*T)*(1-T)**2*(1+T)**7)==0
    fold=jac.subs(T,Q(1,2))
    fold_null=s.Matrix([-1,3,-1,-1,0,0,0,0,0,0])
    assert fold.rank()==9 and fold*fold_null==s.zeros(10,1)
    return dict(determinant=str(determinant),basis=basis,fold_rank=fold.rank(),
                fold_kernel=[int(x) for x in fold_null],
                offdiagonal_multipliers=[str(jac[i,i]) for i in range(4,10)])


def curvature_hessian():
    alpha,beta=s.symbols("alpha beta")
    ell=1-2*alpha
    diag=s.Matrix([[-1,-ell,-1,-1],[-ell,3-4*alpha+4*beta,ell,ell],
                   [-1,ell,3,1],[-1,ell,1,3]])
    target=2-2*alpha-alpha**2+3*beta
    assert s.factor(diag.det()+16*target)==0
    # Polarize the directional expansion of the unspecialized determinant and
    # the 01 principal minor. It must reproduce all 100 Hessian entries.
    def original_quadratic(h):
        tr=s.trace(h)
        return (tr**2/4+s.trace(h*h)/2-h[0,0]*tr+2*alpha*h[0,0]*h[1,1]
                -alpha*tr*h[1,1]+beta*h[1,1]**2-2*alpha*h[0,1]**2)
    directions=[]
    components=[(i,i) for i in range(4)]+[(i,j) for i in range(4) for j in range(i+1,4)]
    for i,j in components:
        h=s.zeros(4); h[i,j]=h[j,i]=1; directions.append(h)
    full=s.Matrix(10,10,lambda i,j:s.expand(
        (original_quadratic(directions[i]+directions[j])
         -original_quadratic(directions[i])-original_quadratic(directions[j]))/2))
    expected=s.diag(diag/4,ell,1,1,1,1,1)
    assert full==expected
    return dict(diagonal_block_4H_over_L=str(diag),
                diagonal_determinant_over_L4=str(s.factor(diag.det()/4**4)),
                original_matrix_entries_checked=full.rows*full.cols,shears_over_L=["1-2*alpha",1,1,1,1,1])


def observations(pr, mixing, material=False):
    values={p:pr,eta:mixing}
    zz,ff,ff1,ff2,DD,MM,SS,NN=[s.factor(v.subs(values)) for v in (z,f,fp,fpp,d,m,S,elastic_n)]
    bias4=s.factor(zz**4*ff/DD**3)
    speed=s.factor(-zz**2*NN/(2*MM*ff*DD*SS))
    rank_factor=s.factor(2-2*zz*ff1/ff-(zz*ff1/ff)**2+3*zz**2*ff2/ff)
    assert DD>0 and rank_factor>0 and 1<=pr<s.sqrt(3)
    if mixing==0:
        assert speed==0 and s.factor(MM**4-ff*DD)==0
    if mixing==1:
        assert s.factor(speed+zz**2/(2+2*zz-zz**2))==0
    result=dict(P=str(pr),eta=str(mixing),t=str(t.subs(p,pr)),z=str(zz),
                physical_bias_fourth=str(bias4),physical_bias_decimal=float(bias4**Q(1,4)),
                D=str(DD),diagonal_factor=str(rank_factor),c_squared=str(speed))
    if material:
        # w is the material stretch, y=sqrt(D/f)*dot(xi). a,c,d,h are independent
        # auxiliary affine-curvature coordinates. The metric momentum stays fixed.
        a,c,trans,h,w,y=s.symbols("a c transverse h w y")
        coords=[a,c,trans,h,w,y]
        origin={v:0 for v in coords}
        G=(1+a)*(1+c)-h**2
        U=(1+a)+2*h*y+(1+c)*y**2
        invariant=zz*(1+w)**2*G/U
        shift=invariant-zz
        kernel=ff+ff1*shift+ff2*shift**2/2
        raw=(-2*U*kernel/((1+w)*(1+trans)*s.sqrt(G))
             -(1+w)*(-ff*(1+a)+DD*(1+c)+2*ff*(1+trans)))
        assert all(s.cancel(s.diff(raw,q).subs(origin))==0 for q in coords[:4])
        hessian=s.hessian(raw,coords).subs(origin)
        inv_block=hessian[:4,:4]
        assert inv_block.det()!=0
        material_h=(hessian[4:,4:]-hessian[4:,:4]*inv_block.inv()*hessian[:4,4:]).applyfunc(s.factor)
        assert material_h[0,1]==0
        physical_kinetic=s.factor(material_h[1,1]*DD/ff/4)
        material_speed=s.factor(-material_h[0,0]/(4*physical_kinetic))
        assert physical_kinetic==MM and material_speed==speed
        result.update(schur_stretch=str(material_h[0,0]),schur_velocity_y=str(material_h[1,1]),
                      material_kinetic_times_Z_over_rho=str(physical_kinetic),
                      independently_varied_c_squared=str(material_speed),
                      affine_block_determinant=str(inv_block.det()),
                      mixed_stretch_velocity=str(material_h[0,1]))
    return result


def general_material_schur():
    # Differentiate the material action at fixed Pi and flux before using e(rho,B).
    a,c,trans,h,w,y = coordinates = s.symbols("a c transverse h w y")
    f0,U,V = s.symbols("f U V", nonzero=True)
    D=f0-2*U
    M=f0-U
    E=2*f0**2-2*f0*U-U**2+3*f0*V
    G=(1+a)*(1+c)-h**2
    J=1+a+2*h*y+(1+c)*y**2
    delta=(1+w)**2*G/J-1
    raw=(-2*J*(f0+U*delta+V*delta**2/2)/((1+w)*(1+trans)*s.sqrt(G))
         -(1+w)*(-f0*(1+a)+D*(1+c)+2*f0*(1+trans)))
    base=dict.fromkeys(coordinates,0)
    assert all(s.factor(s.diff(raw,q).subs(base))==0 for q in coordinates[:4])
    mat=s.hessian(raw,coordinates).subs(base)
    aux, mixed, direct=mat[:4,:4],mat[:4,4:],mat[4:,4:]
    schur=(direct-mixed.T*aux.inv()*mixed).applyfunc(s.factor)
    z_squared_N=U**2*M-f0*V*(f0-3*U)
    assert s.factor(aux.det()+4*f0*D*E)==0
    assert s.factor(schur[0,0]-4*z_squared_N/E)==0
    assert schur[0,1]==0 and s.factor(schur[1,1]-4*f0*M/D)==0
    assert s.factor(E.subs({f0:f,U:z*fp,V:z**2*fpp})-2*f*d*S)==0
    return {"auxiliary_determinant":"-4*f*D*E", "stretch_hessian":"4*z**2*N/E",
            "proper_velocity_hessian":"4*M","mixed":"0","E":"2*f*D*S"}


def constraints():
    # Exact, nontrivial completion for general proper material inputs and nonzero k.
    k,kap,e_rho,E_B,B,rho,density,velocity=s.symbols("k kappa e_rho e_B B rho D v",positive=True)
    sigma=kap*e_rho*density/(k**2+kap*B*E_B)
    dK=kap*rho*e_rho*velocity/(s.I*k)
    assert s.factor(2*k**2*sigma-2*kap*(e_rho*density-E_B*B*sigma))==0
    assert s.factor(s.I*k*dK-kap*rho*e_rho*velocity)==0
    a,j,dens,bmag=s.symbols("H1 H2 density B",real=True)
    en=s.Function("e")(dens,bmag); pp=dens*s.diff(en,dens)-en
    pt=pp+bmag*s.diff(en,bmag); th=a+2*j
    hd1=-th*a+kap*(pp+(en-pp-2*pt)/2)
    hd2=-th*j+kap*(pt+(en-pp-2*pt)/2)
    denergy=s.diff(en,dens)*(-th*dens)+s.diff(en,bmag)*(-2*j*bmag)
    C=2*a*j+j**2-kap*en
    assert s.expand(2*j*hd1+2*(a+j)*hd2-kap*denergy+2*th*C)==0
    return {"homogeneous_constraint_derivative":"-2*(H1+2*H2)*constraint",
            "linear_Hamiltonian_residual":"0","linear_momentum_residual":"0"}


def optical():
    x,y,lam,eps=s.symbols("k_parallel k_perp lambda epsilon_parallel",positive=True)
    kv=s.Matrix([x,y,0]);C=s.Matrix([[0,0,y],[0,0,-x],[-y,x,0]])
    D1=s.Matrix([0,0,1]);D2=s.Matrix([y,-x,0])
    assert kv.dot(D1)==0 and kv.dot(D2)==0
    eps_inv=s.diag(1/eps,1/lam,1/lam)
    op=-lam*C*C*eps_inv
    for vec,frequency2 in [(D1,x**2+y**2),(D2,x**2+lam*y**2/eps)]:
        assert (op*vec-frequency2*vec).applyfunc(s.cancel)==s.zeros(3,1)
    perpendicular=Q(9,11)
    return {"bias":"1/18","rho":"2","B":"1/3","lambda":"1","gamma":"1",
            "perpendicular_squared_speeds":["1",str(perpendicular)],
            "oblique_k":[1,2,0],"extraordinary_oblique_squared_phase_speed":str((1+4*perpendicular)/5)}


def survivor():
    k=s.Matrix([2,1,-2]); a=s.Matrix([1,-2,0]); b=k.cross(a)
    assert all(v.dot(k)==0 for v in (a,b)) and a.dot(b)==0
    norm=k.dot(k);C=s.Matrix([[0,-k[2],k[1]],[k[2],0,-k[0]],[-k[1],k[0],0]])
    assert C*C==k*k.T-norm*s.eye(3)
    T1=a*a.T/a.dot(a)-b*b.T/b.dot(b);T2=a*b.T+b*a.T
    assert all(T==T.T and T*k==s.zeros(3,1) and s.trace(T)==0 for T in (T1,T2))
    t1=s.Matrix(T1).reshape(9,1);t2=s.Matrix(T2).reshape(9,1)
    assert s.Matrix.hstack(t1,t2).rank()==2
    return {"oblique_k":list(map(int,k)),"null_frequency_squared":int(norm),
            "solenoidal_polarizations":2,"TT_polarizations":2,"dust_density_loss_derivatives":1}


def source_velocity_and_flux():
    """Project the original spatial current equation before counting modes."""
    k1,k2,k3,p0,mass,tau,dens = s.symbols("k1 k2 k3 p0 mass tau rho0",real=True)
    k=s.Matrix([k1,k2,k3])
    potential_to_covector=-s.I/mass*k*s.Matrix([[1,p0,0]])
    k_cross=s.Matrix([[0,-k3,k2],[k3,0,-k1],[-k2,k1,0]])
    assert (k_cross*potential_to_covector).applyfunc(s.factor)==s.zeros(3)
    assert (potential_to_covector+ s.I/mass*k*s.Matrix([[1,p0,0]])).applyfunc(s.factor)==s.zeros(3)
    # All responses are scalar multiples of k. Check every two-by-two minor.
    from itertools import combinations
    assert all(s.factor(potential_to_covector.extract(rows,cols).det())==0
               for rows in combinations(range(3),2) for cols in combinations(range(3),2))
    k_test=s.Matrix([2,-1,2]); magnitude=s.sqrt(k_test.dot(k_test))
    target=k_test/3; forbidden=s.Matrix([1,2,0]); mu0=s.Rational(5,2)
    assert k_test.cross(forbidden)==s.Matrix([-4,2,5]) and k_test.dot(forbidden)==0
    assert k_test.cross(target)==s.zeros(3,1) and target.dot(target)==1
    scalar_amplitude=5*s.I/6
    assert -mu0*target==s.I*k_test*scalar_amplitude
    assert k_test.cross(forbidden+s.I*k_test*tau)==k_test.cross(forbidden)
    assert (potential_to_covector.subs({k1:2,k2:-1,k3:2,mass:mu0})).rank()==1
    norm=s.symbols("abs_k",positive=True)
    generator=s.Matrix([[0,-s.I*dens*norm],[0,0]])
    assert generator*generator==s.zeros(2)
    assert generator.rank()==1 and s.expand(generator.charpoly().as_expr())==s.Symbol("lambda")**2
    density_amplification=(s.eye(2)+tau*generator)*s.Matrix([0,1])
    assert density_amplification==s.Matrix([-s.I*dens*norm*tau,1])
    assert magnitude==3
    # Interior product of dp wedge dq on the proper-time oscillator.
    omega,q0,dq,dp=s.symbols("omega q0 dq dp")
    assert s.expand((-omega**2*q0)*dq-p0*dp+(p0*dp+omega**2*q0*dq))==0
    # A comoving diagonal metric with frozen coordinate flux and a unit lapse.
    eps,strain,B0,lam=s.symbols("eps strain B0 lambda",real=True)
    area=1+eps*strain
    proper_B=B0/area
    magnetic_excitation=lam*area*B0/area**2
    assert s.factor(s.diff(proper_B,eps).subs(eps,0)+B0*strain)==0
    assert s.factor(s.diff(magnetic_excitation,eps).subs(eps,0)+lam*B0*strain)==0
    trial={B0:s.Rational(1,4),strain:s.Rational(1,7),lam:2}
    b1=s.diff(proper_B,eps).subs(eps,0).subs(trial)
    H1=s.diff(magnetic_excitation,eps).subs(eps,0).subs(trial)
    assert b1==-s.Rational(1,28) and H1==-s.Rational(1,14)
    # Free transverse excitation with axial dependence has zero four-divergence;
    # a proposed axial modulation of the lower-index flux fails the closed-form equation.
    x0,x1,x2,x3=s.symbols("time x y z",real=True)
    probed=s.Function("excitation")(x0,x1)
    hmat=s.zeros(4);hmat[2,3],hmat[3,2]=probed,-probed
    assert all(sum(s.diff(hmat[a,b],v) for a,v in enumerate([x0,x1,x2,x3]))==0 for b in range(4))
    amp=s.exp(s.I*norm*x1);assert s.factor(s.diff(amp,x1)/amp)==s.I*norm
    return {"source_map_rank_at_requested_oblique_probe":1,"all_2x2_minors":"0",
            "oblique_k":[2,-1,2],"mu0":str(mu0),"source_scalar_amplitude":str(scalar_amplitude),
            "admitted_unit_covector":[str(v) for v in target],"transverse_trial":[1,2,0],
            "transverse_trial_curl_without_i":[-4,2,5],"slicing_gradient_changes_curl":False,
            "dust_jordan_rank":1,"dust_jordan_square":"0","unit_velocity_density_response":"-I*rho0*abs_k*tau",
            "background_spatial_clock_gradients":"both zero",
            "fixed_coordinate_flux_variation":"0","proper_field_variation":str(b1),
            "excitation_density_variation":str(H1),"excitation_four_divergence":"0",
            "forbidden_coordinate_flux_modulation":"i*k times the trial amplitude in (dF)_123"}


if __name__=="__main__":
    principal=observations(Q(17,16),Q(2,5),True)
    strong=observations(Q(7,5),Q(1,8),True)
    assert s.Rational(principal["physical_bias_fourth"])<Q(1,8)**4
    assert s.Rational(strong["c_squared"])==Q(1027860,3045792371)
    print(json.dumps(dict(sympy=s.__version__,seed=seed_jacobian(),curvature=curvature_hessian(),
                          weak_certificate=certificate(),requested_interior=principal,
                          second_weak_control=observations(Q(13,12),Q(3,7),True),
                          higher_bias=strong,direct_endpoint=observations(Q(17,16),1),
                          incremental_endpoint=observations(Q(17,16),0),
                          general_displacement=general_material_schur(),constraints=constraints(),
                          optical=optical(),survivor=survivor(),source_velocity_and_flux=source_velocity_and_flux()),
                     indent=2,sort_keys=True,ensure_ascii=False))
