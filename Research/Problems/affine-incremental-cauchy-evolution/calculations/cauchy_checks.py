"""Reproduce the shifted wave pencil, the initial data and the full fixed-current fold.

Run with Python 3 and SymPy. No data files, numerical fit or network are needed.
"""
import itertools
import json

import sympy as s

R = s.Rational
G = s.diag(-1, 1, 1, 1)
I = s.eye(4)
e = I[:, 0]
pairs = list(itertools.combinations_with_replacement(range(4), 2))


def coords(h):
    return s.Matrix([h[i, j] for i, j in pairs])


def from_coords(values):
    out = s.zeros(4)
    for (i, j), val in zip(pairs, values):
        out[i, j] = val
        out[j, i] = val
    return out


def clean(a):
    return a.applyfunc(s.simplify)


def fold():
    # g is independent for this calculation. Every derivative holds J, mu, F fixed.
    F = s.zeros(4)
    F[0,1] = F[1,3] = -1
    F[1,0] = F[3,1] = 1
    beta = s.symbols("beta")
    def jets(H):
        v0, v1 = G*e, H*e
        h = H[0,0]
        l1 = -s.trace(H[1:,1:])/2
        l2 = -h**2/2 + s.trace((G*H)**2)/2
        seed1 = H + 2*(h*v0*v0.T + v1*v0.T + v0*v1.T)
        seed2 = 2*(h*h*v0*v0.T + h*(v1*v0.T+v0*v1.T) + v1*v1.T)
        Y1 = seed1 + l1*I
        Ypp = 2*seed2 + 2*l1*seed1 + (l2+l1**2)*I
        U0, U1, U2 = G, -G*H*G, G*H*G*H*G
        C0,C1,C2 = (F*U*F.T for U in (U0,U1,U2))
        q0=s.trace(C0*U0)
        q1=s.trace(C0*U1+C1*U0)
        q2=s.trace(C0*U2+C1*U1+C2*U0)
        T1=C1-(q0*H+q1*G)/4
        Tpp=2*(C2-(q1*H+q2*G)/4)
        return Y1,T1,Ypp,Tpp
    ds,df=[],[]
    lower_l=s.Matrix([-1,0,0,1]); lower_s=s.Matrix([0,1,0,0])
    L, S = G*lower_l, G*lower_s
    Bbasis=[G/2-lower_s*lower_s.T, lower_l*lower_s.T+lower_s*lower_l.T, -lower_l*lower_l.T]
    def restriction(h):
        return s.Matrix([(L.T*h*L)[0], (L.T*h*S)[0], (S.T*h*S)[0]])
    Ucols=[]
    for i in range(10):
        v=s.eye(10)[:,i]
        y,t,_,_=jets(from_coords(v));ds.append(coords(y));df.append(coords(t))
        u=restriction(from_coords(v));Ucols.append(u)
        assert t==sum((term*coeff for term,coeff in zip(Bbasis,u)),s.zeros(4))
    Y=s.Matrix.hstack(*ds);T=s.Matrix.hstack(*df);K=Y+beta*T
    r=s.sqrt(2);critical=1+r
    det=s.factor(K.det());ratio=s.factor(det/Y.det())
    reduced=s.Matrix.hstack(*Ucols)*Y.inv()*s.Matrix.hstack(*(coords(a) for a in Bbasis))
    assert reduced == s.Matrix([[1,0,-2],[0,2,0],[-1,0,1]])
    assert s.factor((s.eye(3)+beta*reduced).det()-ratio)==0
    assert Y.det()==-R(1,2)
    assert s.expand(ratio-(1+2*beta)*(1+2*beta-beta**2))==0
    # Use a nonlinear metric path. The seed Hessian is included in the fold pairing.
    Kc=K.subs(beta,critical)
    H=clean(Kc.nullspace()[0]);w=clean(Kc.T.nullspace()[0])
    assert Kc.rank()==9 and clean(Kc*H)==s.zeros(10,1) and clean(w.T*Kc)==s.zeros(1,10)
    _,_,Y2,T2=jets(from_coords(H)); pairing=s.simplify(w.dot(coords(Y2+critical*T2)))
    assert pairing!=0
    ip=next(i for i,val in enumerate(w) if val!=0)
    jp=next(i for i,val in enumerate(H) if val!=0)
    minor=s.factor(K.minor_submatrix(ip,jp).det())
    assert s.simplify(minor.subs(beta,critical))!=0
    # Independent ordinary differentiation off any coordinate-symmetric line.
    z=s.symbols("z");trial=from_coords([1,2,0,1,3,0,-1,0,0,2])
    g=G+z*trial
    U=g.inv();C=F*U*F.T;Td=C-g*s.trace(C*U)/4
    den=s.sqrt(-g[0,0])/s.sqrt(-g.det());v=g*e
    Yd=den*(g-2*v*v.T/g[0,0])
    y1,t1,y2,t2=jets(trial)
    for d,expected in [(Yd,y1),(Td,t1)]:assert clean(d.diff(z).subs(z,0)-expected)==s.zeros(4)
    for d,expected in [(Yd,y2),(Td,t2)]:assert clean(d.diff(z,2).subs(z,0)-expected)==s.zeros(4)
    # The inverse differential from seed to metric in the trace sector.
    B=s.Matrix([[-1,s.sqrt(3)],[0,-2]])
    eigenvalues=list((B.T*B).eigenvals());assert s.simplify(max(eigenvalues)-(1+s.sqrt(3))**2)==0
    return {"seed_metric_jacobian":str(Y.det()),"relative_determinant":str(ratio),
            "excluded_row_and_column":[pairs[ip],pairs[jp]],"minor":str(minor),
            "metric_kernel":list(map(str,H)),"left_kernel":list(map(str,w)),
            "three_direction_update":reduced.tolist(),"w_seed_second":str(s.simplify(w.dot(coords(Y2)))),
            "w_stress_second":str(s.simplify(w.dot(coords(T2)))),
            "left_pairing_second_derivative":str(pairing),
            "inverse_seed_norm":str(1+s.sqrt(3)),"metric_path_first_and_second_tests":True}


