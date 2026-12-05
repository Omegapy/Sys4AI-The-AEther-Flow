"""Check the augmented wave/transport symbol for an arbitrarily tilted time chart."""
import json

import sympy as sp

h, l1, l2, l3, a, b2, b3, c, t = sp.symbols("h L1 L2 L3 a b2 b3 c t", real=True)
# Rotate the unit spatial covector to (1,0,0). All metric and velocity
# components appearing in the symbol retain arbitrary real values.
w = sp.Matrix([[h, l1, l2, l3], [1, 0, b2, b3], [0, 0, -a, 0], [0, 0, 0, -a]])
delta = l1 - a*(h+a)
column = sp.Matrix([c,0,0,0])
particular = sp.Matrix([a*c/delta, -c/delta, 0, 0])
assert ((w+a*sp.eye(4))*particular + column).applyfunc(sp.factor) == sp.zeros(4,1)
full = w.row_join(column).col_join(sp.Matrix([[0,0,0,0,-a]]))
identity = sp.eye(5)
annihilator = (full+a*identity)*(full**2-h*full-l1*identity)
assert annihilator.applyfunc(sp.factor) == sp.zeros(5)
characteristic = sp.factor(full.charpoly(t).as_expr())
# charpoly creates a symbol without our real assumption.
var = next(s for s in characteristic.free_symbols if s.name == "t")
assert sp.factor(characteristic-(var+a)**3*(var**2-h*var-l1)) == 0
assert sp.factor((-a)**2-h*(-a)-l1+delta) == 0
# A zero material speed shares both transverse wave-constraint slots.
# Its full geometric multiplicity remains three even with nonzero density coupling.
example = full.subs({a:0,h:sp.Rational(1,3),l1:2,l2:1,l3:-1,b2:sp.Rational(1,4),b3:sp.Rational(-1,5),c:3})
assert 5-example.rank()==3
print(json.dumps({"characteristic":"(t+a)^3 (t^2-h*t-L1)","cubic_annihilator_zero":True,
                  "density_column_removed_for_delta_nonzero":True,
                  "signed_wave_polynomial_at_material_root":"-delta",
                  "fresh_zero_speed_geometric_multiplicity":5-example.rank()},
                 sort_keys=True,indent=2))
