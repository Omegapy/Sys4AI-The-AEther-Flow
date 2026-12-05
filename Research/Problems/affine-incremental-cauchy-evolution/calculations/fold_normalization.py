"""Independent exact controls for the formulae disputed in article R1."""
import json
from itertools import combinations_with_replacement

import sympy as sp

Q = sp.Rational
G = sp.diag(-1, 1, 1, 1)
l = sp.Matrix([-1, 0, 0, 1])
s = sp.Matrix([0, 1, 0, 0])
J = sp.eye(4)[:, 0]
F1 = l * s.T - s * l.T
pairs = tuple(combinations_with_replacement(range(4), 2))


def independent(matrix):
    return sp.Matrix([matrix[a, b] for a, b in pairs])


def outgoing_stress(g, field):
    inverse = g.inv()
    x = field * inverse * field.T
    return x - g * sp.trace(x * inverse) / 4


t, amplitude, bias = sp.symbols("t f beta", real=True)
b_columns = [G / 2 - s * s.T, l * s.T + s * l.T, -l * l.T]
z_columns = []
stress_columns = []
c_columns = []
for i, j in pairs:
    H = sp.zeros(4)
    H[i, j] = H[j, i] = sp.Integer(1)
    g = G + t * H
    volume_ratio = sp.sqrt(-g[0, 0] / (-g.det()))
    cov_current = g * J
    z = volume_ratio * (g - 2 * cov_current * cov_current.T / g[0, 0])
    dz = z.diff(t).subs(t, 0)
    dT = outgoing_stress(g, amplitude * F1).diff(t).subs(t, 0).applyfunc(sp.factor)
    L, S = G * l, G * s
    c = sp.Matrix([(L.T * H * L)[0], (L.T * H * S)[0], (S.T * H * S)[0]])
    expected = sum((c[k] * b_columns[k] for k in range(3)), sp.zeros(4))
    assert dT == amplitude**2 * expected
    z_columns.append(independent(dz))
    stress_columns.append(independent(dT.subs(amplitude, 1)))
    c_columns.append(c)

dZ = sp.Matrix.hstack(*z_columns)
dT1 = sp.Matrix.hstack(*stress_columns)
c = sp.Matrix.hstack(*c_columns)
b = sp.Matrix.hstack(*[independent(column) for column in b_columns])
reduced = c * dZ.inv() * b
full = dZ + bias * dT1
relative = sp.factor(full.det() / dZ.det())
assert relative == sp.factor((1 + 2*bias)*(1 + 2*bias - bias*bias))
assert relative == sp.factor((sp.eye(3) + bias * reduced).det())
assert sp.factor(full[1:, 1:].det() + (bias - 1)*(1 + 2*bias)**2 / 2) == 0
r = sp.sqrt(2)
H = sp.Matrix([[r, 0, 0, -1], [0, 1-r, 0, 0], [0, 0, 1, 0], [-1, 0, 0, 0]])
w = sp.Matrix([1+r, 0, 0, 2+2*r, 0, 0, 0, 2+r, 0, 1])
critical = full.subs(bias, 1+r)
assert (critical * independent(H)).applyfunc(sp.simplify) == sp.zeros(10, 1)
assert (w.T * critical).applyfunc(sp.simplify) == sp.zeros(1, 10)
g = G + t*H
j = g * J
z = sp.sqrt(-g[0, 0] / (-g.det())) * (g - 2*j*j.T / g[0, 0])
seed_second = sp.simplify(w.dot(independent(z)).diff(t, 2).subs(t, 0))
stress_second = sp.simplify(w.dot(independent(outgoing_stress(g, F1))).diff(t, 2).subs(t, 0))
pairing = sp.simplify(seed_second + (1+r)*stress_second)
assert (seed_second, stress_second, pairing) == (6-5*r, 16-14*r, -6-3*r)

eps = Q(1, 16)
D = 3-4*eps**2
vmax = (eps + 3*eps**2)/D
global_bias_bound = sp.factor(4*eps**2 / (D * (1-vmax)**2))
assert (D, vmax, global_bias_bound) == (Q(191,64), Q(19,764), Q(3056,555025))
assert global_bias_bound < Q(1,16)

v = r-1
gamma_sq = sp.simplify(1/(1-v*v))
assert sp.simplify(4*gamma_sq*v-2) == 0
Zc = -Q(1,9)-r/4
assert sp.simplify(1-2*Zc-1/(1-v)-Q(2,9)) == 0
assert sp.simplify(2*v/(1-v)**2-1-r) == 0
slope = sp.simplify(-Zc*(1+v)**2*(1+r))
assert sp.simplify(slope-Q(11,9)-13*r/18) == 0
scale = 2+t
correct = (1/scale).subs(t, 1)
incorrect = sp.diff(t/scale, t).subs(t, 1)
assert (correct, incorrect) == (Q(1,3),Q(2,9))
gamma3 = sp.sqrt(1 + (Q(3,4)/3)**2)
worldline_rate = sp.simplify(gamma3-Q(3,4)**2/(gamma3*3**2))
assert sp.simplify(worldline_rate-1/gamma3) == 0

print(json.dumps({
    "method":"Exact ordinary differentiation in ten independent symmetric metric coordinates. Lorentz convention (-,+,+,+); covariant field fixed; J and mu fixed.",
    "sympy":sp.__version__, "amplitude":"symbolic real f, all ten independent H", "raw_stress_derivative":"f^2 B C",
    "physical_example_H11_f3_DT00":str((independent(-9*l*l.T))[0]),
    "normalized":"D_g Z + beta B C", "reduced_matrix":reduced.tolist().__str__(),
    "relative_determinant":str(relative), "critical_minor":str(sp.factor(full[1:,1:].det())),
    "single_coordinate_H03":True, "hessian_seed":str(seed_second),"hessian_unit_stress":str(stress_second),
    "hessian_normalized":str(pairing),"torus_D_lower":str(D),"torus_speed_bound":str(vmax),
    "torus_bias_bound":str(global_bias_bound), "crossing_slope":str(slope),
    "C_inverse_dt_coefficient":str(correct),"d_t_over_C_coefficient":str(incorrect),
    "dtau_over_dt_at_C3_w3over4":str(worldline_rate)
},ensure_ascii=False,indent=2))
