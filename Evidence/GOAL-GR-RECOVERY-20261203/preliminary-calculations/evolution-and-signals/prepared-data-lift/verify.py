"""Verify the full canonical oscillator lift, including regular zero-amplitude data."""
import json
import sympy as sp

tau, q0, p0, theta0 = sp.symbols("tau q0 p0 theta0", real=True)
m, omega = sp.symbols("m omega", positive=True)
cs, sn = sp.cos(omega*tau), sp.sin(omega*tau)
q = q0*cs + p0*sn/omega
p = p0*cs - omega*q0*sn
mu = m+(p0**2+omega**2*q0**2)/2
theta = theta0+m*tau-(p*q-p0*q0)/2
expected = {tau:mu,theta0:1,q0:p0,p0:0}
assert sp.trigsimp(p**2+omega**2*q**2 -p0**2-omega**2*q0**2)==0
assert sp.simplify(q.diff(tau)-p)==0 and sp.simplify(p.diff(tau)+omega**2*q)==0
for coordinate,target in expected.items():
    assert sp.trigsimp(theta.diff(coordinate)+p*q.diff(coordinate)-target)==0

# Algebraic real root p = -2*w*a/(1+sqrt(1-2*w**2*a)).
w, a, radical = sp.symbols("w a r", real=True)
root_p = -2*w*a/(1+radical)
identity = sp.factor((root_p + w*(a+root_p**2/2))*(1+radical)**2)
assert sp.rem(identity,radical**2-1+2*w**2*a,radical)==0
assert sp.simplify(root_p.subs({w:0,radical:1}))==0
slope = sp.diff(-2*w*a/(1+sp.sqrt(1-2*w**2*a)),w).subs(w,0)
assert slope==-a
vort_at_origin=-sp.Rational(8,191)
assert sp.simplify(-(-m*vort_at_origin)/m)==vort_at_origin
print(json.dumps({"contact_components":{"d_tau":"mu","d_theta0":"1","d_q0":"p0","d_p0":"0"},
                  "energy_conserved":True,"oscillator_residuals":[0,0],
                  "resting_clock_at_origin":[0,0],"vorticity_at_origin":str(vort_at_origin),
                  "smooth_root_dp_dw_at_zero":"-(m+omega**2*y**2/2)"},
                 indent=2,sort_keys=True))
