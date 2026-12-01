"""Bound two comoving ray intersections in scalar-proportional volume time with exact arithmetic."""

from fractions import Fraction as F
from math import isqrt
import json

DEGREE = 32
DISC = F(1,16)
INTERVAL = F(1,64)


def product(a, b, k):
    return sum(a[j]*b[k-j] for j in range(k+1))


def exp_coefficient(argument, prior, k):
    if not k:
        return F(1)
    return sum(j*argument[j]*prior[k-j] for j in range(1,k+1))/k


def exponential(argument):
    answer=[]
    for k in range(len(argument)):
        answer.append(exp_coefficient(argument,answer,k))
    return answer


def series():
    # y=ln(a), z=ln(b), τ=(φ-φ*)/p and dt=a²b dτ.
    y=[F(0),F(1,2)];z=[F(0),F(11,8)];volume=[];axial=[]
    for k in range(DEGREE-1):
        volume.append(exp_coefficient([4*m+2*n for m,n in zip(y,z)],volume,k))
        axial.append(exp_coefficient([2*n for n in z],axial,k))
        factor=(k+1)*(k+2)
        y.append((volume[k]+axial[k]/4)/factor);z.append((volume[k]-axial[k]/4)/factor)
    size=exponential(y)
    ordinary_rate=exponential([m+n for m,n in zip(y,z)])
    u=[f/4 for f in exponential([-4*m for m in y])]
    numerator=[F(k==0)-product(u,u,k) for k in range(DEGREE+1)]
    denominator=[n+4*k for n,k in zip(numerator,u)]
    v=[];c=[]
    for k in range(DEGREE+1):
        v.append((numerator[k]-sum(denominator[j]*v[k-j] for j in range(1,k+1)))/denominator[0])
        c.append(F(1) if k==0 else (v[k]/v[0]-sum(c[j]*c[k-j] for j in range(1,k)))/2)
    assert v[0]==F(15,31)
    ordinary=[F(0)]+[ordinary_rate[k-1]/k for k in range(1,DEGREE+1)]
    slow=[F(0)]+[product(ordinary_rate,c,k-1)/k for k in range(1,DEGREE+1)]
    return size,ordinary,slow


def root_bounds(a):
    unit=1<<160
    n=isqrt(a.numerator*unit**2//a.denominator)
    return (F(n,unit),F(n+1,unit))


def multiply(a,b):
    x=[v*w for v in a for w in b]
    return min(x),max(x)


def divide(a,b):
    assert b[0]>0
    return multiply(a,(1/b[1],1/b[0]))


def bounds(coefficients,t):
    assert abs(t)<=INTERVAL
    polynomial=F(0)
    for coeff in reversed(coefficients):
        polynomial=polynomial*t+coeff
    q=abs(t)/DISC
    tail=2*q**(DEGREE+1)/(1-q)
    return polynomial-tail,polynomial+tail


def rounded(lo,hi):
    scale=1<<115
    return F((lo*scale).__floor__(),scale),F((hi*scale).__ceil__(),scale)


def crossing(curve, target, lo, hi):
    assert curve(lo)[1]<target[0] and curve(hi)[0]>target[1]
    for _ in range(94):
        m=(lo+hi)/2
        low,high=curve(m)
        if high<target[0]:
            lo=m
        elif low>target[1]:
            hi=m
        else:
            # Each of the three real curves has derivative at least 1/3 on the interval.
            return rounded(max(lo,m-3*max(F(0),high-target[0])),min(hi,m+3*max(F(0),target[1]-low)))
    return lo,hi


def rescale_monotone(curve,interval):
    return curve(interval[0])[0],curve(interval[1])[1]


def out(value):
    # A decimal pair rounded outwards, with every digit certified by the rational bounds.
    digits=21;unit=10**digits
    left=(value[0]*unit).__floor__();right=(value[1]*unit).__ceil__()
    def fmt(n):
        mag=abs(n)
        return ("-" if n<0 else "")+str(mag//unit)+"."+str(mag%unit).zfill(digits)
    return [fmt(left),fmt(right)]


if __name__=='__main__':
    size,g,slow=series()
    c=root_bounds(F(15,31)); p=root_bounds(F(3,4)); ratio=root_bounds(F(31,15))
    d0=(ratio[0]-1,ratio[1]-1)
    A=lambda t:bounds(size,t)
    G=lambda t:bounds(g,t)
    S=lambda t:multiply(c,bounds(slow,t))
    def event(em):
        s,gf=rescale_monotone(S,em),rescale_monotone(G,em)
        target=(s[0]-gf[1],s[1]-gf[0])
        arrive=crossing(S,target,F(0),INTERVAL)
        delta=divide(arrive,(-em[1],-em[0]))
        eps=multiply(p,(-em[1],-em[0]))
        slope=divide((delta[0]-d0[1],delta[1]-d0[0]),eps)
        a_at=rescale_monotone(A,arrive)
        return {'epsilon':out(eps),'Delta':out(delta),'finite_slope':out(slope),
                'z_at_parallel_arrival':out((a_at[0]-1,a_at[1]-1))}
    expansion={}
    for z_e in (F(-1,1024),F(-1,2048),F(-1,4096),F(-1,8192)):
        em=crossing(A,(1+z_e,1+z_e),-INTERVAL,F(0))
        expansion[str(z_e)]=event(em)
    labels={}
    for eps in map(F,('0.008','0.004','0.002','0.001','0.0005','0.00025','0.01')):
        em=divide((-eps,-eps),p)
        labels[str(eps)]=event(em)
    print(json.dumps({'status':'passed','parameter':'scalar-proportional volume time','degree':DEGREE,
        'certified_complex_disk':'1/16','real_search_interval':'[-1/64,1/64]',
        'emission_from_expansion':expansion,'emission_from_scalar_offset':labels,
        'assumptions':'Exact ray equations conditional on both constrained physical polarizations. The Cauchy tail and monotonicity proof apply to the local interval.'},indent=2,sort_keys=True))
