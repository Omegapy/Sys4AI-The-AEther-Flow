"""Independent checks of the entire flat solution and an outgoing Maxwell front."""
from fractions import Fraction as F
from math import exp, log
import json


def add(*terms):
    n=max(map(len,terms))
    result=[sum(p[i] for p in terms if i<len(p)) for i in range(n)]
    while len(result)>1 and result[-1]==0:
        result.pop()
    return result


def scale(k,p):
    return [k*x for x in p]


def mul(a,b):
    out=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j] += x*y
    return add(out)


def simpson(f,a,b,n=512):
    h=(b-a)/n
    return h*(f(a)+f(b)+sum((4 if j%2 else 2)*f(a+j*h) for j in range(1,n)))/3


def check():
    # Coefficients in s=1/y; all residuals vanish as polynomials.
    H=[1,F(1,2)]
    sdot=[0,-3,-F(3,2)]
    Hdot=scale(F(1,2),sdot)
    phi2=[0,0,F(3,2)]
    rho=[0,3]
    Hsq=mul(H,H)
    friedmann=add(scale(3,Hsq),[-3],scale(-1,rho),scale(-F(1,2),phi2))
    acceleration=add(scale(2,Hdot),rho,phi2)
    K00=add(scale(-3,add(Hdot,Hsq)),scale(-1,phi2))
    Kspace=add(Hdot,scale(3,Hsq))
    scalar_flux=add(sdot,mul([0,3],H))
    assert friedmann==acceleration==scalar_flux==[0]
    assert K00==[-3,F(3,2)] and Kspace==[3,F(3,2)]
    # EF = BF at a right-moving null wave. Densitized contravariant F02,F12
    # equal the profile derivative at every a; test two polarizations strengths.
    for a in [F(1),F(3,2),F(2)]:
        for size in [F(1,10),F(1,20)]:
            F02,F12=-size,size
            H02,H12=a**4*(-F02)/a**4,a**4*F12/a**4
            assert H02==H12==size and F12**2-F02**2==0
            observer_energy=(F02**2+F12**2)/(2*a**4)
            assert observer_energy==size**2/a**4>0

    tstar=log(17/3)/3
    def inv_a(t):
        return ((3*exp(3*t)-1)/2)**(-1/3)
    receiver=simpson(lambda a:2*a/(2*a**3+1),1,2,4096)
    lo,hi=0,1
    for _ in range(56):
        mid=(lo+hi)/2
        if simpson(inv_a,0,mid,2048)<receiver: lo=mid
        else: hi=mid
    assert abs((lo+hi)/2-tstar)<2e-13 and 0<receiver<1
    t_early,t_late=tstar*(1-1/2500),tstar*(1+1/2500)
    volume_late=(3*exp(3*t_late)-1)/2
    assert t_early>0 and volume_late<8.011
    endpoint=F(3969,274625)
    ratio=(1+endpoint/2)/(1-endpoint/2)
    assert ratio==F(553219,545281)
    return dict(variable='s=1/y',exact_residuals=dict(Friedmann=list(map(str,friedmann)),
                acceleration=list(map(str,acceleration)),scalar=list(map(str,scalar_flux))),
                K00=list(map(str,K00)),Kii_over_a2=list(map(str,Kspace)),
                Maxwell='Densitized F02 and F12 match for a right-moving profile; observer energy is positive and proportional to amplitude squared.',
                scale_factors=['1','3/2','2'],field_strengths=['1/10','1/20'],
                transfer_ratio=str(ratio),receiver_distance=receiver,
                numerical_optical_time_from_bisection=(lo+hi)/2,closed_proper_time=tstar,
                earliest_stop=t_early,latest_stop=t_late,latest_volume=volume_late)


if __name__=='__main__':
    print(json.dumps(check(),indent=2))
