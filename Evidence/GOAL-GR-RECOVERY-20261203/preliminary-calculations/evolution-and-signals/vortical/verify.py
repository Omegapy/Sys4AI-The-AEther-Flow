"""Check the local variable-action clock lift and a vortical constrained torus datum."""
import json
import sympy as sp

I, omega, m = sp.symbols("I omega m", positive=True)
alpha, tau, U, W = sp.symbols("alpha tau U W", real=True)
p = sp.sqrt(2*I*omega)*sp.cos(alpha)
q = sp.sqrt(2*I/omega)*sp.sin(alpha)
mu = m + omega*I
exact_term = I*sp.sin(alpha)*sp.cos(alpha)
for coord, except_exact in [(I,0),(alpha,I)]:
    assert sp.trigsimp(p*q.diff(coord)-exact_term.diff(coord)-except_exact) == 0
assert sp.trigsimp((p**2+omega**2*q**2)/2-omega*I) == 0
assert sp.trigsimp(omega*q.diff(alpha)-p) == 0
assert sp.trigsimp(omega*p.diff(alpha)+omega**2*q) == 0
# theta=m alpha/omega - W - I sin(alpha) cos(alpha), alpha=omega(tau-U).
theta = m*alpha/omega-W-exact_term
contact = [sp.trigsimp(theta.diff(coord)+p*q.diff(coord)) for coord in (I,alpha,W)]
assert contact[0]==0 and sp.simplify(contact[1]-mu/omega)==0 and contact[2]==-1
# Independent one-form coefficients for d(tau), dU and dW with B=dU+(1/mu)dW.
transformed = sp.Matrix([omega*contact[1],-omega*contact[1],contact[2]])
assert (transformed-sp.Matrix([mu,-mu,-1])).applyfunc(sp.simplify) == sp.zeros(3,1)

x, y, z = coords = sp.symbols("x y z", real=True)
a = sp.Rational(1,8)
# Unit flat spatial metric, K=-identity plus the symmetric xy component.
k = -sp.eye(3)
k[0,1]=k[1,0]=a*sp.cos(x)
energy = sp.factor((sp.trace(k)**2-sp.trace(k*k))/2)
momentum = sp.Matrix([sum(k[j,i].diff(coords[j]) for j in range(3))-sp.trace(k).diff(coords[i]) for i in range(3)])
assert sp.trigsimp(energy-(3-a**2*sp.cos(x)**2))==0
assert momentum == sp.Matrix([0,-a*sp.sin(x),0])
vel = momentum[1]/energy
rho = sp.factor(energy*(1-vel**2))
assert sp.factor(rho/(1-vel**2)-energy)==0
assert sp.factor(rho*vel/(1-vel**2)-momentum[1])==0
energy_lower=3-a**2
velocity_upper=a/energy_lower
assert energy_lower==sp.Rational(191,64) and velocity_upper==sp.Rational(8,191)
assert velocity_upper**2/(1-velocity_upper**2) < sp.Rational(1,16)**2
spatial_one_form = vel/sp.sqrt(1-vel**2)
twist = sp.simplify(sp.diff(spatial_one_form,x).subs(x,0))
assert twist == -sp.Rational(8,191)
# Explicit local decomposition near the regular mark: W=y, U=-y/2,
# v_C=1/2+B_y; m=1 gives v_C in (0,1/m) because |B_y|<1/16.
clebsch_v = sp.Rational(1,2)+spatial_one_form
assert sp.simplify(-sp.Rational(1,2) + clebsch_v-spatial_one_form)==0
assert sp.simplify((1/clebsch_v)/2 - 1 + spatial_one_form/clebsch_v)==0
print(json.dumps({
    "contact_in_action_angle_coordinates": ["0", "mu/omega", "-1"],
    "clock_and_number_relation": "chi=-mu u_flat, alpha_dot=omega and I is advected; J=V rho u/mu",
    "initial_data": "flat T^3, k=-identity with additional symmetric k_xy=cos(x)/8, neutral dust, F=0, dphi=0, kappa=1",
    "normal_energy_lower_bound":str(energy_lower),
    "physical_velocity_upper_bound":str(velocity_upper),
    "Einstein_constraints":["0","0","0","0"],
    "pullback_du_flat_xy_at_x_zero":str(twist),
    "explicit_local_labels":"U=-y/2, W=y, v_C=1/mu=1/2+(u_flat)_y; m=1 and positive oscillator action",
    "fixed_action_control":"When I is constant across the patch chi is closed. The nonzero vorticity at the mark then rules out a fixed-action lift.",
    "scope":"Positive-density, smooth, geodesic, single-stream dust on a regular local chart. The rank-two construction permits varying action per particle. Global labels and vorticity rank-change patches need separate evidence."
},indent=2))
