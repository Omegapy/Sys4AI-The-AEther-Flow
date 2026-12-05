"""Certify the signed clock offset for a local material loop using rational bounds."""

from fractions import Fraction as Q
import json

eps = Q(1, 8)
width = Q(1, 8)
energy_min, energy_max = Q(377, 128), Q(3)
py_max, pz_max = eps*width + eps**2, eps**2
dxpy_min, dxpy_max = eps*(1-width**2/2), eps
dxpz_max, dxd_max = eps**2*width, 3*eps**2*width
n_min = energy_min**2 - py_max**2 - pz_max**2
error = py_max*(energy_max*dxd_max + pz_max*dxpz_max)
abs_numerator_min = dxpy_min*(energy_min**2-pz_max**2) - error
abs_numerator_max = dxpy_max*energy_max**2 + error
assert n_min > Q(29,10)**2 and abs_numerator_min > 0
lower = abs_numerator_min/energy_max**3
upper = abs_numerator_max/Q(29,10)**3
assert Q(1,26) < lower <= upper < Q(1,21)

at_zero_n = Q(377,128)**2 - 2*Q(1,64)**2
at_zero_m = -eps*(Q(377,128)**2-Q(1,64)**2)
assert at_zero_n == Q(142121,16384) and at_zero_m == -Q(142125,131072)

print(json.dumps({
    "orientation": "positive x then positive y",
    "material_square_side_bound": str(width),
    "absolute_integrand_lower": str(lower),
    "absolute_integrand_upper": str(upper),
    "offset_over_area_open_interval": ["-1/21", "-1/26"],
    "marked_derivative": "-16*142125/(142121^(3/2))",
    "finite_square_open_interval_at_side_1_over_8": [str(-width**2/21),str(-width**2/26)],
}, sort_keys=True, indent=2))
