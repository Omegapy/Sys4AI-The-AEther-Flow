"""Independent symbolic checks of the affine magnetic plan's mathematical claims."""

from itertools import combinations_with_replacement
from math import comb
import json

import sympy as s


def exact(x):
    return s.factor(x)


pairs = list(combinations_with_replacement(range(4), 2))
axis = s.eye(4)[:, 0]
field = s.zeros(4)
field[2, 3], field[3, 2] = 1, -1
t, step = s.symbols("t h", real=True)
seed_columns = []
for i, j in pairs:
    change = s.zeros(4)
    change[i, j] = change[j, i] = 1
    seed = s.eye(4) + step * change
    current_column = seed * axis
    norm = seed[0, 0]
    metric = (norm * seed - 2 * current_column * current_column.T) / seed.det()
    inverse = seed.det() * (seed.inv() - 2 * axis * axis.T / norm) / norm
    bilinear = field * inverse * field.T
    stress = bilinear - metric * (inverse * bilinear).trace() / 4
    curvature = seed + 2 * t * stress
    column = [s.diff(curvature[a, b], step).subs(step, 0) for a, b in pairs]
    seed_columns.append(s.Matrix(column))
seed_derivative = s.Matrix.hstack(*seed_columns)
seed_det = exact(seed_derivative.det(method="domain-ge"))
assert exact(seed_det - (1 - 2*t) * (1 - t)**2 * (1 + t)**7) == 0
at_fold = seed_derivative.subs(t, s.Rational(1, 2))
fold_direction = s.diag(-1, 3, -1, -1)
assert at_fold.rank() == 9 and at_fold * s.Matrix([fold_direction[i,j] for i,j in pairs]) == s.zeros(10,1)

# At rest the normalized density is W00 times f(z (W00 W11 - W01²)/W00)
# divided by sqrt(det W) and the reference f. Use its directional Taylor coefficients.
a, ell = s.symbols("a ell")
components = s.symbols("x:10")
change = s.zeros(4)
for (i, j), value in zip(pairs, components):
    change[i, j] = change[j, i] = value
u0, u1 = change[0, 0], change[1, 1]
tr = change.trace()
second = ((tr**2 / 4 + (change * change).trace() / 2)
          - tr * (u0 + a * u1) + 2*a*u0*u1 + ell*u1**2 - 2*a*change[0,1]**2)
hessian = s.hessian(second, components) / 2
diag_indices = [n for n, (i,j) in enumerate(pairs) if i == j]
shear_indices = [n for n, (i,j) in enumerate(pairs) if i != j]
diagonal_part = 4*hessian.extract(diag_indices, diag_indices)
psi = 2-2*a-a*a+3*ell
assert exact(diagonal_part.det() + 16*psi) == 0
assert hessian.extract(shear_indices,shear_indices) == s.diag(1-2*a,1,1,1,1,1)
assert hessian.extract(shear_indices,diag_indices) == s.zeros(6, 4)

p, eta = s.symbols("p eta")
z = 2*(p*p-1)/(p*p+1)**2
f = (1-eta)*4*p**3/(p*p+1)**2 + eta*(1+z)
d_z = lambda g: exact(s.diff(g,p)/s.diff(z,p))
first, second_derivative = d_z(f), d_z(d_z(f))
D = exact(f-2*z*first)
M = exact(f-z*first)
N = exact(first**2*M-f*second_derivative*(f-3*z*first))
S = exact(1+z*first/(4*f)+3*z*(first+2*z*second_derivative)/(4*D))
b4 = exact(z**4 * f / D**3)
r4 = exact(M**4/(f*D))
speed = exact(-(s.diff(r4,p)/r4)/(s.diff(b4,p)/b4))
assert exact(speed + z**2*N/(M*2*f*D*S)) == 0
assert exact(speed.subs(eta,0)) == 0
assert exact(speed.subs(eta,1) + z**2/(2+2*z-z**2)) == 0
assert z.subs(p,s.Rational(7,6)) == s.Rational(936,7225) > s.Rational(1,8)


