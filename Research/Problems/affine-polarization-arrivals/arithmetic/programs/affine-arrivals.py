"""Exact rational Taylor enclosures for a finite polarized-front experiment.

Run with Python 3.9 or newer. Only the standard library is used.
The independent variable is z=a-1, the transverse expansion since the crossing.
"""
from fractions import Fraction as Q
from math import isqrt
import json

N = 28
RADIUS = Q(1, 256)
UNIT = [Q(1)] + [Q(0)] * (N - 1)
A = UNIT.copy()
A[1] = Q(1)


def add(*args):
    return [sum(x) for x in zip(*args)]


def scale(p, c):
    return [c * x for x in p]


def mul(p, q):
    return [sum(p[i] * q[k-i] for i in range(k + 1)) for k in range(min(len(p), len(q)))]


def inv(p):
    r = [1 / p[0]]
    for k in range(1, len(p)):
        r.append(-sum(p[i] * r[k-i] for i in range(1, k+1)) / p[0])
    return r


def root_one(p):
    assert p[0] == 1
    r = [Q(1)]
    for k in range(1, len(p)):
        r.append((p[k] - sum(r[i]*r[k-i] for i in range(1, k)))/2)
    return r


def integral(p):
    return [Q(0)] + [v / (i + 1) for i, v in enumerate(p)]


def value(p, z):
    y = Q(0)
    for c in reversed(p):
        y = y*z + c
    return y


