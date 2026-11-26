"""Geometric controls in units c0 = mu = rho0 = 1, K = 2/3."""
from fractions import Fraction as F

d = F(1, 1000)
L = (1 + d)**3 - 1
old_bound = 3*(2*d + d*d) + 2*d
add_bound = d*(2-d)/(1-d)**2 + 2*d
quartic_bound = add_bound + 36*L**2*(1+d)**4 + 8*L**3*(1+d)
assert max(old_bound, add_bound, quartic_bound) < F(9, 1000)

# chi(t,X) = (X1 + s X2 + V t, X2, X3). Pull a lab covector back to material.
s, V = d, F(2, 5)
xi = (F(3), F(4), F(0))
k = (xi[0], xi[1] - s*xi[0], xi[2])
Omega, omega = F(5), F(5) + V*k[0]
norm_sq = (1+s*s)*k[0]**2 + 2*s*k[0]*k[1] + k[1]**2 + k[2]**2
assert norm_sq == sum(c*c for c in xi) == Omega**2
assert norm_sq - (omega-V*k[0])**2 == 0
assert omega**2 - norm_sq == F(336,25)
for p in [(0,0,1),(k[1],-k[0],0)]:
    assert sum(x*y for x,y in zip(p,k)) == 0
splits = [F(1,100)*(lam**2-1) for lam in (1-d,1+d)]
assert splits == [F(-1999, 100000000),F(2001, 100000000)]
increment = 12*(1+d)**2*d**2
assert increment == F(3006003,250000000000)
# Conformal factor a(tau) = 1/(1-H*tau). Prime denotes d/dtau.
H, tau = F(1,7), F(2,3)
a = 1/(1-H*tau)
ap, app = H*a*a, 2*H**2*a**3
assert -(a*app-ap*ap) == -H**2*a**4
assert ap*ap == H**2*a**4
assert 6*app/a**3 == 12*H**2
print("Open-domain estimates below 9/1000; both polarizations are volume free.")
print("Moving cone residual = 0. Without the frequency shift: omega^2-k.B.k =",omega**2-norm_sq)
print("Mixture differences:",*splits,"; longitudinal squared-speed change:",increment)
print("Conformal scalar curvature:",6*app/a**3,"in the selected length units.")
