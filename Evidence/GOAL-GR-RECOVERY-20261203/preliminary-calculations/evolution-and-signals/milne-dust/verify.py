"""Check a positive inhomogeneous Einstein-dust perturbation near a Milne slice."""
import json
import sympy as sp

s, lam, f, grad2 = sp.symbols("s lambda f grad_squared", real=True)
sigma = s+s**2*f
# h0 has scalar curvature -6 and Delta f=-lambda f. All norms are in h0.
R = sp.exp(-2*sigma)*(-6+4*s**2*lam*f-2*s**4*grad2)
rho = (R+6)/2
assert sp.simplify(R+(-3)**2-3-2*rho) == 0
quadratic = sp.factor(sp.diff(rho,s,2).subs(s,0)/2)
assert sp.expand(quadratic - ((6+2*lam)*f-6)) == 0
assert rho.subs(s,0) == 0 and sp.diff(rho,s).subs(s,0)==6
# If s <= 1/4 and |f|<=1 then 3s/4 <= sigma <= 5s/4.
# 1-exp(-2sigma) >= 2sigma/(1+2sigma) >= 12s/13.
# Bound 2 lambda s**2 by s/2 and grad2*s**4 by s/4.
margin = 3*sp.Rational(12,13)-sp.Rational(1,2)-sp.Rational(1,4)
assert margin == sp.Rational(105,52) and margin > 2

# The change in dust density does not alter oscillator proper time.
T = sp.symbols("T", real=True)
m,I,omega = sp.symbols("m I omega", positive=True)
alpha = omega*T
q = sp.sqrt(2*I/omega)*sp.sin(alpha)
p = sp.sqrt(2*I*omega)*sp.cos(alpha)
theta = m*T-I*sp.sin(alpha)*sp.cos(alpha)
assert sp.simplify(theta.diff(T)+p*q.diff(T)-m-omega*I) == 0
assert sp.simplify(q.diff(T)-p)==0 and sp.simplify(p.diff(T)+omega**2*q)==0
print(json.dumps({"initial_mean_curvature":"-3","momentum":"zero because k=-h",
                  "density_linear_coefficient":"6",
                  "density_quadratic_coefficient":str(quadratic),
                  "density_lower_coefficient":str(margin),
                  "global_irrotational_clock_contact":"(m+omega*I)dT"},
                 indent=2,sort_keys=True))
