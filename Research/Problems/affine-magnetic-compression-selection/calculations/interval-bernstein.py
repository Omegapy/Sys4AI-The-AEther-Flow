"""Bernstein certificates for the squared normalized axial rate on a rectangle."""
from fractions import Fraction
from math import comb
import json
import sympy as sp

P, eta = sp.symbols("P eta")
z = 2*(P**2-1)/(1+P**2)**2
f = (1-eta)*4*P**3/(1+P**2)**2 + eta*(1+z)
fz = (1-eta)*P+eta
fzz = (1-eta)*(1+P**2)**3/(4*P*(3-P**2))
D = sp.factor(f-2*z*fz)
M = sp.factor(f-z*fz)
S = sp.factor(1 + z*fz/(4*f) + 3*z*(fz+2*z*fzz)/(4*D))
regular = sp.factor((-z*fzz/M - fz/(4*f)+(fz+2*z*fzz)/(4*D))/(eta*z))
R2 = sp.factor(regular**2*D**3/(f*S**2))


def coefficients(poly, width):
    left = Fraction(1)
    data=sp.Poly(poly,P,eta)
    m,n=map(int,data.degree_list())
    table=[[Fraction(0) for _ in range(n+1)] for _ in range(m+1)]
    for (i,j),c in data.terms():
        for k in range(i+1):
            table[k][j] += Fraction(c)*comb(i,k)*left**(i-k)*width**k
    b=[[sum(table[k][j]*Fraction(comb(i,k),comb(m,k)) for k in range(i+1)) for j in range(n+1)] for i in range(m+1)]
    return [[sum(b[i][l]*Fraction(comb(j,l),comb(n,l)) for l in range(j+1)) for j in range(n+1)] for i in range(m+1)]


def certify(label,quantity,width=Fraction(1,4)):
    numerator,denominator=sp.fraction(sp.factor(quantity))
    if denominator.subs({P:1,eta:0})<0:
        numerator,denominator=-numerator,-denominator
    checks=[]
    for name,part in [('numerator',numerator),('denominator',denominator)]:
        coeff=coefficients(part,width)
        values=[v for row in coeff for v in row]
        if min(values)<=0:
            raise AssertionError((label,name,'coefficient',min(values)))
        checks.append({'part':name,'P_degree':len(coeff)-1,'eta_degree':len(coeff[0])-1,
                       'minimum_Bernstein_coefficient':str(min(values))})
    return {'positive_rational_function':label,'P_upper':str(1+width),'certificate':checks}


if __name__=="__main__":
    lower=sp.Rational(1,8);upper=sp.Rational(3,4)
    rows=[certify('physical derivative divided by eta*z',regular),
          certify('squared normalized growth minus 1/64',R2-lower**2),
          certify('9/16 minus squared normalized growth',upper**2-R2),
          certify('squared normalized growth above the tighter affine-candidate lower bound',R2-sp.Rational(2688,15125)**2,Fraction(1,6)),
          certify('squared normalized growth below the tighter affine-candidate upper bound',sp.Rational(24,47)**2-R2,Fraction(1,6))]
    print(json.dumps({'method':'Exact power-to-Bernstein conversion on each indicated rectangle with 0<=eta<=1. Every basis weight is nonnegative and they sum to one, including all endpoints.',
                      'covered_quantity':'R=-c_parallel^2/(eta*b^2) on eta,b>0, continuously normalized to the rectangle boundary.',
                      'certificates':rows},indent=2,sort_keys=True))
