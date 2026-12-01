"""Arithmetic supporting the independent reading, using only the article's equations."""
from decimal import Decimal, getcontext
from fractions import Fraction
import json
getcontext().prec = 55
Q = Fraction
D = Decimal
Umax = 1 / (Q(95, 100) * Q(78, 100))
smin = Q(78, 100)
umax = Q(31, 100)
M = Q(22, 10) / smin
up = 4 * Q(6, 10) * umax / smin
upp = 4 * umax * Q(67, 100) / smin**2
Nmin, Dmin = 1 - umax**2, Q(176, 100)
logv1 = umax / Nmin + Q(18, 10) / Dmin
logv2 = (1 + umax**2) / Nmin**2 + 1 / Dmin + 2 * Q(18, 10)**2 / Dmin**2
vmax = Q(74, 100)
vu = vmax * logv1
vuu = vmax * (logv1**2 + logv2)
Upp = Umax * (M**2 + 2 / smin**2)
Wp = Umax * (vmax * M + vu * up)
Wpp = vmax * Upp + Umax * (2*M*vu*up + vuu*up**2 + vu*upp)
residual = ((16 + 26*(1 + Q(45,100)**3))/6 + Q(42,10)*(Q(44,100)*Q(42,100) + Q(42,100)**2/200)) * (Q(105,100)*Q(96,100))/Q(64,100)
assert Upp < 16 and Wp < Q(42,10) and Wpp < 26 and residual == Q(2575042911,200000000)
u = D(1)/4
H, J, s = D(1)/2, D(11)/8, D(3).sqrt()/2
N, A = 1-u*u, 1-u*u+4*u
v = (N/A).sqrt()
l1 = -u/N-(2-u)/A
l2 = -(1+u*u)/N**2+1/A+2*(2-u)**2/A**2
du = -4*H*u/s
ddu = 4*u*(4*H**2-1-u)/s**2
M0 = (H+J)/s
U0 = 1/s
Up0 = U0*M0
Upp0 = U0*(M0*M0+2/(s*s))
W0 = U0*v
Wp0 = v*Up0 + U0*v*l1*du
Wpp0 = v*Upp0+2*Up0*v*l1*du+U0*v*((l1*l1+l2)*du*du+l1*ddu)
d = 1/v-1
ell = (-Up0 - Wp0*(d*d-1))/(2*W0)
c = (Upp0/6 - Wp0*d*ell - Wpp0*(1+d**3)/6)/W0
proper = ell+(2*H+J)*d*(d+1)/(2*s)
Xcal = ell+d*(d+1)
print(json.dumps({'basis':'reviewer arithmetic from the article, sections 3, 6 and 8 to 10','box_exact_upper_bounds':{k:str(z) for k,z in {'U_second':Upp,'W_first':Wp,'W_second':Wpp,'normalized_residual':residual}.items()},'box_upper_bounds_decimal':{k:float(z) for k,z in {'U_second':Upp,'W_first':Wp,'W_second':Wpp,'normalized_residual':residual}.items()},'scalar_gap_delay_coefficients':[str(z) for z in (d,ell,c)],'proper_time_slope':str(proper),'quadratic_readout_slope':str(Xcal)},indent=2))