def orthant_coefficients(poly):
    """Move [1,7/6] x [0,1] to two positive half-lines using homogeneous coordinates."""
    poly = s.Poly(poly,p,eta)
    m,n = poly.degree_list()
    powers = []
    for i in range(m+1):
        values = [0]*(m+1)
        for j in range(i+1):
            for k in range(m-i+1):
                values[j+k] += comb(i,j)*6**(i-j)*7**j*comb(m-i,k)*6**(m-i)
        powers.append(values)
    coefficients = [[0]*(n+1) for _ in range(m+1)]
    for (i,j),c in poly.terms():
        for ix,xc in enumerate(powers[i]):
            for k in range(n-j+1):
                coefficients[ix][j+k] += c*xc*comb(n-j,k)
    return m,n,[q for row in coefficients for q in row]


def certify_positive(expression):
    num, den = s.fraction(exact(expression))
    if den.subs({p:1,eta:0}) < 0:
        num,den = -num,-den
    result = []
    for poly in (num,den):
        m,n,w = orthant_coefficients(poly)
        assert min(w)>0
        result.append({"degrees":[m,n],"positive_coefficients":len(w),"smallest":str(min(w))})
    return result


ratio2 = exact(speed**2/(eta**2*b4))
certificates = {
    "positive_seed_D":certify_positive(D),
    "positive_M":certify_positive(M),
    "monotone_bias_S":certify_positive(S),
    "normalized_N":certify_positive(exact(N/eta)),
    "lower_squared_rate":certify_positive(ratio2-s.Rational(2688,15125)**2),
    "upper_squared_rate":certify_positive(s.Rational(24,47)**2-ratio2),
}
assert exact(ratio2.subs(p,1)-s.Rational(1,4)) == 0

# Obtain a hold-out speed from the particle displacement energy before relaxation.
point = {p:s.Rational(12,11),eta:s.Rational(4,9)}
ev = lambda y: exact(y.subs(point))
assert 0 < ev(b4) < s.Rational(1,8)**4
linear, curvature, z0 = ev(first/f),ev(second_derivative/f),ev(z)
hratio = ev(D/f)
stretch, w0, w1, wt, w01, velocity = s.symbols("stretch w0 w1 wt w01 v", real=True)
minor = w0*w1-w01**2
current = w0 + 2*velocity*w01 + velocity**2*w1
dz = z0*(stretch**2*minor/current-1)
relative_f = 1 + linear*dz + curvature*dz**2/2
energy = (stretch*(-w0+hratio*w1+2*wt)/4
          + current*relative_f/(2*stretch*wt*s.sqrt(minor)))
at = {stretch:1,w0:1,w1:1,wt:1,w01:0,velocity:0}
axes = [stretch, w0, w1, wt, w01, velocity]
block = s.Matrix(6,6,lambda i,j: s.diff(energy,axes[i],axes[j]).subs(at))
eliminated = [1,2,3,4]
C = block.extract(eliminated,eliminated)
retained = [0,5]
H = block.extract(retained,retained)-block.extract(retained,eliminated)*C.inv()*block.extract(eliminated,retained)
inertia = -hratio*H[1,1]
assert H[0,1]==0 and inertia>0 and exact(H[0,0]/inertia)==ev(speed)<0
strong = exact(speed.subs({p:s.Rational(7,5),eta:s.Rational(1,8)}))
assert strong == s.Rational(1027860,3045792371)>0

