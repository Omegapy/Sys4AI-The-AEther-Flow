"""Independent symbolic and exact-rational checks of the second reading edition."""
import json
from itertools import combinations
import sympy as m
from review_support import local, save

Q = m.Rational
eye = m.eye(4)
G = m.diag(-1, 1, 1, 1)
F = m.zeros(4)
F[2,3], F[3,2] = 1, -1
e0 = eye[:,0]
indices = [(i,i) for i in range(4)] + list(combinations(range(4), 2))


def pair(X,Y):
    return (X.T*Y).trace()


def seed_chart():
    # At Y=1 the explicit seed metric is (sY - 2YJJtY)/det(Y).
    t = m.symbols('t')
    columns = []
    for i,j in indices:
        U = m.zeros(4)
        U[i,j] = U[j,i] = 1
        dg = U[0,0]*eye + U - 2*(U*e0*e0.T + e0*e0.T*U) - U.trace()*G
        di = -G*dg*G
        dFF = pair(F,di*F*G + G*F*di)
        dT = F*di*F.T - dg*pair(F,G*F*G)/4 - G*dFF/4
        dK = U + 2*t*dT
        columns.append(m.Matrix([dK[a,b] for a,b in indices]))
    A = m.Matrix.hstack(*columns)
    det = m.factor(A.det())
    fold = A.subs(t,Q(1,2))
    kernel = m.Matrix([-1,3,-1,-1] + [0]*6)
    assert m.simplify(det - (1-2*t)*(1-t)**2*(1+t)**7) == 0
    assert fold.rank() == 9 and fold*kernel == m.zeros(10,1)
    return {"determinant":str(det),"rank_at_half":fold.rank(),"kernel":list(map(int,kernel))}


def unaligned_seed():
    Y = m.Matrix([[6,1,2,1],[1,5,1,-1],[2,1,7,1],[1,-1,1,6]])
    J = m.Matrix([2,1,0,0])
    mu, lam, B = Q(7,3), Q(2,5), Q(3,4)
    s = (J.T*Y*J)[0]
    d = Y.det()
    g = mu**2*(s*Y-2*Y*J*J.T*Y)/(4*d)
    V = m.sqrt(-g.det())
    L0 = -mu**2*s/(4*m.sqrt(d))
    Qm = -V*pair(B*F,g.inv()*(B*F)*g.inv())/4
    pi = V*g.inv()
    ratio = m.factor(lam*Qm/L0)
    z = 2*lam*B**2*Y[:2,:2].det()/(mu**2*s)
    assert all(Y[:k,:k].det()>0 for k in range(1,5))
    assert ratio == z and m.simplify(-2*L0-mu*m.sqrt(-(J.T*g*J)[0])) == 0
    assert m.simplify(pair(pi,Y)/2+L0) == 0
    # Directional free momentum variation: reconstruct g from pi=2P.
    dP = m.Matrix([[1,2,0,-1],[2,-1,1,0],[0,1,2,1],[-1,0,1,0]])
    dV = V*(pi.inv()*(2*dP)).trace()/2
    di = 2*dP/V-pi*dV/V**2
    gi=g.inv()
    ff=B*F
    dQ=-dV*pair(ff,gi*ff*gi)/4-V*pair(ff,di*ff*gi+gi*ff*di)/4
    T=ff*gi*ff.T-g*pair(ff,gi*ff*gi)/4
    assert m.simplify(dQ+pair(T,dP)) == 0 and dQ!=0
    return {"off_diagonal_Y":Y.tolist(),"current":[2,1,0,0],"invariant":str(z),
            "free_momentum_variation":str(m.simplify(dQ)),"seed_Legendre_and_Maxwell_residuals_zero":True}


