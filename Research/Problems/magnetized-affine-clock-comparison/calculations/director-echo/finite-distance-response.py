"""Separate the short-return clock change from the finite axial flight correction."""
import json
import mpmath as mp
import sympy as s


def derivatives():
    t = s.symbols("t", real=True)
    H0, density, kappa = s.symbols("H0 density kappa",positive=True)
    b = t*(1+t)**s.Rational(1,4)/(1-t)**s.Rational(3,4)
    rate = (1-t*t)**(-s.Rational(1,4))
    speed = s.sqrt((1+t+2*t*t)/((1+t)*(1+2*t)))
    d = lambda expression: expression.diff(t)/b.diff(t)
    at0 = lambda expression: s.simplify(expression.subs(t,0))
    H_direct = s.sqrt(H0**2 + kappa*density*(rate*(1+t/2)-1)/3)
    H_incremental = s.sqrt(H0**2 + kappa*density*b/6)
    A_direct = H_direct*(3-b*d(rate)/rate)/speed
    A_incremental = 3*H_incremental
    assert at0(d(rate))==0 and at0(d(d(rate)))==s.Rational(1,2)
    assert at0(d(speed))==-1 and at0(d(H_direct)-d(H_incremental))==0
    # b and 4b correspond to the B and 2B preparations.
    limit = (4**2-1)*at0(d(d(rate)))/2
    flight = (4-1)*at0(d(A_direct)-d(A_incremental))/H0
    assert limit==s.Rational(15,4) and flight==9
    return {"short_limit_coefficient_of_b_squared":str(limit),
            "finite_coefficient_of_b_times_H0_L":str(flight)}


def bias(t):
    return t*(1+t)**mp.mpf(".25")/(1-t)**mp.mpf(".75")


def rates(law,q):
    if law=="incremental":
        return mp.mpf(1),mp.mpf(1),q/2
    return ((1-q*q)**mp.mpf("-.25"),
            mp.sqrt((1+q+2*q*q)/((1+q)*(1+2*q))),
            (1-q*q)**mp.mpf("-.25")*q/2)


def add(x,step,y):
    return [a+step*b for a,b in zip(x,y)]


def echo(law,b0,L,steps):
    rho0, sigma = mp.mpf(2), mp.mpf(1)
    q0 = mp.findroot(lambda t:bias(t)-b0,b0) if law=="direct" else b0
    r,_,p = rates(law,q0)
    H = mp.sqrt((rho0*(r+p)+sigma**2/2)/3)
    state = [mp.mpf(1),mp.mpf(1),H,H,q0,mp.mpf(0),mp.mpf(0)]
    def rhs(y):
        A,C,h,k,q,_,_ = y
        V=A*C*C
        rho=rho0/V
        clock,velocity,mag_p = rates(law,q)
        scalar=sigma/V
        energy=rho*(clock+mag_p)+scalar**2/2
        p1, p2 = -rho*mag_p+scalar**2/2,rho*mag_p+scalar**2/2
        theta=h+2*k
        common=(energy-p1-2*p2)/2
        flow=q if law=="incremental" else q*(1-q*q)/(1+q-q*q/2)
        # Integrate with respect to cumulative comoving light distance.
        # Both legs together span 2L and d(tau)/d(distance)=A/velocity.
        return [A/velocity*value for value in
                (h*A,k*C,-theta*h+p1+common,-theta*k+p2+common,(h-2*k)*flow,clock,scalar)]
    step=2*L/steps
    for _ in range(steps):
        k1=rhs(state)
        k2=rhs(add(state,step/2,k1))
        k3=rhs(add(state,step/2,k2))
        k4=rhs(add(state,step,k3))
        state=[v+step*(a+2*b+2*c+d)/6 for v,a,b,c,d in zip(state,k1,k2,k3,k4)]
    A,C,h,k,q,alpha,phi=state
    V=A*C*C
    rate,_,mag_p=rates(law,q)
    energy=rho0/V*(rate+mag_p)+sigma**2/(2*V*V)
    field=bias(q) if law=="direct" else q
    assert abs(field-b0*A/(C*C))<mp.mpf("1e-11")
    assert abs(2*h*k+k*k-energy)<mp.mpf("1e-10")
    return alpha/phi


def comparison(b, scaled_distance, steps):
    L = scaled_distance/mp.sqrt(mp.mpf(5)/6)
    ratios=[echo(law,4*b,L,steps)/echo(law,b,L,steps) for law in ("direct","incremental")]
    return ratios[0]-ratios[1]


def convergence():
    mp.mp.dps=40
    answer={}
    for k in (mp.mpf(".25"),mp.mpf(1)):
        target=mp.mpf(15)/4+9*k
        rows=[]
        prior=None
        for denom in (128,512,2048):
            b=mp.mpf(1)/denom
            g16=comparison(b,k*b,16)/b**2
            g32=comparison(b,k*b,32)/b**2
            err=abs(g32-target)
            assert abs(g32-g16)<mp.mpf("1e-8")
            if prior is not None:
                assert err<prior/3
            prior=err
            rows.append({"bias":f"1/{denom}","difference_divided_by_bias_squared":mp.nstr(g32,16),
                         "mesh_change":mp.nstr(abs(g32-g16),5)})
        answer[mp.nstr(k,3)]={"predicted_limit":mp.nstr(target,8),"integrations":rows}
    return answer


if __name__=="__main__":
    print(json.dumps({"symbolic":derivatives(),"numerical_grid_checks":convergence()},
                     sort_keys=True,indent=2))

