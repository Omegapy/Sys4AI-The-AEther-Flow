"""A finite perpendicular-shear preparation control for two incremental-law radar returns.

Standard-library rational Taylor enclosures. The comparison varies the initial shear at fixed
mean expansion. The method of enclosing the return in inverse scale variables also appears
in the prior campaign's prospective-finite-field-radar.py.
"""
from dataclasses import dataclass
from fractions import Fraction as Q
import json

@dataclass(frozen=True)
class Span:
    lo: Q
    hi: Q

    @staticmethod
    def lift(x):
        return x if isinstance(x, Span) else Span(Q(x), Q(x))

    def __add__(self, other):
        other = self.lift(other)
        return Span(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return Span(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-self.lift(other))

    def __rsub__(self, other):
        return self.lift(other) - self

    def __mul__(self, other):
        other = self.lift(other)
        products = (self.lo*other.lo, self.lo*other.hi, self.hi*other.lo, self.hi*other.hi)
        return Span(min(products), max(products))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = self.lift(other)
        assert other.lo > 0
        return self * Span(1/other.hi, 1/other.lo)

def coeff(a, b, n):
    return sum(a[j] * b[n-j] for j in range(n+1))

def series(start, density, magnet, order):
    """Taylor coefficients of u=1/a_parallel, v=1/a_perp, their Hubble rates and scalar rate."""
    u,v,h,l = [[Span.lift(x)] for x in start]
    theta, transverse_squared, inverse_volume = [], [], []
    for n in range(order+1):
        theta.append(h[n]+2*l[n])
        transverse_squared.append(coeff(v,v,n))
        inverse_volume.append(coeff(u,transverse_squared,n))
        if n==order:
            break
        dust_half=(density/2)*inverse_volume[n]
        magnetic_energy=magnet*coeff(transverse_squared,transverse_squared,n)
        rhs=(-coeff(h,u,n),-coeff(l,v,n),-coeff(theta,h,n)+dust_half-magnetic_energy,
             -coeff(theta,l,n)+dust_half+magnetic_energy)
        for column, deriv in zip((u,v,h,l),rhs):
            column.append(deriv/(n+1))
    return (u,v,h,l),inverse_volume

def integral(t, point, box):
    n=len(point)-1
    return sum(point[j]*(t**(j+1)/Q(j+1)) for j in range(n)) + box[n]*(t**(n+1)/Q(n+1))

def bracket_return(target, bound, point, box):
    lo,hi=Q(0),bound
    assert integral(lo,point,box).hi<target<integral(hi,point,box).lo
    for _ in range(52):
        mid=(lo+hi)/2
        z=integral(mid,point,box)
        if z.hi<target:
            lo=mid
        elif z.lo>target:
            hi=mid
        else:
            break
    assert integral(lo,point,box).hi<target<integral(hi,point,box).lo
    assert hi-lo<Q(1,10**9)
    return Span(lo,hi)

def observation(field,shear,L,dl,read_error):
    density=Q(193,80);m=field**2/2
    h,l=1+2*shear,1-shear
    assert 2*h*l+l*l==density+m+Q(1,2) and h+2*l==3
    T=Q(3,200);start=[Q(1),Q(1),h,l]
    box=[Span(Q(9,10),Q(11,10))]*2 + [Span(Q(3,5), Q(3,2))]*2
    base,vol=series(start,density,m,9)
    enclosure,vbox=series(box,density,m,9)
    for initial,derivs,limits in zip(start,enclosure,box):
        candidate=initial+Span(Q(0),T)*derivs[1]
        assert limits.lo<candidate.lo<=candidate.hi<limits.hi
    # b = magnetic-normalization * F_xy^2 / rho = B0^2 v^2 / (rho0 u).
    bmax=field**2*box[1].hi**2/(density*box[0].lo)
    assert bmax<Q(1,2)
    small=bracket_return(2*(L-dl),T,base[0],enclosure[0])
    big=bracket_return(2*(L+dl),T,base[0],enclosure[0])
    time=Span(small.lo,big.hi)
    scalar=Span(integral(time.lo,vol,vbox).lo,integral(time.hi,vol,vbox).hi)
    noise=Span(-read_error,read_error)
    alpha=time+noise
    sampled_scalar=scalar+noise
    assert alpha.lo>0 and sampled_scalar.lo>0
    return alpha/sampled_scalar, time, sampled_scalar

def display(value, digits=11):
    factor=10**digits
    lower=value.lo.numerator*factor//value.lo.denominator
    upper=-((-value.hi.numerator*factor)//value.hi.denominator)
    def fixed(n):
        return f"{n//factor}.{n%factor:0{digits}d}"
    return [fixed(lower),fixed(upper)]

def main():
    B=Q(1,5);rho=Q(193,80);L=Q(1,160);dl=Q(1,10**9);error=Q(1,10**10)
    fields=[B,2*B];shears=[3*B/4,B/4]
    measurements=[observation(f,s,L,dl,error) for f,s in zip(fields,shears)]
    first,second=measurements
    ratio=second[0]/first[0]
    assert ratio.hi<1
    # For S = omega/phiDot0 (1 + theta L + (theta h + theta^2/3 + 2 thetaDot/3) L^2).
    second_order=[]
    for f,s in zip(fields,shears):
        theta=Q(3);h=1+2*s
        theta_dot=-theta**2+3*rho/2+f**2/2
        second_order.append(theta*h+theta**2/3+2*theta_dot/3)
    assert second_order[1]-second_order[0]==-Q(14,25)
    print(json.dumps({"class":"incremental regular magnetic branch, positive dust and scalar",
          "rho0":str(rho),"bare_omega":"1","initial_scalar_rate":"1","initial_B":[str(x) for x in fields],
          "initial_shear":[str(x) for x in shears],"initial_mean_H":[1,1],
          "L":str(L),"distance_error":str(dl),"phase_and_scalar_increment_error":str(error),
          "limiting_ratio":"1","linear_term":"0","quadratic_term":"-14/25",
          "return_times":[display(x[1]) for x in measurements],
          "scalar_increments":[display(x[2]) for x in measurements],"individual_S":[display(x[0]) for x in measurements],
          "finite_R":display(ratio),"interval_method":"order-9 integral remainder bounded over an invariant short-time box"},indent=2,sort_keys=True))

if __name__=='__main__':
    main()