kappa, rho, density_mode, r, B, eB, k, v, lapse, rho_dot = s.symbols("kap rho dr r B eB k v L rho_dot", nonzero=True)
smetric = kappa*r*density_mode/(k**2+kappa*B*eB)
extrinsic = kappa*rho*r*v/(s.I*k)
assert exact(k**2*smetric-kappa*(r*density_mode-B*eB*smetric)) == 0
assert exact(s.I*k*extrinsic-kappa*rho*r*v) == 0
assert exact(s.I*k*(density_mode-rho_dot*lapse) + rho_dot*(v+s.I*k*lapse) - (s.I*k*density_mode+rho_dot*v))==0
H1,H2,e,px,pt = s.symbols("H1 H2 e px pt")
expansion = H1+2*H2
dh1 = -expansion*H1+kappa*(px+(e-px-2*pt)/2)
dh2 = -expansion*H2+kappa*(pt+(e-px-2*pt)/2)
constraint = 2*H1*H2+H2**2-kappa*e
de = -H1*(e+px)-2*H2*(e+pt)
assert s.expand(s.diff(constraint,H1)*dh1+s.diff(constraint,H2)*dh2-kappa*de+2*expansion*constraint)==0

# Directly restrict Maxwell's displacement symbol to two non-coordinate physical directions.
wave = s.Matrix([2,-3,6])
field_axis = s.Matrix([1,0,0])
projector = s.eye(3)-wave*wave.T/wave.dot(wave)
ordinary,extraordinary = field_axis.cross(wave),projector*field_axis
gamma, coupling, rho0 = 2,s.Rational(3,2),2
measurement=[]
for magnetic in (s.Rational(1,5),s.Rational(1,4)):
    medium = coupling*s.eye(3)+2*gamma*magnetic**2*field_axis*field_axis.T
    operator = coupling*projector*medium.inv()
    value = exact(extraordinary.dot(operator*extraordinary)/extraordinary.dot(extraordinary))
    perpendicular = coupling/(coupling+2*gamma*magnetic**2)
    assert operator*ordinary == ordinary and operator*extraordinary == value*extraordinary
    assert value == s.Rational(4,49)+s.Rational(45,49)*perpendicular
    measurement.append({"B":str(magnetic),"weak_bias":str(coupling*magnetic**2/rho0),
                        "perpendicular_c2":str(perpendicular),"oblique_c2":str(value),
                        "round_trip_ratio_squared":str(1/perpendicular)})
assert s.Rational(measurement[1]["round_trip_ratio_squared"])-s.Rational(measurement[0]["round_trip_ratio_squared"])==s.Rational(3,50)
assert (1+2*s.Rational(1,3)**2)-(1+2*s.Rational(1,4)**2)==s.Rational(7,72)
cross = s.Matrix([[0,-6,-3],[6,0,-2],[3,2,0]])
assert cross*wave==s.zeros(3,1) and cross.nullspace()[0].cross(wave)==s.zeros(3,1)
assert (s.I*cross)**2==49*projector and -((s.I*cross)**2)*ordinary == -49*ordinary
dust = s.Matrix([[0,-s.I*7*rho0],[0,0]])
assert dust.rank()==1 and dust**2==s.zeros(2) and len(dust.nullspace())==1

print(json.dumps({
    "sympy":s.__version__,"seed_jacobian_determinant":str(seed_det),"fold_rank":at_fold.rank(),
    "mixture_diagonal_determinant":str(exact(diagonal_part.det())),"shear_eigenvalues":["1-2a","1","1","1","1","1"],
    "orthant_certificates":certificates,
    "holdout_strain_point":{"P":"12/11","eta":"4/9","b":str(s.N(ev(b4)**s.Rational(1,4),15)),
                            "inertia_in_normalized_coordinates":str(inertia),"speed_squared_two_methods":str(ev(speed)),
                            "growth_time_in_wavelengths":str(s.N(1/(2*s.pi*s.sqrt(-ev(speed))),12))},
    "stronger_axial_control":str(strong),"background_and_linearized_constraint_residuals":[0,0,0,0],
    "oblique_k":[2,-3,6],"differential_double_curl_transverse":49,"time_wave_operator_transverse":-49,
    "pressureless_symbol_rank":dust.rank(),"pressureless_symbol_square":"zero","transverse_velocity_excluded":True,
    "optical_new_fixed_law":{"lambda":"3/2","gamma":"2","rho":"2","measurements":measurement,"squared_roundtrip_difference":"3/50"},
    "published_fixed_law_squared_roundtrip_difference":"7/72",
},indent=2,sort_keys=True))
