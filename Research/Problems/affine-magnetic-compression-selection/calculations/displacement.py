"""Exact second variations of the affine material action, branch and interval checks.

Run with SymPy 1.14.0. All scientific arithmetic uses rational numbers or
symbolic identities. Decimal expansions are supplied only to aid reading.
"""
import json
from itertools import combinations
import sympy as sp

Q = sp.Rational
P, eta = sp.symbols("P eta", positive=True)
t = (P**2 - 1)/(P**2 + 1)
z = sp.factor(t*(1-t))
f = (1-eta)*4*P**3/(1+P**2)**2 + eta*(1+z)
fz = sp.factor(sp.diff(f, P)/sp.diff(z, P))
fzz = sp.factor(sp.diff(fz, P)/sp.diff(z, P))
assert sp.factor(fz - ((1-eta)*P + eta)) == 0

def simple(expr):
    return sp.factor(expr)

def seed_chart():
    """Differentiate the actual Maxwell stress with respect to the dust seed."""
    tau = sp.Symbol("t")
    lorentz = sp.diag(-1, 1, 1, 1)
    magnetic = sp.zeros(4)
    magnetic[2,3], magnetic[3,2] = 1,-1
    e0 = sp.eye(4)[:,0]
    entries = [(i,i) for i in range(4)] + list(combinations(range(4),2))
    jac = sp.zeros(10)
    for j,(i,k) in enumerate(entries):
        U = sp.zeros(4)
        U[i,k] = U[k,i] = 1
        d = U*e0
        G = (U[0,0]-sp.trace(U))*lorentz + U-2*(e0*d.T + d*e0.T-U[0,0]*e0*e0.T)
        stress = -magnetic*lorentz*G*lorentz*magnetic.T-G/2+lorentz*(G[2,2]+G[3,3])/2
        variation = U+2*tau*stress
        jac[:,j] = sp.Matrix([variation[i,k] for i,k in entries])
    determinant = simple(jac.det())
    assert simple(determinant-(1-2*tau)*(1-tau)**2*(1+tau)**7) == 0
    assert jac.subs(tau,Q(1,2)).rank()==9
    return {"determinant":str(determinant), "fold_rank":9}

def general_material():
    """Schur elimination of the axial curvature entries in reference coordinates."""
    a,l=sp.symbols("a l")
    h=1-2*a
    A=sp.Matrix([
        [-Q(1,4),(a-Q(1,2))/2,-Q(1,2)],
        [(a-Q(1,2))/2,Q(3,4)-a+l,Q(1,2)-a],
        [-Q(1,2),Q(1,2)-a,2],
    ])/2
    m=sp.Matrix([(a-1)/2,(1-a)/2+l,1-a])
    stiffness=simple(1-a+2*l - (m.T*A.inv()*m)[0])
    inertia=simple(-h*((1-a)-(1-a)**2/(h/2)))
    theta=2-2*a-a**2+3*l
    assert simple(A.det()+theta/32)==0
    assert simple(stiffness + (a*a*(1-a)-l*(1-3*a))/theta)==0
    assert simple(inertia-(1-a))==0
    return stiffness,inertia,a,l

def times(*jets):
    """Product of quadratic Taylor triples along one arbitrary direction."""
    v0,v1,v2=1,0,0
    for w0,w1,w2 in jets:
        v0,v1,v2=v0*w0,v1*w0+v0*w1,v2*w0+v1*w1+v0*w2
    return v0,v1,v2

def quadratic(vec,a,l):
    """Coefficient of epsilon squared in the original material action density.

    The ten entries parameterize the normalized symmetric affine matrix U.
    Its transverse diagonal entries are u+d and u-d. The last two entries
    are material strain and axial velocity scaled by sqrt(K11/K00).
    """
    x,y,u,d,*tail = vec
    s01,s02,s03,s12,s13,s23,e,w=tail
    U=sp.Matrix([[x,s01,s02,s03],[s01,y,s12,s13],[s02,s12,u+d,s23],[s03,s13,s23,u-d]])
    tr=U.trace()
    tr2=(U*U).trace()
    inv_sqrt_det=(1,-tr/2,tr**2/8+tr2/4)
    g=(1,x+y,x*y-s01**2)
    j=(1,x,2*w*s01+w*w)
    j_inv=(1,-x,x*x-j[2])
    A=(1,e,0)
    inv_A=(1,-e,e*e)
    _,dz1,dz2=times(A,A,g,j_inv)
    f_taylor=(1,a*dz1,a*dz2+l*dz1**2/2)
    h=1-2*a
    trace_part=e*(-x+h*y+2*u)/4
    return trace_part+times(j,inv_A,inv_sqrt_det,f_taylor)[2]/2

