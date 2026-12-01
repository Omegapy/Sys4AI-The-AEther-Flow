"""Fixed-coordinate covariant Maxwell stress and its two linear contributions."""
import json
import sympy as sp

s, B, b, h = sp.symbols('s B b h', real=True)
g = sp.diag(-1, 1, 1 + s*h, 1 - s*h)
inverse = g.inv()
field = sp.zeros(4)
field[1, 2] = B + s*b
field[2, 1] = -field[1, 2]
raised = inverse * field * inverse
f_squared = sum(field[i, j]*raised[i, j] for i in range(4) for j in range(4))
stress = field*inverse*field.T - g*f_squared/4
screen = sp.factor((stress[2, 2] - stress[3, 3])/2)
excitation = sp.sqrt(-g.det())*raised[1, 2]
derivative = sp.expand(sp.diff(screen, s).subs(s, 0))
hxy_derivative = sp.expand(sp.diff(excitation, s).subs(s, 0))
background = sp.factor(screen.subs(s, 0))
remainder = sp.factor(screen.subs(s, 1) - background - derivative)
assert sp.factor(screen-(B+s*b)**2/(2*(1+s*h))) == 0
assert derivative == B*b - B**2*h/2 and hxy_derivative == b - B*h
assert sp.factor(remainder-(b-B*h)**2/(2*(1+h)))==0
print(json.dumps(dict(assumptions='Real amplitudes; local inertial background, B on +z, ordinary electric y with wave normal +x; spatial trace-free metric polarization g_yy=1+s*h, g_zz=1-s*h; at s=0, |s*h|<1. The electric perturbation does not enter the TT stress at linear order around the purely magnetic background.',base_TT=str(background),fixed_coordinates_TT=str(screen),linear_TT=str(derivative),linear_Hxy=str(hxy_derivative),electromagnetic_cross=str(sp.diff(derivative,b)*b),metric_diagonal=str(sp.diff(derivative,h)*h),exact_remainder_s1=str(remainder),sympy_version=sp.__version__),sort_keys=True,indent=2))

