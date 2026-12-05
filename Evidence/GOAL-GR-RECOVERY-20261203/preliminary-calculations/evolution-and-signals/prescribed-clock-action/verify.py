"""Check the allowed and forbidden prescribed oscillator profiles on one dust target."""
import json
import sympy as sp

x,y,z,t = sp.symbols("x y z t", real=True)
I0, scale, mass, omega, eps = sp.symbols("I0 a m omega epsilon", positive=True)
B = sp.Function("B")(x)
action = I0+scale*B
mu = mass+omega*action
slope = mu/scale+omega*B
phase0 = -slope*y
potential0 = (action*slope-mu*B)*y
for var,component in [(x,0),(y,B),(z,0)]:
    contact = sp.diff(potential0,var)+action*sp.diff(phase0,var)+mu*component
    assert sp.simplify(contact) == 0
phase = omega*t + phase0
psi = mass*t + potential0
assert sp.simplify(sp.diff(psi,t)+action*sp.diff(phase,t)-mu)==0

# Check p dq = I d alpha + d(I sin alpha cos alpha) for both independent
# variables before evaluating it on the candidate fields.
I, alpha = sp.symbols("I alpha", positive=True)
q = sp.sqrt(2*I/omega)*sp.sin(alpha)
p = sp.sqrt(2*I*omega)*sp.cos(alpha)
for var in (I,alpha):
    residual = p*sp.diff(q,var) - I*sp.diff(alpha,var) - sp.diff(I*sp.sin(alpha)*sp.cos(alpha),var)
    assert sp.trigsimp(residual)==0

# Vorticity of the exact constrained torus data already specified in the study.
energy = 3-sp.cos(x)**2/64
momentum_y = -sp.sin(x)/8
spatial_w = momentum_y/sp.sqrt(energy**2-momentum_y**2)
vorticity = sp.simplify(sp.diff(spatial_w,x).subs(x,0))
assert vorticity == -sp.Rational(8,191)
# With B_slice = w(x)dy the coefficient of dI wedge dB_slice is I_z w'.
allowed = sp.diff(action,z)*vorticity
forbidden = sp.diff(I0+eps*z,z)*vorticity
assert allowed==0 and forbidden==-8*eps/191
print(json.dumps({"vorticity_at_origin":str(vorticity),
                  "permitted_profile":"I0 + a*w(x)",
                  "permitted_contact_spatial_residual":[0,0,0],
                  "forbidden_profile":"I0 + epsilon*z",
                  "forbidden_three_form_coefficient":str(forbidden)},
                 indent=2,sort_keys=True))
