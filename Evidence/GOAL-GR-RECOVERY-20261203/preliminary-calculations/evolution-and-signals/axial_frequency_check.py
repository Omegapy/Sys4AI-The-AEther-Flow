"""Two independent signal calculations on the positive-density LRS dust family.

Use a test Maxwell perturbation about F=0. Its backreaction starts at
quadratic amplitude. A translation-invariant transverse area is enough for
the exact axial, finite-wavelength linear solution below.
"""
import json
import sympy as sp

t, x, y, z, wave_number = sp.symbols("T X Y Z k", positive=True)
coords = [t, x, y, z]
a = sp.Function("a", positive=True)(t)
c = sp.Function("c", positive=True)(t)
sigma = sp.Function("sigma")(t)
shape = sp.Function("f")
phase = wave_number*(x-sigma)
inverse_metric = sp.diag(-1, 1/a**2, 1/c**2, 1/c**2)
volume = a*c*c
A = [0, 0, shape(phase), 0]
F = sp.Matrix(4, 4, lambda i,j: sp.diff(A[j], coords[i])-sp.diff(A[i], coords[j]))
excitation = volume*inverse_metric*F*inverse_metric
derivatives = {sigma.diff(t, 2): -a.diff(t)/a**2, sigma.diff(t): 1/a}
maxwell = [sp.factor(sum(sp.diff(excitation[i,j], coords[i]) for i in range(4)).subs(derivatives)) for j in range(4)]
assert maxwell == [0, 0, 0, 0]
wave_covector = sp.Matrix([sp.diff(phase,v).subs(derivatives) for v in coords])
ray = inverse_metric*wave_covector
assert sp.factor(wave_covector.dot(ray)) == 0
metric = inverse_metric.inv()
def connection(h,i,j):
    return sum(inverse_metric[h,k]*(metric[k,i].diff(coords[j])+metric[k,j].diff(coords[i])-metric[i,j].diff(coords[k])) for k in range(4))/2
ray_equation = [sp.factor(sum(ray[i]*ray[h].diff(coords[i]) for i in range(4))+sum(connection(h,i,j)*ray[i]*ray[j] for i in range(4) for j in range(4))) for h in range(4)]
assert ray_equation == [0, 0, 0, 0]
frequency = -wave_covector[0]
assert frequency == wave_number/a
u, eps = sp.symbols("T_over_Tstar eps", positive=True)
axial_scale = u**(-sp.Rational(1,3))*(1+eps*u)/(1+eps)
transverse_scale = u**sp.Rational(2,3)
assert sp.factor(axial_scale*transverse_scale**2-u*(1+eps*u)/(1+eps)) == 0
params = {eps: sp.Rational(1,64)}
factor = sp.factor(axial_scale.subs(params).subs(u,1)/axial_scale.subs(params).subs(u,8))
assert factor == sp.Rational(65,36)
assert sp.simplify((axial_scale.diff(u)/axial_scale).subs(params).subs(u,8)) < 0
print(json.dumps({
    "base": "positive-density comoving locally rotationally symmetric dust slab, F=0",
    "probe": "any smooth transverse waveform in the axial direction at linear amplitude",
    "Maxwell_divergences": [str(v) for v in maxwell],
    "null_geodesic_components": [str(v) for v in ray_equation],
    "frequency_read_by_comoving_observer": "k/a_longitudinal(T)",
    "example": {"eps":"1/64","T_emit_over_Tstar":1,"T_receive_over_Tstar":8,"frequency_received_over_emitted":str(factor)},
    "scope": "Two calculations of the finite-wavelength linear response on a matter-supported solution. No finite-amplitude backreaction bound, material measurement at exact vacuum, or observational data."
}, indent=2))
