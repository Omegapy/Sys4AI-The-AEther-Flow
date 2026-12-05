"""Exact magnetic Legendre reduction and a uniform sign certificate.

Evaluate the convex combination of the *affine* actions at common K,J,F.
Work in the material rest frame of the reconstructed momentum on its
zero-field-connected purely magnetic branch. The three diagonal curvature
entries x are normalized by rho/2; b=lambda B^2/rho.
"""
import json
import sympy as sp

p, e, y = sp.symbols("p eta y", real=True)
t = (p**2-1)/(p**2+1)
z = sp.factor(t*(1-t))          # z = b*x_1, p=sqrt((1+t)/(1-t)).
fi = 4*p**3/(p**2+1)**2
fd = 1+z
f = sp.factor((1-e)*fi + e*fd)
def prime(term):
    return sp.factor(term.diff(p)/z.diff(p))
fp, fpp = prime(f), prime(prime(f))
assert sp.factor(fp-((1-e)*p+e)) == 0
assert sp.factor(fpp-(1-e)*(p**2+1)**3/(4*p*(3-p**2))) == 0
# Incremental K(Y) changes its axial entry by 1-t and each other
# diagonal entry by 1+t. The contraction of the Maxwell stress with
# its defining momentum vanishes. Thus L_I(K)=L_D(Y) on this branch.
assert sp.factor(fi**2-(1+t)**3*(1-t)) == 0
A = sp.factor(f-z*fp)
D = sp.factor(f-2*z*fp)
assert sp.factor(D.subs(e,0)-4*p/(p*p+1)**2) == 0
assert sp.factor(D.subs(e,1)-(1-z)) == 0
# The stationary equations at the target pi=diag(-1,1,1,1) imply
# x0=x_perp=f^(3/4)/D^(1/4), x1=D^(3/4)/f^(1/4). The dimensionless
# chemical derivative is r=e_rho=A/(f D)^(1/4), b=z f^(1/4)/D^(3/4).
dlogr = sp.factor(prime(A)/A - (fp/f+prime(D)/D)/4)
dlogb = sp.factor(1/z + fp/(4*f) - 3*prime(D)/(4*D))
N = sp.factor(fp**2*(f-z*fp)-f*fpp*(f-3*z*fp))
assert sp.factor(dlogr-z*N/(2*A*f*D)) == 0
assert sp.factor(dlogb-(1/z+fp/(4*f)+3*(fp+2*z*fpp)/(4*D))) == 0
speed = sp.factor(-dlogr/dlogb)
assert sp.factor(speed.subs(e,0)) == 0
assert sp.factor(speed.subs(e,1)+z**2/(2+2*z-z**2)) == 0
assert sp.factor((z**4*f/D**3).subs(e,0)-t**4) == 0
assert sp.factor((z**4*f/D**3).subs(e,1)-z**4*(1+z)/(1-z)**3) == 0

# Divide out eta exactly, then put the quadratic in Bernstein form.
normalized = sp.factor(N/e)
B0 = (3*p**4-4*p**2-3)/(2*(p**2-3))
B1 = (p**6+9*p**4-21*p**2-5)/(8*p*(p**2-3))
B2 = sp.Integer(1)
assert sp.factor(normalized-((1-e)**2*B0+2*e*(1-e)*B1+e**2*B2)) == 0
# Both numerator polynomials are nondecreasing on y=p^2 >= 1.
P0, P1 = 3*y**2-4*y-3, y**3+9*y**2-21*y-5
s = sp.symbols("s", nonnegative=True)
for poly in (P0,P1):
    assert all(v >= 0 for v in sp.Poly(poly.diff(y).subs(y,1+s),s).all_coeffs())
    assert poly.subs(y,sp.Rational(25,16)) < 0
# Denominators of B0,B1 are negative on 1<=p<=5/4; B2=1.
# f>=1, 0<D<=1, so b>=z. z(p) is increasing on [1,sqrt(3)).
# b<=1/8 hence gives p<5/4 uniformly because 1/8 < z(5/4).
z_cap = sp.factor(z.subs(p,sp.Rational(5,4)))
assert z_cap > sp.Rational(1,8)
assert sp.factor(D.subs(e,0).diff(p)-4*(1-3*p**2)/(1+p**2)**3) == 0
assert normalized.subs(p,1).simplify() == 1
# r_b>=0 is not automatic farther from zero. One regular axial
# countercheck changes the sign at a positive intermediate eta.
other = {p:sp.Rational(7,5), e:sp.Rational(1,8)}
other_speed = sp.factor(speed.subs(other))
other_bias_fourth = sp.factor((z**4*f/D**3).subs(other))
assert other_speed > 0 and other_bias_fourth > sp.Rational(1,8)**4
print(json.dumps({
    "slice": "exact affine convex interpolation, comoving pure magnetic rest frame, eta in [0,1]",
    "coordinates": "1<=p<sqrt(3), t=(p^2-1)/(p^2+1), z=t(1-t)=b x_1",
    "chemical_derivative": "r=(f-z f')/(f(f-2z f'))^(1/4)",
    "squared_axial_compression_speed": "-(d log r / dz)/(d log b / dz)",
    "certificate": {"bias":"0<b<=1/8","p_upper":"5/4","larger_z_cap":str(z_cap),
                    "sign":"strictly negative for every eta>0, zero for the incremental endpoint"},
    "separate_axial_sign_change": {"p":"7/5","eta":"1/8","b_fourth_power":str(other_bias_fourth),
                                   "c_squared":str(other_speed), "b_approx":float(other_bias_fourth**sp.Rational(1,4))},
    "scope": "Algebraic stationary chart and axial thermodynamic derivative. The field equations, nondegeneracy in all curvature directions, kinetic signs, and evolution and constraints for physical perturbations have separate obligations."
}, indent=2))
