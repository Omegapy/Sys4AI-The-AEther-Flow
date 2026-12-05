"""Verify two physical electromagnetic modes of a parity-even quartic control law."""
import json
import sympy as sp

lam,gamma,B0=sp.symbols("lambda gamma B0",positive=True)
E=sp.Matrix(sp.symbols("Ex Ey Ez",real=True))
B=sp.Matrix(sp.symbols("Bx By Bz",real=True))
law=lam*(E.dot(E)-B.dot(B))/2+gamma*E.dot(B)**2
background=dict(zip([*E,*B],[0,0,0,0,0,B0]))
eps=sp.hessian(law,tuple(E)).subs(background)
magnetic= -sp.hessian(law,tuple(B)).subs(background)
cross=sp.Matrix(3,3,lambda i,j:sp.diff(law,E[i],B[j]).subs(background))
ex=lam+2*gamma*B0**2
assert eps==sp.diag(lam,lam,ex) and magnetic==lam*sp.eye(3) and cross==sp.zeros(3)
t=sp.symbols("t",real=True)
sin=2*t/(1+t**2)
cos=(1-t**2)/(1+t**2)
n=sp.Matrix([sin,0,cos])
assert sp.factor(n.dot(n)-1)==0
v2=cos**2+lam*sin**2/ex
for e,speed in [(sp.Matrix([0,1,0]),1),(sp.Matrix([ex*cos,0,-lam*sin]),v2)]:
    assert sp.factor(n.dot(eps*e))==0
    residual=(speed*eps*e-lam*(e-n*n.dot(e))).applyfunc(sp.factor)
    assert residual==sp.zeros(3,1)
assert sp.factor(1-v2-2*gamma*B0**2*sin**2/ex)==0
assert sp.factor(v2.subs(t,1)-lam/ex)==0
assert sp.factor(v2.subs(t,0)-1)==0
test=sp.factor(v2.subs(t,1).subs({lam:1,gamma:sp.Rational(1,8),B0:1}))
assert test==sp.Rational(4,5)
print(json.dumps({
    "constitutive_em_scalar":"lambda (E^2-B^2)/2 + gamma (E dot B)^2",
    "background":"E=0, B directed along z; lambda>0, gamma>0",
    "electric_response":["lambda","lambda","lambda+2 gamma B^2"],
    "magnetic_response":"lambda identity","linear_magnetoelectric_response":"zero",
    "physical_speeds_squared":["1","cos(theta)^2+lambda sin(theta)^2/(lambda+2 gamma B^2)"],
    "perpendicular_example":str(test),
    "scope":"Both gauge-transverse displacement modes solve the symbol and have real positive speeds and positive quadratic energies around this magnetic class. This control checks a different optical law outside the affine interpolation."
},indent=2))
