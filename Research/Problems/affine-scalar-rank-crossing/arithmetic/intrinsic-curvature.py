"""Reconstruct canonical transfer from the actual uniform-field slice curvature.

The scalar flux is a^3 phi_dot=1. For x=log a the curvature U satisfies
D U_xx + (4+2 exp(6x)) U_x + (3 k^2 exp(4x)+4-4 exp(6x)) U=0,
D=1+2 exp(6x). Recurrence coefficients are exact rational numbers.
"""
from decimal import Decimal, localcontext
from fractions import Fraction as F
from math import factorial
import json


def coefficients(k_sq, velocity_column, degree):
    value, slope = (0, 4*k_sq) if velocity_column else (4*k_sq, -4*k_sq)
    coeff = [F(value), F(slope)]
    e4 = [F(4**j, factorial(j)) for j in range(degree)]
    e6 = [F(6**j, factorial(j)) for j in range(degree)]
    d = [2*c + int(i==0) for i, c in enumerate(e6)]
    b = [2*c + 4*int(i==0) for i, c in enumerate(e6)]
    c = [3*k_sq*e4[j] + 4*int(j==0) - 4*e6[j] for j in range(degree)]
    for n in range(degree - 1):
        tail = sum(d[j]*(n-j+2)*(n-j+1)*coeff[n-j+2] for j in range(1,n+1))
        tail += sum(b[j]*(n-j+1)*coeff[n-j+1] + c[j]*coeff[n-j] for j in range(n+1))
        coeff.append(-tail / (d[0]*(n+2)*(n+1)))
    return coeff


def decimal(q):
    return Decimal(q.numerator) / Decimal(q.denominator)


def canonical(k_sq, r, coeff):
    x = decimal(r).ln()/3
    a = x.exp()
    h = ((2+decimal(r)**-2)/3).sqrt()
    eps = Decimal(3)/(1+2*decimal(r)**2)
    value = sum(decimal(c)*x**j for j,c in enumerate(coeff))
    slope = sum(j*decimal(c)*x**(j-1) for j,c in enumerate(coeff) if j)
    scale = decimal(4*k_sq)
    return value/(scale*h), a*(slope+eps*value)/scale


def summary():
    rows=[]
    with localcontext() as ctx:
        ctx.prec=60
        for k in (F(1,4), F(2), F(3)):
            q=k*k
            both=[coefficients(q,j,48) for j in (False,True)]
            local=[]
            for i,cf in enumerate(both):
                u,ux,uxx=cf[0],cf[1],2*cf[2]
                v0,v1=(1,0) if i==0 else (0,1)
                # At the crossing H=1, dH/dt=-1, d²H/dt²=6, a=1.
                udot=ux
                uddot=uxx-ux
                vddot=uddot/(4*q)-6*v0+2*v1
                vsecond=vddot+v1
                assert vsecond==-(q+3)*v0
                local.append(dict(U=str(u),U_dot=str(udot),U_double_dot=str(uddot),v_conformal_second=str(vsecond)))
            checks=[]
            for r in (F(3,4),F(4,3)):
                low=[y for cf in both for y in canonical(q,r,cf[:33])]
                high=[y for cf in both for y in canonical(q,r,cf)]
                error=max(abs(a-b) for a,b in zip(low,high,strict=True))
                det=high[0]*high[3]-high[1]*high[2]
                assert error<Decimal('1e-21') and abs(det-1)<Decimal('1e-32')
                checks.append(dict(r=str(r),transfer_order="X,Xprime,Y,Yprime",transfer=[str(v) for v in high],
                                   difference_degrees_32_48=str(error),Wronskian_residual=str(abs(det-1))))
            rows.append(dict(k=str(k),crossing=local,endpoints=checks))
    return dict(derivation="Transform the reduced curvature equation to U=4 k^2 R/a^2. The fixed background flux gives U=4 k^2 H v. Solve the resulting logarithmic-scale-factor equation by a rational Taylor recurrence, then reconstruct v and its conformal derivative.",rows=rows)


if __name__ == "__main__":
    print(json.dumps(summary(),indent=2,sort_keys=True))
