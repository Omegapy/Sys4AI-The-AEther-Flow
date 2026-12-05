"""Exact local checks for a marked Bianchi I dilution in the zero-field affine dust sector."""
import json
from itertools import combinations_with_replacement, product

import sympy as sp

t, eps, kappa = sp.symbols("t epsilon kappa", positive=True)
m, omega, amplitude = sp.symbols("m omega A", positive=True)
p = [sp.Rational(-1, 3), sp.Rational(2, 3), sp.Rational(2, 3)]
coordinates = (t, *sp.symbols("x y z"))
indices = range(4)
checks = {}


def reduce(value):
    return sp.factor(sp.trigsimp(sp.simplify(value)))


def check(name, expressions):
    residuals = [reduce(x) for x in expressions]
    if any(x != 0 for x in residuals):
        raise ArithmeticError(f"{name}: {residuals!s}")
    checks[name] = len(residuals)


def christoffels(metric):
    inverse = metric.inv()
    result = {}
    for i, j, k in product(indices, repeat=3):
        value = sum(inverse[i, n] * (
            sp.diff(metric[n, k], coordinates[j]) + sp.diff(metric[n, j], coordinates[k])
            - sp.diff(metric[j, k], coordinates[n])) for n in indices) / 2
        if value != 0:
            result[i, j, k] = reduce(value)
    return result


def riemann(gamma, a, b, c, d):
    def conn(i, j, k):
        return gamma.get((i, j, k), sp.S.Zero)
    return reduce(sp.diff(conn(a, d, b), coordinates[c]) - sp.diff(conn(a, c, b), coordinates[d])
                  + sum(conn(a, c, n) * conn(n, d, b) - conn(a, d, n) * conn(n, c, b) for n in indices))


# Length and proper time are expressed in units of the common reference time.
# All three spatial scale factors equal one on the marked hypersurface t=1.
a = [t**pi * ((1 + eps*t) / (1 + eps))**(sp.Rational(2, 3) - pi) for pi in p]
g = sp.diag(-1, *(ai**2 for ai in a))
g_inv = g.inv()
V = reduce(sp.prod(a))
rho = 4*eps / (3*kappa*t*(1 + eps*t))
gamma = christoffels(g)
Ric = sp.Matrix(4, 4, lambda b,d: reduce(sum(riemann(gamma, i,b,i,d) for i in indices)))
K = Ric / kappa
timelike = sp.diag(1, 0, 0, 0)
check("all Ricci and stress components", K - rho*(g/2 + timelike))
H = [reduce(ai.diff(t)/ai) for ai in a]
check("Hamiltonian constraint", [H[0]*H[1] + H[1]*H[2] + H[0]*H[2] - kappa*rho])
check("individual metric-density compatibility equations", [
    sp.diff((V*g_inv)[i,j], coordinates[k])
    + sum(gamma.get((i,k,b),0)*(V*g_inv)[b,j] + gamma.get((j,k,b),0)*(V*g_inv)[i,b] for b in indices)
    - sum(gamma.get((b,k,b),0) for b in indices)*(V*g_inv)[i,j] for i,j,k in product(indices, repeat=3)])

q = amplitude*sp.cos(omega*t)
osc_p = -amplitude*omega*sp.sin(omega*t)
mu = m + amplitude**2*omega**2/2
theta = m*t + amplitude**2*omega*sp.sin(2*omega*t)/4
chi = sp.Matrix([reduce(theta.diff(t) + osc_p*q.diff(t)),0,0,0])
J = sp.Matrix([reduce(rho*V/mu),0,0,0])
D = reduce(sp.sqrt(K.det()))
W = reduce((J.T*K*J)[0])
s = reduce(mu**2*W/(4*D))
pi = (s*(K.inv()-2*J*J.T/W)).applyfunc(reduce)
N = reduce(sp.sqrt(-(J.T*g*J)[0]))
check("density and volume", [D-rho**2*V/4, W-rho*J[0]**2/2, s-rho*V/2,
                              sp.sqrt(-pi.det())-V, rho-mu*N/V])
check("momentum from the affine derivative", pi - V*g_inv)
check("metric from the affine momentum", V*pi.inv()-g)
check("current potential, Euler and conservation equations",
      list(chi-mu**2*K*J/(2*D)) + [J[0].diff(t), reduce((J[0]/N).diff(t))])
check("oscillator mass and equations", [mu-m-(osc_p**2+omega**2*q**2)/2,
      q.diff(t)-osc_p, osc_p.diff(t)+omega**2*q, (-2*s/mu)+N])
# A constant scalar and zero gauge curvature solve the varied scalar and Maxwell equations.

vac = sp.diag(-1, *(t**(2*pi) for pi in p))
check("limit metric and two derivatives on t>0", [
    sp.diff(g[i,i], t, order).subs(eps,0) - sp.diff(vac[i,i],t,order)
    for i in indices for order in range(3)])
vac_gamma = christoffels(vac)
curv = {(a,b,c,d):riemann(vac_gamma,a,b,c,d) for a,b,c,d in product(indices,repeat=4)}
check("vacuum coordinate Ricci tensor", [sum(curv[a,b,a,d] for a in indices) for b,d in product(indices,repeat=2)])
invariant = reduce(sum(vac[i,i] * curv[i,j,k,l]**2/(vac[j,j]*vac[k,k]*vac[l,l]) for i,j,k,l in product(indices,repeat=4)))
check("vacuum Kretschmann invariant", [invariant-sp.Rational(64,27)/t**4])
# At the marked point all six curvature endomorphisms must be skew for a parallel metric.
pairs = list(combinations_with_replacement(indices,2))
unknown = sp.symbols("z:10")
trial = sp.Matrix(4,4,lambda i,j: unknown[pairs.index(tuple(sorted((i,j))))])
eqs = []
for i in indices:
    for j in range(i+1,4):
        endomorphism = sp.Matrix(4,4,lambda a,b:curv[a,b,i,j].subs(t,1))
        eqs.extend(endomorphism.T*trial + trial*endomorphism)
constraint, _ = sp.linear_eq_to_matrix(eqs,unknown)
assert constraint.rank()==9
scale = sp.symbols("c",positive=True)
norm = reduce((chi.T*(scale*vac).inv()*chi)[0])
check("marked potential normalization under metric rescaling", [norm+mu**2/scale])

print(json.dumps({"checks":checks, "scale_factors":[str(sp.factor(ai)) for ai in a],
        "volume":str(V), "rho":str(rho), "J_time":str(J[0]),
        "limiting_metric":str(vac), "vacuum_curvature_invariant":str(invariant),
        "pointwise_parallel_metric_constraints_rank":constraint.rank(),
        "squared_norm_at_g_scaled_by_c":str(norm),
        "regime":"epsilon>0 for the affine lift, t on a compact subinterval of t>0, fixed events and units",
        "limits":"The affine density excludes K=J=0. Calibrating the endpoint by the interior norm of the surviving potential is an additional continuation condition. The test covers this family."}, indent=2))