def exact_material(point,mix):
    vals={P:point,eta:mix}
    zz,f0,f1,f2=[simple(expr.subs(vals)) for expr in (z,f,fz,fzz)]
    a,l=zz*f1/f0,zz**2*f2/f0
    basis=[sp.eye(12)[:,i] for i in range(12)]
    q=[quadratic(v,a,l) for v in basis]
    H=sp.diag(*[2*v for v in q])
    for i,j in combinations(range(12),2):
        H[i,j]=H[j,i]=quadratic(basis[i]+basis[j],a,l)-q[i]-q[j]
    aux=H[:10,:10]
    eliminated = (H[10:,10:]-H[10:,:10]*aux.inv()*H[:10,10:]).applyfunc(simple)
    assert eliminated[0,1] == 0 and eliminated[1,0]==0 and aux.rank()==10
    kinetic=simple(-(1-2*a)*eliminated[1,1])
    stiff=simple(eliminated[0,0])
    root=simple(stiff/kinetic)
    st,ki,aa,ll=general_material()
    assert simple(st.subs({aa:a,ll:l})-stiff)==0 and simple(ki.subs({aa:a})-kinetic)==0
    D=simple(f-2*z*fz)
    M=simple(f-z*fz)
    # Independent comparison after the raw twelve-variable elimination.
    log_r_prime=sp.diff(M,P)/M-(sp.diff(f,P)/f+sp.diff(D,P)/D)/4
    log_b_prime=sp.diff(z,P)/z+sp.diff(f,P)/(4*f)-3*sp.diff(D,P)/(4*D)
    via_energy=simple(-log_r_prime.subs(vals)/log_b_prime.subs(vals))
    assert via_energy==root
    DD=simple(D.subs(vals))
    b4=simple(zz**4*f0/DD**3)
    return {"P":str(point),"eta":str(mix),"z":str(zz),"b_fourth":str(b4),"b_decimal":str(sp.N(b4**Q(1,4),12)),
            "affine_rank":aux.rank(),"scaled_aux_determinant":str(simple(aux.det())),
            "inertia_over_rho_x0":str(kinetic),"stiffness_over_rho_x0":str(stiff),"c_squared_raw":str(root),
            "c_squared_energy":str(via_energy),"c_squared_decimal":str(sp.N(root,12)),
            "axial_shear_response_scaled_velocity":str(simple(-H[4,11]/H[4,4]))}

def bernstein_coefficients(poly):
    x=sp.Symbol("x")
    pol=sp.Poly(poly.subs(P,1+x/5),x)
    n=pol.degree()
    return [sum(pol.nth(j)*sp.binomial(i,j)/sp.binomial(n,j) for j in range(i+1)) for i in range(n+1)]