def cell():
    a,l,eps,s,w = m.symbols("a l e s w")
    h = 1-2*a
    d = m.symbols("d0:4")
    u = m.symbols("u0:6")
    U=m.diag(*d)
    for (i,j),sym in zip(indices[4:],u):
        U[i,j]=U[j,i]=sym
    # The quadratic Taylor coefficient of inverse sqrt(det(1+eps U)).
    det1=-U.trace()/2
    det2=U.trace()**2/8+(U*U).trace()/4
    j2=2*w*u[0]+w**2
    arg1=d[1]+2*s
    arg2=s**2+2*s*d[1]-u[0]**2-j2
    # Convolve coefficients of j, stretch reciprocal, determinant, constitutive function.
    p1 = d[0]-s+det1
    p2 = j2 + s**2-d[0]*s+(d[0]-s)*det1+det2
    field2 = p2+a*arg1*p1+a*arg2+l*arg1**2/2
    curv = m.hessian(field2.subs({s:0,w:0}), list(d)+list(u))
    H4 = 4*curv[:4,:4]
    psi=2-2*a-a**2+3*l
    assert m.factor(H4.det()+16*psi)==0 and curv[4:,4:]==m.diag(h,1,1,1,1,1)
    assert curv[4:,:4]==m.zeros(6,4)
    energy2 = s*(-d[0]+h*d[1]+d[2]+d[3])/4+field2/2
    mode = energy2.subs({d[3]:d[2],**{v:0 for v in u[1:]}})
    H=m.hessian(mode,[d[0],d[1],d[2],s,u[0],w])
    block=H[:3,:3]
    relax=m.factor(H[3,3]-(H[3,:3]*block.inv()*H[:3,3])[0])
    kin=m.factor(-h*(H[5,5]-H[5,4]**2/H[4,4]))
    assert m.factor(relax*psi+a**2*(1-a)-l*(1-3*a))==0 and kin==1-a
    assert H[4:,4:]==m.Matrix([[h/2,1-a],[1-a,1-a]])
    return {"normalized_diagonal_block_times_four":str(H4),"normalized_shear_block":str(curv[4:,4:].diagonal()),
            "scalar_block":str(block),"strain_column":str(H[:3,3]),"frozen_stiffness":str(H[3,3]),
            "relaxed_stiffness":str(relax),"positive_kinetic_factor":str(kin)}


def coefficient_and_cover():
    p,e = m.symbols('p e', real=True)
    z=2*(p*p-1)/(1+p*p)**2
    f=(1-e)*4*p**3/(1+p*p)**2+e*(1+z)
    dz=lambda f_:m.factor(f_.diff(p)/z.diff(p))
    f1=dz(f)
    f2=dz(f1)
    D=f-2*z*f1
    M=f-z*f1
    N=f1**2*M-f*f2*(f-3*z*f1)
    u=p*p-1
    B0=(4-2*u-3*u*u)/(2*(2-u))
    B1=(16-12*u*u-u**3)/(8*p*(2-u))
    H=(1-e)**2*B0+2*e*(1-e)*B1+e**2
    assert m.factor(N-e*H)==0
    S=m.factor(1+z*f1/(4*f)-3*z*dz(D)/(4*D))
    E=2*f*D*S
    c2=-z*z*N/(M*E)
    log_r_z=dz(M)/M-dz(f)/(4*f)-dz(D)/(4*D)
    assert m.factor(c2+z*log_r_z/S)==0
    assert m.factor(E-(2*f*f-2*z*f*f1-z*z*f1*f1+3*z*z*f2*f))==0
    assert m.factor(c2.subs(e,1)+z*z/(2+2*z-z*z))==0
    assert m.factor(c2.subs(e,0))==0
    U=Q(13,36)
    h0=(4-2*U-3*U**2)/4
    h1=(16-12*U**2-U**3)/(Q(56,3))
    assert h0==Q(1247,1728) and h1==Q(671291,870912)
    assert Q(1050,6877)<Q(28,169)<Q(2688,15125)<Q(24,47)<Q(5,7)<Q(3,4)
    assert Q(1,8)<Q(1050,6877) and z.subs(p,Q(7,6))==Q(936,7225)>Q(1,8)
    assert m.factor(8*p*(3-p*p)*(1-B1)-(p-1)**2*(24+48*(p-1)+24*(p-1)**2+6*(p-1)**3+(p-1)**4))==0
    # Compare squared rational inequalities to avoid approximating sqrt(D), f^(3/2).
    Rlo2=(Q(5,6)*Q(7,10)**2)/(4*Q(55,48)**3*Q(5,4)**2)
    assert Rlo2>Q(2688,15125)**2 and 1/(2*Q(47,48))==Q(24,47)
    outputs=[]
    for P,mix,expected in [(Q(17,16),Q(2,5),-Q(3927487632462900,6469955933485379411)),
                            (Q(7,5),Q(1,8),Q(1027860,3045792371)),(Q(21,20),Q(3,7),None)]:
        point={p:P,e:mix}
        ff,dd,mm,zz = [m.factor(v.subs(point)) for v in (f,D,M,z)]
        tt=m.factor(c2.subs(point))
        assert expected is None or tt==expected
        bias=zz*(ff/dd**3)**Q(1,4)
        rate=mm/(ff*dd)**Q(1,4)
        if P==Q(17,16):
            assert mm/ff==Q(741745,785569) and mm==Q(2722,2725)
        outputs.append({"P":str(P),"eta":str(mix),"squared_speed":str(tt),"bias":str(bias.evalf(15)),"proper_rate":str(rate.evalf(15))})
    return {"interior_and_control":outputs,"factorization_exact":True,"log_rate_and_cell_speed_exact":True,
            "coverage_endpoint":str(z.subs(p,Q(7,6))),"coefficient_lower_bounds":[str(h0),str(h1)],
            "squared_lower_bound_from_factors":str(Rlo2),"cutoff_temporal_necessary_upper_sufficient_lower":True,
            "interior_efolds_in_light_crossings":str((1/(2*m.pi*m.sqrt(-Q(outputs[0]['squared_speed'])))).evalf(9))}


