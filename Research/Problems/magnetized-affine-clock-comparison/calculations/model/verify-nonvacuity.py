"""Exact two-bias interval witness and an independent RK4 check of nominal events."""
from fractions import Fraction as F
from itertools import product
from math import sqrt
import json

LIMIT = F(1,2048)
BOX = F(1001,1000)
A = 1+BOX*LIMIT
B0 = (F(1,5),F(2,5))
RHO, SIGMA, OMEGA = F(3,2),F(3,4),F(2048)
LENGTH, PLACE, LIGHT = F(1,6144),F(1,2**27),F(1,2**15)
PHASE, SCALAR = F(1,2**15),F(1,2**34)
CUT = F(199,200)


def strings(band):
    return [str(z) for z in band]


def bounds_at_return():
    reflect=((LENGTH-PLACE)/(1+LIGHT), (LENGTH+PLACE)*A/(1-LIGHT))
    times=tuple(2*t for t in reflect)
    assert 0 < reflect[0] < reflect[1] < times[0] < times[1] < LIMIT
    return reflect,times


def report_bands(high_phase_error):
    _,(t0,t1)=bounds_at_return()
    alpha_low=(OMEGA*t0-PHASE,OMEGA*t1+PHASE)
    scalar=(SIGMA*t0/A**3-SCALAR,SIGMA*t1+SCALAR)
    alpha_high=(OMEGA*t0-high_phase_error,OMEGA*t1+high_phase_error)
    bands=(alpha_low,scalar,alpha_high,scalar)
    assert all(0 < low <= high for low,high in bands)
    assert alpha_low[1]<1 and alpha_high[1]<1
    values=[b*s/(t*a) for a,s,b,t in product(*bands)]
    a,s,b,t=bands
    corner=b[0]*s[0]/(t[1]*a[1])
    assert min(values)==corner and max(values)==b[1]*s[1]/(t[0]*a[0])
    rhs=b[0]*s[0]-CUT*t[1]*a[1]
    assert (rhs>0)==all(v>CUT for v in values)
    assert not all(v>corner for v in values) and corner*t[1]*a[1]==b[0]*s[0]
    assert SIGMA*t1/A**3-SCALAR > s[0]  # a=aHi implies T=T+, which excludes s=sLo
    assert SIGMA*t0+SCALAR < t[1]       # b=bLo implies T=T-, which excludes t=tHi
    return {'bands_in_a_s_b_t_order':[strings(row) for row in bands],
            'min_denominator_product':str(t[0]*a[0]),'cross_margin':str(rhs),
            'corner':str(corner),'corner_decimal':float(corner),'upper':str(max(values)),
            'strict_excess_every_vertex':all(v>CUT for v in values),'vertices':len(values),
            'cut_at_equality':str(corner),'strict_at_equality':False,
            'least_corner_physically_attainable':False}


def nominal(bias,steps):
    # State variables t, X, Y, H_parallel, H_transverse, alpha, phi. Use
    # longitudinal optical distance chi, so fixed events occur at L and 2L.
    energy=float(RHO+bias*bias/2+SIGMA*SIGMA/2)
    initial=sqrt(energy/3)
    state=[0.,1.,1.,initial,initial,0.,0.]
    def rhs(y):
        _,x,v,h,k,_,_=y
        vol=x*v*v; rho=float(RHO)/vol; sig=float(SIGMA)/vol; m=float(bias)**2/(2*v**4)
        expansion=h+2*k
        return [x*z for z in (1.,x*h,v*k,-expansion*h+rho/2-m,
                               -expansion*k+rho/2+m,float(OMEGA),sig)]
    def add(y,k,h):
        return [s+h*v for s,v in zip(y,k)]
    dt=float(LENGTH/steps)
    max_constraint=0.
    for i in range(1,2*steps+1):
        k1=rhs(state); k2=rhs(add(state,k1,dt/2)); k3=rhs(add(state,k2,dt/2))
        k4=rhs(add(state,k3,dt))
        state=[s+dt*(a+2*b+2*c+d)/6 for s,a,b,c,d in zip(state,k1,k2,k3,k4)]
        time,x,v,h,k,alpha,phi=state
        vol=x*v*v
        residual=2*h*k+k*k-(float(RHO)/vol+float(bias)**2/(2*v**4)+float(SIGMA)**2/(2*vol**2))
        max_constraint=max(max_constraint,abs(residual))
        if i==steps: reflection=time
    return dict(initial_expansion=initial,reflection=reflection,reception=time,phase=alpha,
                scalar=phi,maximum_Hamiltonian_residual=max_constraint)


def main():
    assert A<BOX and 4*LIMIT<F(1,20)
    for field in B0:
        H_sq=(RHO+field**2/2+SIGMA**2/2)/3
        assert F(3,4)**2 < H_sq < F(4,5)**2
        assert field**2/RHO*BOX<F(1,2)
    fine=report_bands(PHASE)
    coarse=report_bands(F(1,80))
    assert fine['strict_excess_every_vertex'] and not coarse['strict_excess_every_vertex']
    reflect,times=bounds_at_return()
    # For true increments each single phase-to-scalar calibration in units
    # omega/sigma is between 1 and A^3, so R_true is in [A^-3,A^3].
    shift=F(1,100)
    actual_upper=A**3*(1-shift/(OMEGA*times[1]))
    assert shift<F(1,80) and OMEGA*times[0]>shift
    assert actual_upper<CUT<1/A**3
    numerical=[nominal(v,32) for v in B0]; doubled=[nominal(v,64) for v in B0]
    for i,(low,high) in enumerate(zip(numerical,doubled)):
        for key in ('reflection','reception','phase','scalar'):
            assert abs(low[key]-high[key])<2e-14
        assert float(reflect[0])<=high['reflection']<=float(reflect[1])
        assert float(times[0])<=high['reception']<=float(times[1])
        for k,(sgnl,bidx) in enumerate((('phase',2*i),('scalar',2*i+1))):
            bounds=list(map(F,fine['bands_in_a_s_b_t_order'][bidx]))
            assert float(bounds[0])<=high[sgnl]<=float(bounds[1])
    m1,m2=doubled
    ideal=m2['phase']*m1['scalar']/(m2['scalar']*m1['phase'])
    altered=(m2['phase']-float(shift))*m1['scalar']/(m2['scalar']*m1['phase'])
    assert float(CUT)<ideal and altered<float(actual_upper)
    print(json.dumps({'density':str(RHO),'sigma':str(SIGMA),'omega':str(OMEGA),'magnetic_strengths':list(map(str,B0)),
                      'distance':str(LENGTH),'distance_error':str(PLACE),'speed_error':str(LIGHT),
                      'phase_error':str(PHASE),'scalar_error':str(SCALAR),'cut':str(CUT),'A':str(A),
                      'existence_horizon':str(LIMIT),'reflection_band':strings(reflect),'return_band':strings(times),
                      'fine':fine,'coarse_high_phase_error':'1/80','coarse':coarse,
                      'physically_realizable_high_phase_shift':'-1/100','true_R_lower':str(1/A**3),
                      'perturbed_R_upper':str(actual_upper),'perturbed_R_upper_decimal':float(actual_upper),
                      'nominal_RK4_per_leg_64':doubled,'nominal_R':ideal,'coarse_shifted_nominal_R':altered},
                     sort_keys=True,indent=2))


if __name__=='__main__':
    main()