def interval():
    D=simple(f-2*z*fz)
    M=simple(f-z*fz)
    N=simple(fz**2*M-f*fzz*(f-3*z*fz))
    numerators=[3+4*P**2-3*P**4,5+21*P**2-9*P**4-P**6]
    denoms=[2*(3-P**2),8*P*(3-P**2)]
    B0,B1=[n/d for n,d in zip(numerators,denoms)]
    assert simple(N-eta*((1-eta)**2*B0+2*eta*(1-eta)*B1+eta**2))==0
    certificates={}
    for j,(n,d) in enumerate(zip(numerators,denoms)):
        lower=bernstein_coefficients(4*n-3*d)
        upper=bernstein_coefficients(d-n)
        assert min(lower)>0 and min(upper)>=0
        certificates["B"+str(j)]={"min_4numerator_minus_3denominator":str(min(lower)),"min_denominator_minus_numerator":str(min(upper))}
    maxP=Q(6,5); maxz=Q(1,8)
    assert simple(z.subs(P,maxP))==Q(550,3721)>maxz
    max_fzz=(1+maxP**2)**3/(4*(3-maxP**2))
    assert max_fzz<Q(5,2)
    maxf=1+maxz*maxP
    minD=1-2*maxz*maxP
    maxS=1+maxz*maxP/4+3*maxz*(maxP+2*maxz*Q(5,2))/(4*minD)
    assert maxS<Q(13,10)
    lower=Q(3,4)*minD/(2*maxf**2*Q(13,10));upper=1/(2*minD)
    assert lower>Q(1,8) and upper<Q(3,4)
    assert simple(N.subs(eta,0))==0
    a=z*fz/f;l=z**2*fzz/f
    theta=2-2*a-a**2+3*l
    c2=-(a**2*(1-a)-l*(1-3*a))/((1-a)*theta)
    assert simple(c2.subs(eta,1)+z**2/(2+2*z-z*z))==0
    assert simple(c2.subs(P,1))==0
    return {"bernstein":certificates,"P_upper":"6/5","z_at_P_upper":"550/3721","D_lower":str(minD),"f_upper":str(maxf),
            "S_upper_rational":str(maxS),"normalized_lower":str(lower),"normalized_upper":str(upper)}

def optics():
    v,w=sp.symbols("c s", real=True)
    lam,ep=sp.symbols("lambda eps",positive=True)
    n=sp.Matrix([v,w,0])
    ordinary=sp.Matrix([0,0,1])
    extraordinary=sp.Matrix([-w,v,0])
    T=lam*(sp.eye(3)-n*n.T)*sp.diag(1/ep,1/lam,1/lam)
    # For arbitrary n normalize by polynomial reduction modulo c^2+s^2=1.
    reduce=lambda x:sp.rem(sp.together(x*ep).as_numer_denom()[0], v*v+w*w-1,w).expand()
    assert all(reduce(x)==0 for x in T*ordinary-ordinary)
    ex=v*v+lam*w*w/ep
    assert all(reduce(x)==0 for x in T*extraordinary-ex*extraordinary)
    assert n.dot(ordinary)==n.dot(extraordinary)==0
    return {"ordinary_speed_squared":"1","extraordinary_speed_squared":"cos(theta)^2 + lambda*sin(theta)^2/(lambda + 2*gamma*B^2)",
            "transverse_example":{"lambda":"1","B_squared":"1/16","rho":"1","gamma":"8/3","speed_squared":"3/4","delay_per_unit_length":"2/sqrt(3)-1"}}