def tilted_wave():
    n=s.Matrix([2,-1,3]); b=s.Matrix([R(2,5),-R(1,3),R(1,6)])
    alpha=R(5,4); shift=s.Matrix([R(1,7),R(1,4),-R(1,8)])
    # Convention ds^2=-alpha^2 dt^2+|dx+shift dt|^2.
    inv00=-1/alpha**2; gu0=shift/alpha**2
    invsp=s.eye(3)-shift*shift.T/alpha**2
    a=n.dot(b);h=-2*gu0.dot(n)/inv00;L=-invsp*n/inv00
    delta=s.factor(L.dot(n)-a*(h+a))
    assert delta==alpha**2*n.dot(n)-(shift.dot(n)+a)**2>0
    W=s.Matrix.vstack(s.Matrix.hstack(s.Matrix([[h]]),L.T),
                      s.Matrix.hstack(n,n*b.T-a*s.eye(3)))
    col=s.Matrix([R(-7,3),0,0,0]);A=W.row_join(col).col_join(s.Matrix([[0,0,0,0,-a]]))
    E=s.eye(5);assert (A+a*E)*(A*A-h*A-L.dot(n)*E)==s.zeros(5)
    assert 5-(A+a*E).rank()==3
    # A rigid Eulerian curl speed can meet material speed. The chosen transport retains all eigenvectors.
    return {"oblique_covector":list(n),"shift":list(map(str,shift)),"delta":str(delta),
            "advective_eigenspace":3,"augmented_wave_cubic_zero":True}


def initial_data():
    eps=R(1,16);x,z=s.symbols("x z",real=True);K=-I[1:,1:]
    K[0,2]=K[2,0]=eps*s.cos(z)
    electric=s.Matrix([eps,eps,eps]);magnetic=s.Matrix([0,eps*s.cos(z),0])
    grad=s.Matrix([eps*s.cos(x),0,0]); pi=eps
    geom=(s.trace(K)**2-s.trace(K*K))/2
    m=s.Matrix([s.diff(K[2,i],z)+s.diff(K[0,i],x) for i in range(3)])
    D=geom-(electric.dot(electric)+magnetic.dot(magnetic)+pi*pi+grad.dot(grad))/2
    P=m-electric.cross(magnetic)+pi*grad
    U=P/s.sqrt(D**2-P.dot(P));at={x:0,z:0}
    V=P/D;rho=D-P.dot(P)/D
    assert s.factor(rho/(1-V.dot(V))-D)==0
    spin=s.simplify((s.diff(U[0],z)-s.diff(U[2],x)).subs(at))
    assert spin<0 and electric.dot(magnetic).subs(at)>0
    lower=3-4*eps**2;vel=(eps+3*eps**2)/lower
    bound=s.factor(4*eps**2/((1-vel)**2*lower));assert bound==R(3056,555025)<R(1,27)
    return {"energy_lower":str(lower),"speed_bound":str(vel),"dust_frame_bias_bound":str(bound),
            "marked_spatial_curl_zx":str(spin),"marked_normal_momentum":list(map(str,P.subs(at))),
            "marked_scalar_flux_x":str((-pi*grad[0]).subs(at)),
            "marked_electric_dot_magnetic":str(electric.dot(magnetic).subs(at))}


def crossing():
    s0=s.sqrt(2)-1;gamma2=s.simplify(1/(1-s0**2))
    H1=-1;H3=-s.sqrt(2)/4;eps=s.simplify(1/(1-s0))
    assert s.simplify(H1**2+2*H1*H3-eps)==0
    assert s.simplify(4*gamma2*s0-2)==0
    s_var=s.symbols("s",positive=True)
    bet=2*s_var/(1-s_var)**2
    ds=-H3*s_var*(1-s_var**2)
    deriv=s.simplify((s.diff(bet,s_var)*ds).subs(s_var,s0))
    assert s.simplify(deriv-1-s.sqrt(2)/2)==0
    H,Z,e,p,k=s.symbols("H Z e p k")
    dH=-(3*H**2+k*p)/2;dZ=-dH-H**2-Z**2-H*Z
    de=-(2*H+Z)*e-Z*p
    residual=H**2+2*H*Z-k*e
    assert s.expand(2*(H+Z)*dH+2*H*dZ-k*de+(2*H+Z)*residual)==0
    return {"A_at_crossing":2,"C_at_crossing":1,"H_transverse":"-1","H_longitudinal":"-sqrt(2)/4",
            "normal_total_energy":str(eps),"bias_proper_slice_derivative":str(deriv),"Hamilton_constraint_propagates":True}


if __name__=="__main__":
    print(json.dumps({"fold":fold(),"wave":tilted_wave(),"mixed":initial_data(),"crossing":crossing()},
                     sort_keys=True,indent=2,default=str))
