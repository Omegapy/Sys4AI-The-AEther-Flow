"""Check the comoving Bianchi I constraints, gauge observable and axial clock response."""
import sympy as m
from review_support import local, save

z, f, fp, fpp = m.symbols('z f f1 f2', positive=True)
D=f-2*z*fp
M=f-z*fp
Dprime=-fp-2*z*fpp
S=1+z*fp/(4*f)-3*z*Dprime/(4*D)
dlogZ=(fp/f+Dprime/D)/4
energy_numerator = (3*f+D)/4
energy_numerator_prime = (3*fp+Dprime)/4
weighted_derivative = z*(energy_numerator_prime-energy_numerator*dlogZ)/S
assert m.factor(energy_numerator-weighted_derivative-M)==0
assert m.factor(2*weighted_derivative-z*fp)==0
h1,h2,e,p1,p2,kap=m.symbols('H1 H2 e p1 p2 kappa')
theta=h1+2*h2
C=2*h1*h2+h2**2-kap*e
P=p1+2*p2
doth1=kap*(p1+(e-P)/2)-theta*h1
doth2=kap*(p2+(e-P)/2)-theta*h2
dote=-h1*(e+p1)-2*h2*(e+p2)
assert m.expand(2*(h2*doth1+(h1+h2)*doth2)-kap*dote+2*theta*C)==0
k,r,rho,delta,v,B,eB,T,drdt,s,eps=m.symbols('k r rho delta v B eB T drdt s eps',nonzero=True)
st=kap*r*delta/(k**2+kap*B*eB)
d=kap*rho*r*v/(m.I*k)
assert m.cancel(k**2*st-kap*(r*delta-B*eB*st))==0 and m.expand(m.I*k*d-kap*rho*r*v)==0
assert m.expand(m.I*k*(delta-drdt*T)+drdt*(v+m.I*k*T)-(m.I*k*delta+drdt*v))==0
area=1+eps*s
assert m.simplify(m.diff(B/area,eps).subs(eps,0)+B*s)==0
lam=m.symbols('lambda',positive=True)
assert m.cancel(lam*area*B/area**2-lam*B/area)==0
mu,ph=m.symbols('mu rapidity',positive=True)
chi=m.Matrix([mu*r*m.cosh(ph),-mu*r*m.sinh(ph)])
assert chi.subs(ph,0)==m.Matrix([mu*r,0]) and chi[1].diff(ph).subs(ph,0)==-mu*r
print(save(local/'reviewer-constraints.json',{"enthalpy_and_anisotropy_residuals":0,
      "homogeneous_Einstein_constraint_propagation_residual":0,
      "linear_Hamiltonian_and_momentum_residuals":[0,0],"slicing_residual":0,
      "fixed_coordinate_flux_area_derivative":str(-B*s),"sole_axial_excitation":str(lam*B/area),
      "longitudinal_current_boost_derivative":str(-mu*r),
      "conventions":"mixed extrinsic-curvature perturbation, covariant spatial velocity, angular k with spatial derivative ik"}))
