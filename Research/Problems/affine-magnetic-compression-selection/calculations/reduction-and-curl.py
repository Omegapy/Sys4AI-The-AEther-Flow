"""Recompute the second edition's momentum, Legendre, curl and fixed-action controls."""
import json
import sympy as sp

q = sp.Rational
x = sp.symbols("x0:4", positive=True)
b, mu, coupling = sp.symbols("b mu coupling", positive=True)
root_det = sp.sqrt(sp.prod(x))
f = sp.Function("f")
z = b*x[1]
density = -x[0]*f(z)/(2*root_det)
D = f(z)-2*z*sp.diff(f(z),x[1])/b
diagonal = tuple(4*sp.diff(density,i) for i in x)
target = (-f(z)/root_det, x[0]*D/(root_det*x[1]),
          x[0]*f(z)/(root_det*x[2]), x[0]*f(z)/(root_det*x[3]))
assert all(sp.simplify(observed-wanted)==0 for observed,wanted in zip(diagonal,target))
fixed_curvature_z = coupling/mu**2
kinetic = mu**2*f(fixed_curvature_z)
assert sp.simplify(sp.diff(kinetic,mu)/(2*mu) -
                   (f(fixed_curvature_z)-coupling*sp.diff(f(fixed_curvature_z),coupling)))==0

# Exact positive-definite nondiagonal seed and independent current.
Y = sp.Matrix([[4,1,0,0],[1,3,0,0],[0,0,5,1],[0,0,1,2]])
J = sp.Matrix([2,1,0,0])
S = (J.T*Y*J)[0]
sigma = sp.sqrt(Y.det())
pi = S/(4*sigma)*(Y.inv()-2*J*J.T/S)  # mu=1
metric = sp.sqrt(-pi.det())*pi.inv()
seed = -S/(4*sigma)
assert sp.simplify(-((J.T*metric*J)[0])-S**2/(4*Y.det()))==0
assert sp.simplify((pi*Y).trace()/2+seed)==0
assert sp.simplify(-2*seed-sp.sqrt(-((J.T*metric*J)[0])))==0

k = sp.Matrix([3,4,0])
v = sp.Matrix([-4,3,0])
assert k.dot(v)==0
cross_squared = k.cross(k.cross(v))
differential_squared = -cross_squared
evolution = -differential_squared
assert cross_squared == -k.dot(k)*v
assert differential_squared == k.dot(k)*v and evolution == -k.dot(k)*v
fixed_fields = (q(1,4),q(1,3))
ratios = [1+2*B**2 for B in fixed_fields]  # lambda=gamma=rho=1
assert [1/r for r in ratios]==[q(8,9),q(9,11)] and ratios[1]-ratios[0]==q(7,72)
print(json.dumps({"four_momentum_residuals":[0]*4,"fixed_source_mass_derivative_residual":0,
                  "exact_legendre_seed_control":{"mu":1,"Y":Y.tolist(),"J":list(J),
                          "norm_and_Euler_residuals":[0,0,0]},
                  "k":list(k),"transverse":list(v),"real_cross_squared":list(cross_squared),
                  "differential_curl_squared":list(differential_squared),"maxwell_time_operator":list(evolution),
                  "fixed_constants":{"lambda":1,"gamma":1,"rho":1},"fields":list(map(str,fixed_fields)),
                  "extraordinary_squared_speeds":[str(1/r) for r in ratios],"squared_ratio_difference":"7/72"},
                 indent=2,default=lambda n:int(n) if n.is_Integer else str(n)))
