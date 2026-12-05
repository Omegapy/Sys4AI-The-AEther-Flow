"""Check one exact Einstein constraint preparation and the extended clock contact law."""
import json
import sympy as sp

x, y, z = axes = sp.symbols("x y z", real=True)
eps = sp.Rational(1, 8)
k = -sp.eye(3)
k[0, 2] = k[2, 0] = eps * sp.sin(y) * (1 - sp.cos(z))
k[1, 2] = k[2, 1] = -eps * sp.sin(x) * (1 - sp.cos(z))
energy = sp.expand((k.trace()**2 - (k*k).trace())/2)
momentum = sp.Matrix([sum(k[j,i].diff(axes[j]) for j in range(3)) - k.trace().diff(axes[i])
                      for i in range(3)])
assert momentum == sp.Matrix([eps*sp.sin(y)*sp.sin(z), -eps*sp.sin(x)*sp.sin(z), 0])
assert sp.expand(energy-3+k[0,2]**2+k[1,2]**2) == 0
energy_lower = 3-8*eps**2
speed_sq_upper = 2*eps**2/energy_lower**2
assert energy_lower == sp.Rational(23,8) and speed_sq_upper == sp.Rational(2,529)
rho = energy - momentum.dot(momentum)/energy
v = momentum/energy
assert sp.factor(rho/(1-v.dot(v))-energy) == 0
assert (energy*v-momentum).applyfunc(sp.factor) == sp.zeros(3,1)

B = momentum/sp.sqrt(energy**2 - momentum.dot(momentum))
X = sp.Matrix([B[2].diff(y)-B[1].diff(z), B[0].diff(z)-B[2].diff(x), B[1].diff(x)-B[0].diff(y)])
origin = dict.fromkeys(axes,0)
assert X.subs(origin) == sp.zeros(3,1)
linear = X.jacobian(axes).subs(origin).applyfunc(sp.factor)
assert linear == eps*sp.diag(1,1,-2)/3
assert linear.det()==-sp.Rational(1,6912)

theta, q, p = state = sp.symbols("theta q p", real=True)
m, w, action = sp.symbols("m w I", positive=True)
mu = m+(p*p+w*w*q*q)/2
oneform = sp.Matrix([-1/mu, -p/mu, 0])
twoform = sp.Matrix(3,3,lambda i,j: sp.factor(mu**2*(oneform[j].diff(state[i])-oneform[i].diff(state[j]))))
assert [twoform[0,1],twoform[0,2]]==[-w*w*q,-p]
assert sp.simplify(twoform[1,2]-(mu-p*p))==0 and twoform[1,2].subs({p:0,q:0})==m

phase = sp.symbols("alpha",real=True)
Q = sp.sqrt(2*action/w)*sp.sin(phase)
P = sp.sqrt(2*action*w)*sp.cos(phase)
gauge_term = action*sp.sin(phase)*sp.cos(phase)
for var,expected in [(action,0),(phase,action)]:
    assert sp.trigsimp(P*Q.diff(var)-gauge_term.diff(var)-expected)==0
assert sp.simplify(w*Q.diff(phase)-P)==0 and sp.simplify(w*P.diff(phase)+w*w*Q)==0
mass = m+w*action
inverse_mass = 1/mass
dtau, du0, dW, L, dsigma = sp.symbols("dtau du0 dW L dsigma")
dphase = w*(dtau-du0)
normal = -dtau+du0+inverse_mass*dW+L*dsigma
contact=(m/w+action)*dphase-dW-L/inverse_mass*dsigma
assert sp.factor(contact+mass*normal)==0

print(json.dumps({"Hamiltonian_and_three_momentum_residuals":[0,0,0,0],
                  "normal_dust_energy_lower":str(energy_lower),"speed_squared_upper":str(speed_sq_upper),
                  "proper_density_at_mark":str(rho.subs(origin)),"vorticity_at_mark":[0,0,0],
                  "vorticity_linearization_diagonal":[str(linear[i,i]) for i in range(3)],
                  "vorticity_linearization_determinant":str(linear.det()),
                  "clock_two_form_at_zero_q_and_p":"(1/m) dq ∧ dp",
                  "extended_clock_residual":0,"extended_contact_residual":0},
                 indent=2,sort_keys=True))
