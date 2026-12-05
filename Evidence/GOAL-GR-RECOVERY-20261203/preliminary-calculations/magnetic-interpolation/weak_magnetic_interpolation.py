"""Check the Taylor coefficients of the local magnetic Legendre chart.

The physical metric is fixed to its orthonormal rest frame. x is the
positive diagonal curvature (time, axial, common transverse), in units
rho/2. s describes the auxiliary incremental momentum, with target s=1.
The exact affine mixture is varied before taking its stationary value.
"""
import json
import sympy as sp

b, eta = sp.symbols("b eta", real=True)
x = sp.Matrix(sp.symbols("x0 x1 xp", positive=True))
s = sp.Matrix(sp.symbols("s0 s1 sp", positive=True))
p = sp.diag(-sp.Rational(1, 4), sp.Rational(1, 4), sp.Rational(1, 2))
one = sp.ones(3, 1)
target = p * one
unit_x = dict(zip(x, one))
unit_s = dict(zip(s, one))

# The incremental positive-density mixed potential and direct affine density.
u_i = (s[1]/s[0])**sp.Rational(1, 4) * sp.sqrt(s[2]) + b*s[2]/(2*sp.sqrt(s[0]*s[1]))
l_d = -(sp.sqrt(x[0]/x[1]) + b*sp.sqrt(x[0]*x[1]))/(2*x[2])
x_i = p.inv() * sp.Matrix([sp.diff(u_i, element) for element in s])
x_star = x_i.subs(unit_s)
assert x_star == sp.Matrix([1+b, 1-b, 1+b])
star = dict(zip(x, x_star))
jacobian = x_i.jacobian(s).subs(unit_s).subs(b, 0)
h0 = sp.hessian(l_d.subs(b, 0), x).subs(unit_x)
assert h0 * jacobian == p
assert h0.det() != 0
l_d_at_star = -(1+b-b**2)/(2*sp.sqrt(1-b**2))
z = sp.symbols("z", positive=True)  # z=(1+b)/(1-b) parametrizes -1<b<1
assert sp.simplify((l_d.subs(star)-l_d_at_star).subs(b, (z-1)/(z+1))) == 0
# The exact energy at the incremental curvature has linear dependence on eta.
trial = (1-eta)*u_i.subs(unit_s) + eta*(target.dot(x_star)-l_d_at_star)
residual = sp.Matrix([sp.diff(l_d, element).subs(star) for element in x])-target
v = residual.applyfunc(lambda f: sp.series(f, b, 0, 3).removeO().expand().coeff(b, 2))
assert residual.applyfunc(lambda f: sp.series(f, b, 0, 2).removeO()) == sp.zeros(3, 1)
# The shift in stationary curvature contributes +eta^2/2 v.H0^-1.v at b^4.
u = sp.series(trial, b, 0, 5).removeO() + eta**2*b**4*v.dot(h0.inv()*v)/2
u = sp.collect(sp.expand(u), b)
assert sp.diff(u, b, 2).subs(b, 0) == -eta/2
# c^2 = rho e_rhorho/e_rho with magnetic flux per transverse area fixed.
c2 = sp.collect(sp.series(b**2 * sp.diff(u, b, 2)/(u-b*sp.diff(u, b)), b, 0, 5).removeO().expand(), b)
assert c2.coeff(b, 2) == -eta/2
assert c2.coeff(b, 3) == 3*eta/2
assert u.subs(eta, 0) == 1+b/2

# Independent exact reversion of the published direct endpoint.
t = sp.symbols("t")
b_direct = t*((1+t)/(1-t)**3)**sp.Rational(1, 4)
u_direct = (1+t/2)*(1-t*t)**(-sp.Rational(1, 4))
c_direct = -t*t/(2+2*t-t*t)
assert sp.series(u.subs({eta: 1, b: b_direct})-u_direct, t, 0, 5).removeO() == 0
assert sp.series(c2.subs({eta: 1, b: b_direct})-c_direct, t, 0, 5).removeO() == 0
print(json.dumps({
    "domain": "axisymmetric comoving magnetic point, positive density, regular analytic branch about zero bias",
    "bias": "b = lambda B^2/rho, eta in [0,1]",
    "hessian_determinant_three_diagonal_variables_at_zero": str(h0.det()),
    "residual_at_order_b_squared": [str(entry) for entry in v],
    "energy_divided_by_rho_through_degree_4": str(u),
    "axial_c_squared_through_degree_4": str(c2),
    "endpoint_reversion": "The incremental and direct energy and compression endpoints agree through degree four.",
    "limits": "The script checks the finite-dimensional stationary algebra. Full field variations, constraint-admissible modes, uniform analytic existence, admissible wavelengths and evolution need their own arguments."
}, indent=2))