def modes_and_optics():
    K = m.Matrix([2,3,6])
    raw = m.Matrix([[0,-6,3],[6,0,-2],[-3,2,0]])
    transverse = m.Matrix([3,-2,0])
    assert raw**2==K*K.T-49*m.eye(3)
    assert raw**2*transverse==-49*transverse and (m.I*raw)**2*transverse==49*transverse
    assert K.cross(transverse)!=m.zeros(3,1)
    J = m.Matrix([[0,-7*m.I],[0,0]])
    assert J.rank()==1 and J**2==m.zeros(2)
    rows=[]
    for b2,gamma,lam in [(Q(1,16),Q(8,3),1),(Q(1,9),1,1),(Q(1,25),Q(3,2),1),
                         (Q(1,16),1,1),(Q(1,9),1,1)]:
        ratio=1+2*gamma*b2/lam
        orth=m.diag(1/ratio,1,1)
        k=m.Matrix([3,4,0])/5
        t=m.Matrix([4,-3,0])/5
        proj=m.eye(3)-k*k.T
        assert proj*orth*t==(Q(9,25)+Q(16,25)/ratio)*t
        rows.append({"B2":str(b2),"gamma":str(gamma),"lambda":str(lam),"perpendicular_speed_squared":str(1/ratio),"round_trip_ratio_squared":str(ratio)})
    assert Q(rows[-1]["round_trip_ratio_squared"])-Q(rows[-2]["round_trip_ratio_squared"])==Q(7,72)
    # Choose independent receiver scales to test the direction of the two time cutoff substitutions.
    lo, hi, mid=Q(2688,15125),Q(24,47),Q(1,3)
    assert 1/hi<1/mid<1/lo
    return {"oblique_wave_vector":[2,3,6],"transverse_vector":[3,-2,0],
            "real_cross_square":-49,"differential_curl_square":49,"maxwell_time_square":-49,
            "source_dust_block_rank":1,"source_dust_block_square_zero":True,
            "optical_preparations":rows,"same_action_difference_in_squared_times":"7/72"}

if __name__=="__main__":
    result={"sympy":m.__version__,"seed":seed_chart(),"unaligned_seed":unaligned_seed(),
            "moving_cell":cell(),"uniform_interval_and_controls":coefficient_and_cover(),
            "source_and_optical_modes":modes_and_optics()}
    print(save(local/"reviewer-calculations.json",json.loads(json.dumps(result,default=str))))