def constrained_modes():
    k, kap, rho, r, mag, dn, dv = sp.symbols("k kappa rho r mag dn dv", nonzero=True)
    wave = sp.Matrix([k,0,0])
    sigma = kap*r*dn/(k**2+kap*mag)
    metric = sp.diag(0,sigma,sigma)
    dR = k**2*metric.trace()-(wave.T*metric*wave)[0]
    density = r*dn-mag*sigma
    curvature = kap*rho*r*dv/(sp.I*k)
    extrinsic = sp.diag(curvature,-curvature/2,-curvature/2)
    momentum = sp.I*(extrinsic-sp.eye(3)*extrinsic.trace())*wave
    assert simple(dR-2*kap*density)==0
    assert (momentum-sp.Matrix([kap*rho*r*dv,0,0])).applyfunc(simple)==sp.zeros(3,1)
    direction = sp.Matrix([1,2,2])/3
    transverse1=sp.Matrix([0,1,-1])/sp.sqrt(2)
    transverse2=direction.cross(transverse1)
    assert direction.dot(transverse1)==direction.dot(transverse2)==transverse1.dot(transverse2)==0
    for v in [transverse1, transverse2]:
        assert simple(v.dot(v)-1)==0
        assert (direction.cross(direction.cross(v))+v).applyfunc(simple)==sp.zeros(3,1)
    plus=transverse1*transverse1.T-transverse2*transverse2.T
    cross=transverse1*transverse2.T+transverse2*transverse1.T
    for t in [plus,cross]:
        assert t.trace()==0 and t*direction==sp.zeros(3,1)
    assert (plus.T*cross).trace()==0
    # The target permits three velocities. The homogeneous oscillator source
    # additionally requires the spatial metric-dual velocity to be a gradient.
    wave_covector=sp.Matrix([3,4,0])
    n=wave_covector/5
    projector=sp.eye(3)-n*n.T
    curl=sp.Matrix.hstack(*(wave_covector.cross(sp.eye(3)[:,i]) for i in range(3)))
    assert curl.rank()==2 and curl*n==sp.zeros(3,1) and projector*n==sp.zeros(3,1)
    forbidden=sp.Matrix([-4,3,0])
    assert curl*forbidden==sp.Matrix([0,0,25])
    shift=sp.Matrix([1,-2,1])
    coordinate_velocity=sp.Matrix([5,10,-1])
    covariant_velocity=coordinate_velocity+shift
    assert covariant_velocity==2*wave_covector and curl*covariant_velocity==sp.zeros(3,1)
    assert curl*coordinate_velocity==sp.Matrix([-4,3,10])
    temporal_gauge=sp.Symbol("gauge")
    assert curl*(forbidden+temporal_gauge*wave_covector)==curl*forbidden
    # Embed (density, longitudinal covariant velocity) before projecting the
    # fixed-metric target principal symbol, so excluded zero modes cannot pass.
    embedding=sp.zeros(4,2)
    embedding[0,0]=1
    embedding[1:,1]=n
    target_symbol=sp.zeros(4)
    target_symbol[0,1:]=rho*n.T
    source_symbol=embedding.T*target_symbol*embedding
    assert target_symbol*embedding==embedding*source_symbol
    assert source_symbol==sp.Matrix([[0,rho],[0,0]]) and source_symbol**2==sp.zeros(2)
    assert source_symbol.rank()==1 and source_symbol.charpoly().as_expr()==source_symbol.charpoly().gen**2
    # A separate oblique Einstein-Maxwell constraint completion at eta=0.
    B,lam=sp.symbols("B lambda",positive=True)
    flux=sp.Matrix([B,0,0])
    sigma_oblique=kap*dn/(25+kap*lam*(B**2+flux.dot(n)**2)/2)
    dmetric=projector*sigma_oblique
    dB2=flux.dot(dmetric*flux)-B**2*dmetric.trace()
    delta_R=25*dmetric.trace()-wave_covector.dot(dmetric*wave_covector)
    assert simple(delta_R-2*kap*(dn+lam*dB2/2))==0
    dcurvature=(n*n.T-projector/2)*kap*rho*dv/(sp.I*5)
    assert dcurvature.trace()==0
    assert (sp.I*dcurvature*wave_covector-kap*rho*dv*n).applyfunc(simple)==sp.zeros(3,1)
    return {"linearized_Einstein_constraints":"Hamiltonian and three momentum residuals vanish",
            "TT_oblique_wavevector":[1,2,2],"transverse_Maxwell_polarizations":2,
            "TT_polarizations":2,"target_velocity_dimension":3,
            "fixed_action_source_velocity_dimension_at_nonzero_k":1,
            "source_material_symbol":[["0","rho"],["0","0"]],"source_material_symbol_rank":1,
            "source_material_symbol_square_rank":0,"source_zero_algebraic_multiplicity":2,
            "oblique_curl_test":{"k":[3,4,0],"rejected_covariant_velocity":[-4,3,0],"curl_without_i":[0,0,25],
                                 "accepted_coordinate_velocity":[5,10,-1],"metric_shift":[1,-2,1],
                                 "accepted_covariant_velocity":[6,8,0],"curl_of_accepted":[0,0,0]},
            "oblique_incremental_constraints":"Intrinsic scalar curvature, dust/magnetic energy and three momentum constraint residuals cancel exactly."}

def main():
    weak=exact_material(Q(17,16),Q(2,5))
    strong=exact_material(Q(7,5),Q(1,8))
    assert Q(weak["b_fourth"])<Q(1,8)**4 and Q(weak["c_squared_raw"])<0
    assert Q(strong["b_fourth"])>Q(1,8)**4 and Q(strong["c_squared_raw"])==Q(1027860,3045792371)>0
    print(json.dumps({"seed_chart":seed_chart(),"interior":weak,"larger_bias":strong,"whole_weak_interval":interval(),
                      "optical_control":optics(),"constrained_modes":constrained_modes()},sort_keys=True,indent=2))

if __name__ == "__main__":
    main()