def sqrt_bounds(x, places=45):
    factor = 10**places
    lower = isqrt(x.numerator * factor**2 // x.denominator)
    if lower**2 * x.denominator == x.numerator * factor**2:
        return Q(lower, factor), Q(lower, factor)
    return Q(lower, factor), Q(lower+1, factor)


def polynomial_bounds(p, z):
    # Picard disk and the bound |P|,|O|,|E|<=2 rho are proved in the paper.
    ratio = abs(z)/RADIUS
    assert ratio <= Q(1,4)
    error = 2 * RADIUS * ratio**(len(p))/(1-ratio)
    mid = value(p, z)
    return mid-error, mid+error


def times_intervals(x, y):
    return min(a*b for a in x for b in y), max(a*b for a in x for b in y)


def subtract(x, y):
    return x[0]-y[1], x[1]-y[0]


def quotient(x, y):
    assert y[0]*y[1] > 0
    return times_intervals(x, (1/y[1], 1/y[0]))


def display(x, digits=18):
    # Outward rounding in base ten, including signed values.
    def formatted(n):
        return ("-" if n<0 else "") + str(abs(n)//10**digits) + "." + str(abs(n)%10**digits).zfill(digits)
    low = (x[0]*10**digits).__floor__()
    high = (x[1]*10**digits).__ceil__()
    return [formatted(low), formatted(high)]


def background():
    inverse_a = inv(A)
    inverse_a2 = mul(inverse_a, inverse_a)
    u = scale(mul(inverse_a2, inverse_a2), Q(1,4))
    W = [Q(1,4)]
    S = [Q(3,4)]
    for k in range(N-1):
        n = k+1
        wdot = mul(add(UNIT[:n], u[:n], scale(W,-3), scale(S,Q(-1,2))), inverse_a[:n])
        sdot = scale(mul(mul(mul(add(scale(W,3),UNIT[:n],u[:n],scale(S,Q(1,2))), S), inv(W)), inverse_a[:n]), -1)
        W.append(wdot[k]/n)
        S.append(sdot[k]/n)
    # P=(phi-phi*)/sqrt(3), O=distance_ordinary/2.
    P = integral(mul(root_one(scale(mul(S,inv(W)),Q(1,3))),inverse_a))
    Oprime = mul(inverse_a2, inv(root_one(scale(W,4))))
    O = integral(Oprime)
    return u, W, S, P, Oprime, O


def optical_primitive(u, Oprime, coupling):
    denom = add(UNIT,scale(mul(u,u),-1))
    alpha_inverse = mul(denom,inv(add(denom,scale(u,4*coupling))))
    alpha_star = 1+Q(16,15)*coupling
    E = integral(mul(Oprime,root_one(scale(alpha_inverse,alpha_star))))
    return alpha_star,E


def observe(z_emission, coupling):
    u,W,S,P,Oprime,O = background()
    alpha,E = optical_primitive(u,Oprime,coupling)
    if not coupling:
        assert E == O
        return {'identical_everywhere': True}
    n = sqrt_bounds(alpha)
    target = subtract(polynomial_bounds(E,z_emission),times_intervals(n,polynomial_bounds(O,z_emission)))
    # E grows strictly with z on the real interval.
    lo,hi=Q(0),-z_emission
    assert polynomial_bounds(E,lo)[1]<target[0] and polynomial_bounds(E,hi)[0]>target[1]
    for _ in range(50):
        mid=(lo+hi)/2
        v=polynomial_bounds(E,mid)
        if v[1]<target[0]:lo=mid
        elif v[0]>target[1]:hi=mid
        else:break
    Pe=polynomial_bounds(P,z_emission)
    minus_Pe=(-Pe[1],-Pe[0])
    Pr=(polynomial_bounds(P,lo)[0],polynomial_bounds(P,hi)[1])
    eps=times_intervals(sqrt_bounds(Q(3)),minus_Pe)
    delta=quotient(Pr,minus_Pe)
    d0=(n[0]-1,n[1]-1)
    slope=quotient(subtract(delta,d0),eps)
    assert Pr[0]>0 and delta[0]>0 and slope[1]<0
    return {'z_e':str(z_emission),'epsilon':display(eps),'z_at_parallel_arrival':display((lo,hi)),
            'Delta':display(delta),'finite_slope':display(slope),'Taylor_degree':N}


def optical_derivative_coefficients():
    # Analytic scalar-time derivation uses w=sqrt(alpha), G=(as)^-1.
    # d1 = w/(2 sqrt(3))*[15/4*(1-w)+544/465*(2-w)].
    w = sqrt_bounds(Q(31,15));sqrt3=sqrt_bounds(Q(3))
    a=times_intervals((Q(15,4),Q(15,4)),(1-w[1],1-w[0]))
    b=times_intervals((Q(544,465),Q(544,465)),(2-w[1],2-w[0]))
    d1=quotient(times_intervals(w,(a[0]+b[0],a[1]+b[1])),(2*sqrt3[0],2*sqrt3[1]))
    d0=(w[0]-1,w[1]-1)
    return d0,d1


def finite_field_checks():
    # Integer/rational checks use the two gauge-transverse polarizations directly.
    for kx,kz in ((1,0),(0,3),(3,4),(-2,5)):
        k2=kx*kx+kz*kz
        for alpha in (Q(1),Q(31,15)):
            # Physical squared speeds stay positive. The extraordinary electric
            # vector (alpha*kz,0,-kx) obeys k.eps.E=0; test its two source rows.
            w2=Q(kz*kz)+Q(kx*kx)/alpha
            assert (w2-kz*kz)*alpha*kz-kx*kx*kz==0
            assert kx*kz*alpha*kz+(alpha*w2-kx*kx)*(-kx)==0
            assert 0 < w2 <= k2 and kx*alpha*kz+kz*alpha*(-kx)==0
            # Ordinary electric axis is y; w2_o=k2.
            assert k2-kx*kx-kz*kz==0
    return True


if __name__ == '__main__':
    d0,d1=optical_derivative_coefficients()
    rows=[observe(Q(-1,2**k),1) for k in (10,11,12,13)]
    slopes=[tuple(map(Q,row['finite_slope'])) for row in rows]
    # Each validated finite-path slope approaches the analytic coefficient
    # in this specified sequence. The analytic argument establishes the limit.
    errs=[max(abs(x-y) for x in s for y in d1) for s in slopes]
    assert all(errs[i+1]<Q(51,100)*errs[i] for i in range(len(errs)-1))
    checks={'maxwell':observe(Q(-1,1024),0),'physical_polarizations':finite_field_checks(),
            'D0':display(d0),'D1':display(d1),'finite_arrivals':rows}
    print(json.dumps(checks,indent=2,sort_keys=True))
