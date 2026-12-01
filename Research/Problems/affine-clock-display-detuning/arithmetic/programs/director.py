"""Director comparison of all detuned threshold crossings for the supplied mechanical seed."""
from fractions import Fraction as F
import json

def run():
    rmin, rmax = 2-F(1,256), 2+F(1,256)
    alpha = F(1,25)  # Transversality strip in fundamental cycles about each integer or half-integer.
    tau = F(1,20)
    a = (4*tau+1/rmin)/3
    # Equation of the measured dial: 4*omega*(Q-Q_th) = 3 sin(theta) - sin(r*theta)/r - 4*omega*Q_th.
    # pi in (3,22/7), z=2*pi*alpha. On (0,1), sin z >= z - z^3/6 and cos z >= 1-z^2/2.
    z_lower = 6*alpha
    z_upper = F(44,7)*alpha
    sine_lower = z_lower-z_upper**3/6
    cosine_lower = 1-z_upper**2/2
    assert 0<a<sine_lower and 3*cosine_lower-1>0
    # Signs on each strip's boundaries follow from 3 sin(z)>4 tau+1/rmin.
    # Outside them there are no roots. In ascending (descending) strips the derivative
    # of 4*omega*Q is >= 3 cos(z)-1 (>0), or <= -3 cos(z)+1 (<0), with respect to theta.
    pmin,pmax=F(1,4)-F(1,10),F(1,4)+F(1,10)
    assert alpha<pmin<pmax<F(1,2)-alpha
    # Use only the coarser certified input from the integral in the supplied construction.
    # With y in [1,8], the numerator g=(y^2-1)^2/(y^2+1)^3 increases through sqrt(5)
    # then decreases. The denominator h=3(y+1/2) is strictly increasing.
    def g(y):
        return (y*y-1)**2/(1+y*y)**3
    def h(y):
        return 3*(y+F(1,2))
    n=8192
    step=F(7,n)
    unit=10**10
    lo=hi=0
    for k in range(n):
        l=1+k*step
        u=l+step
        min_g=min(g(l),g(u))
        max_g=F(2,27) if l*l<=5<=u*u else max(g(l),g(u))
        bot,top=unit*step*min_g/h(u),unit*step*max_g/h(l)
        lo+=bot.__floor__()
        hi+=top.__ceil__()
    wlo,whi=F(lo,unit),F(hi,unit)
    assert F(248,10000)<wlo<whi<F(249,10000)
    # t*=log(17/3)/3. log x=2 sum u^(2k+1)/(2k+1), u=(x-1)/(x+1)=7/10.
    u=F(7,10)
    nlog=20
    tlo=F(2,3)*sum((u**(2*k+1)/(2*k+1) for k in range(nlog)),F(0))
    thi=tlo+F(2,3)*u**(2*nlog+1)/((2*nlog+1)*(1-u*u))
    assert F(578,1000)<tlo<thi<F(579,1000)
    total_cycles=F(513,4)
    shift=(total_cycles*wlo/(2*thi),total_cycles*whi/(2*tlo))
    common_error=F(1,10)+total_cycles*F(28,27)/2500
    assert common_error<F(154,1000)
    observed={}
    for law,label,q in [('minimal','either',(0,0)),('modified','A',(-shift[1],-shift[0])),('modified','B',shift)]:
        low=total_cycles+F(1,4)+q[0]-common_error
        high=total_cycles+F(1,4)+q[1]+common_error
        N=low.__floor__()
        # The first ascending strip in the counting interval is around 1.
        # The whole strip around N has passed. The strip around N+1 has not begun.
        assert N+alpha<low<=high<N+1-alpha
        observed[law+'_'+label]={'count':N,'phase_lo_outward':str(F((low*10000).__floor__(),10000)),'phase_hi_outward':str(F((high*10000).__ceil__(),10000))}
    return {'detuning':[str(rmin),str(rmax)],'root_strip_half_width_cycles':str(alpha),'derivative_margin_for_scaled_dial':str(3*cosine_lower-1),'maximum_root_sine':str(a),'strip_sine_lower':str(sine_lower),'arrival_deformation_integral':[str(wlo),str(whi)],'mode_solution':'4 omega Q = 3 sin(theta) - sin(r theta)/r, r=2+delta','observed':observed,'scope':'Finite clock signals conditional on the common background, internal-time law, first-order light arrival, equal-energy preparation and prescribed tolerances. The strip argument uses the unfixed second phase and does not assume a repeating dial waveform.'}

if __name__=='__main__':
    print(json.dumps(run(),indent=2,sort_keys=True))
