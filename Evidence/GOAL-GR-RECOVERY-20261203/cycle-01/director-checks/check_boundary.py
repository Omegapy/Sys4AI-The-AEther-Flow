"""Exact boundary controls for the four-dimensional affine dust model."""
import json
from fractions import Fraction
from math import isqrt

import sympy as sp

a, b, e, mu = sp.symbols("a b epsilon mu", positive=True)
S = sp.Matrix([[3,1,0,1],[1,4,1,0],[0,1,3,1],[1,0,1,4]])
v = sp.Matrix([2,1,0,1])
assert S.is_positive_definite

def affine(K, J):
    volume = sp.sqrt(K.det())
    W = (J.T*K*J)[0]
    s = mu**2*W/(4*volume)
    pi = s*(K.inv()-2*J*J.T/W)
    g = sp.sqrt(-pi.det())*pi.inv()
    return -s, pi, g

baseline = affine(S,v)
scaled = affine(a*S,b*v)
for before,after,weight in zip(baseline,scaled,(b**2/a,b**2/a**2,b**2/a**2)):
    assert sp.simplify(after-weight*before)==0*before
endpoints = []
for aval, bval in [(e,e), (e**2,e), (e**3,e)]:
    ratio = sp.simplify((scaled[0]/baseline[0]).subs({a:aval,b:bval}))
    endpoints.append(str(sp.limit(ratio,e,0,dir="+")))
assert endpoints == ["0","1","oo"]

def timelike_norm(J):
    value = J[0]**2 - sum(x*x for x in J[1:])
    root = isqrt(value)
    assert root*root == value
    return Fraction(root)

j1, j2 = (5,3,0,0),(5,-3,0,0)
additivity_gap=timelike_norm([x+y for x,y in zip(j1,j2)]) - timelike_norm(j1) - timelike_norm(j2)
assert additivity_gap == 2

print(json.dumps({"off_shell_ratio_limits":endpoints,
    "curves_for_K_and_J":["(e S,e v)","(e² S,e v)","(e³ S,e v)"],
    "one_sided_directional_derivative_additivity_gap_for_dust_norm":str(additivity_gap),
    "scope":"The joint affine action on its full positive-K, nonzero-J cone and the unrestricted timelike directions of the dual dust norm. Paths here make no field-equation claim."},indent=2))
