"""Constraint check for smooth, inhomogeneous neutral dust and Maxwell data.

The spatial manifold is the flat three-torus equipped with a conformally
curved metric. The magnetic potential is globally periodic, so F is exact.
The scalar is constant, and the dust initially moves with the unit normal.
"""
import json
import sympy as sp

x, y, z = coords = sp.symbols("x y z", real=True)
H, amplitude = sp.symbols("H B0", positive=True)
psi = sp.Function("psi", positive=True)(x)
metric = psi**4*sp.eye(3)
inv = metric.inv()
sqrt_h = psi**6

def christoffel(k, i, j):
    return sum(inv[k, l]*(metric[l, i].diff(coords[j])+metric[l, j].diff(coords[i])-metric[i, j].diff(coords[l])) for l in range(3))/2

gamma = [[[christoffel(k, i, j) for j in range(3)] for i in range(3)] for k in range(3)]
ricci = sp.Matrix(3, 3, lambda i,j: sum(
    gamma[k][i][j].diff(coords[k])-gamma[k][i][k].diff(coords[j])+
    sum(gamma[k][i][j]*gamma[l][k][l]-gamma[k][i][l]*gamma[l][j][k] for l in range(3))
    for k in range(3)))
scalar = sp.factor(sp.trace(inv*ricci))
assert sp.factor(scalar + 8*psi.diff(x, 2)/psi**5) == 0

# K_ij=-H h_ij; C_i = D_j K^j_i - D_i tr K, with zero matter momentum.
mixed_k = -H*sp.eye(3)
mean_k = sp.trace(mixed_k)
momentum = [sp.factor(sum(mixed_k[j,i].diff(coords[j]) +
    sum(gamma[j][j][l]*mixed_k[l,i]-gamma[l][j][i]*mixed_k[j,l] for l in range(3))
    for j in range(3))-mean_k.diff(coords[i])) for i in range(3)]
assert momentum == [0,0,0]
A = [0,0,amplitude*sp.sin(x)]
F = sp.Matrix(3,3,lambda i,j: sp.diff(A[j],coords[i])-sp.diff(A[i],coords[j]))
raised = inv*F*inv
B2 = sp.factor(sum(F[i,j]*raised[i,j] for i in range(3) for j in range(3))/2)
assert sp.factor(B2 - amplitude**2*sp.cos(x)**2/psi**8) == 0
B = sp.Matrix([F[1,2], F[2,0], F[0,1]])/sqrt_h
div_B = sp.factor(sum((sqrt_h*B[i]).diff(coords[i]) for i in range(3))/sqrt_h)
assert div_B == 0
# Set kappa=lambda=1; no electric field or scalar gradient.
rho = (scalar + mean_k**2-sp.trace(mixed_k*mixed_k) - B2)/2
hamiltonian = scalar + mean_k**2 - sp.trace(mixed_k*mixed_k) - 2*(rho + B2/2)
assert sp.factor(hamiltonian) == 0

d = sp.Rational(1,16)
magnetic_bound = d**2/(1-d)**8
rho_lower = sp.factor((6 - 8*d/(1-d)**5 - magnetic_bound)/2)
bias_upper = sp.factor(magnetic_bound/rho_lower)
assert rho_lower > sp.Rational(5,2) and bias_upper < sp.Rational(1,100)
rho_profile = sp.factor(rho.subs({psi:1+d*sp.cos(x), H:1, amplitude:d}).doit())
rho_values = [rho_profile.subs(x,point) for point in (0,sp.pi/2,sp.pi)]
assert len(set(rho_values)) == 3
print(json.dumps({
    "data": "T^3, h=(1+cos(x)/16)^4 delta, K=-h, A=sin(x) dz/16, E=0, u=n, constant scalar, kappa=lambda=1",
    "Einstein_constraints": ["0", *[str(i) for i in momentum]],
    "Maxwell_constraints": {"div_B":str(div_B), "div_E":"0 (electric field and charge identically zero)"},
    "three_point_dust_densities": [str(val) for val in rho_values],
    "uniform_density_lower_bound": str(rho_lower),
    "uniform_magnetic_bias_upper_bound": str(bias_upper),
    "source_chart": "Pure magnetic in the initial dust rest frame. Here 0<=b<1/100 lies on the regular zero-field-connected incremental branch below its first fold at b=1/2.",
    "scope": "Smooth inhomogeneous admissible data within the constant-scalar, neutral, irrotational class. The short-time evolution and source lift require their own theorem hypotheses and argument."
}, indent=2))
