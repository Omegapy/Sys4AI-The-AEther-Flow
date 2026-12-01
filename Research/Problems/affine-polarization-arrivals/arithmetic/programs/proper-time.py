"""Independent rational proper-time integration with explicit complex-disk error bounds."""
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, getcontext
from fractions import Fraction as F
from math import isqrt
import json

R = F(1, 64)
ORDER = 26
getcontext().prec = 65


def product(a, b, n):
    return sum(a[i] * b[n-i] for i in range(n + 1))


def initial_series():
    # H is transverse expansion, J is axial expansion, q=s/s*, v=1/a.
    h, j, u, q, v = ([F(x)] for x in (F(1, 2), F(11, 8), F(1, 4), 1, 1))
    for n in range(ORDER):
        theta = [2*x + y for x, y in zip(h, j)]
        derivatives = [int(n == 0) + u[n] - product(theta, h, n),
                       int(n == 0) - u[n] - product(theta, j, n),
                       -4*product(h, u, n), -product(theta, q, n),
                       -product(h, v, n)]
        for field, derivative in zip((h, j, u, q, v), derivatives):
            field.append(derivative/(n+1))

    # Solve (1-u²+4u)r² = alpha*(1-u²), r(0)=1, where r=w*/w(t).
    denominator = [int(n == 0) - product(u, u, n) for n in range(ORDER)]
    numerator = [d + 4*x for d, x in zip(denominator, u)]
    r = [F(1)]
    for n in range(1, ORDER):
        r.append(F(0))
        residual = sum(numerator[i]*product(r, r, n-i) for i in range(n+1))
        r[n] = (F(31, 15)*denominator[n] - residual)/(2*numerator[0])

    def primitive(a):
        return [F()] + [x/(i+1) for i,x in enumerate(a[:ORDER])]

    return v, primitive(q), primitive(v), primitive([product(v, r, n) for n in range(ORDER)])


def add(x, y):
    return x[0]+y[0], x[1]+y[1]


def neg(x):
    return -x[1], -x[0]


def multiply(x, y):
    vals = [a*b for a in x for b in y]
    return min(vals), max(vals)


def divide(x, y):
    assert y[0]*y[1] > 0
    return multiply(x, (1/y[1], 1/y[0]))


def sqrt_fraction(q):
    scale = 10**55
    root = isqrt(q.numerator*scale**2//q.denominator)
    return F(root, scale), F(root+1, scale)


def enclosure(series, t, bound):
    value = F()
    for c in reversed(series):
        value = value*t + c
    ratio = abs(t)/R
    assert ratio <= F(1, 4)
    error = bound*ratio**len(series)/(1-ratio)
    return value-error, value+error


def crossing(series, bound, target, t_lo, t_hi, sign):
    def residual(t):
        rec = add(enclosure(series, t, bound), neg(target))
        return rec if sign == 1 else neg(rec)
    assert residual(t_lo)[1] < 0 and residual(t_hi)[0] > 0
    for _ in range(79):
        mid = (t_lo+t_hi)/2
        lo, hi = residual(mid)
        if hi < 0:
            t_lo = mid
        elif lo > 0:
            t_hi = mid
        else:
            break
    return t_lo, t_hi


def monotone_range(series, interval, bound=2*R):
    return enclosure(series, interval[0], bound)[0], enclosure(series, interval[1], bound)[1]


def format_bounds(x, places=20):
    def outward(v, direction):
        d = Decimal(v.numerator)/Decimal(v.denominator)
        return str(d.quantize(Decimal(10)**(-places), rounding=direction))
    return [outward(x[0],ROUND_FLOOR), outward(x[1],ROUND_CEILING)]


def run():
    v, p, o, e = initial_series()
    w = sqrt_fraction(F(31,15))
    s0 = sqrt_fraction(F(3,4))
    d0 = add(w, (-1,-1))
    # Continuation on the same proper-time disk, independent of the source series in a-1.
    output = []
    for power in (10,11,12,13):
        z = -F(1,2**power)
        vi = 1/(1+z)
        te = crossing(v, F(5,4), (vi,vi), -R/4, F(0), -1)
        target = add(monotone_range(e,te), neg(multiply(w, monotone_range(o,te))))
        tr = crossing(e, 2*R, target, F(0), R/4, 1)
        pe = neg(monotone_range(p,te))
        eps = multiply(s0,pe)
        delta = divide(monotone_range(p,tr), pe)
        slope = divide(add(delta,neg(d0)),eps)
        assert delta[0] > 0 and slope[1] < 0
        output.append(dict(z=str(z), t_emission=format_bounds(te), t_arrival=format_bounds(tr),
                           epsilon=format_bounds(eps), Delta=format_bounds(delta), slope=format_bounds(slope)))
    # Direct proper-time differentiation: x_e'=1/w, x_o'=1, s'=-theta*s.
    # Deficit derivative: u'=-1/2 and (w'/w)_t = -272/465.
    # e0=|t_emit|, t_slow=(w-1)e0+tau2*e0², then epsilon=s0[e0+theta e0²/2].
    u0, h0, theta, hmag = F(1,4), F(1,2), F(19,8), F(-1,2)
    alpha0 = 1+4*u0/(1-u0*u0)
    lder = (4*(1+u0*u0)/(1-u0*u0)**2)*hmag/(2*alpha0)
    assert lder == -F(272,465)
    # tau2 = [w H0 + (-H0-lder)(1-(w-1)²)]/2
    delta2 = multiply(d0,d0)
    half=lambda a: multiply((F(1,2),F(1,2)),a)
    tau2 = half(add(multiply(w,(h0,h0)),
                multiply((-h0-lder,-h0-lder),add((1,1),neg(delta2)))))
    d1 = divide(add(tau2,neg(multiply((theta/2,theta/2),add(delta2,d0)))),s0)
    return dict(parameter="proper time",order=ORDER,radius=str(R), primitive_bound=str(2*R),
                inverse_transverse_scale_bound="5/4", D0=format_bounds(d0), D1=format_bounds(d1),
                maxwell_Delta="identically zero for equal ray primitives", cases=output)


if __name__ == "__main__":
    print(json.dumps(run(),indent=2))
