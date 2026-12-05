"""Check all ten curvature directions and the axial Einstein initial constraints.

For fixed J in the kernel of a simple nonzero magnetic 2-form, an affine
frame can make J point in time, F proportional to dy^dz, and positive K
diagonal. L/L0 and z=(L_D/L0)-1 are scalars, so the common constitutive
function of z applies in the original frame as well. Its full-curvature
Hessian is evaluated with J and F fixed; the physical material current is
varied separately in the axial system.
"""
import json
import sympy as sp

a,c,h,s,z,b=sp.symbols("a c h shear z b",positive=True)
f=sp.Function("f")
l=-sp.sqrt(a/c)*f(b*c)/(2*h)
H=sp.hessian(l,(a,c,h))
fp, fpp = sp.diff(f(z),z), sp.diff(f(z),z,2)
diag_bracket=2*f(z)**2-2*z*f(z)*fp-z**2*fp**2+3*z**2*f(z)*fpp
predicted=f(b*c)*diag_bracket.subs(z,b*c)/(32*sp.sqrt(a)*c**sp.Rational(7,2)*h**5)
assert sp.simplify(H.det()-predicted)==0
# D=f-2z f'>0 implies 0<=z f'/f<1/2, while f''>=0.
# The first three terms divided by f^2 are 2-2v-v^2>3/4.
X=sp.diag(a,c,h,h)
modes={}
for i in range(4):
    for j in range(i+1,4):
        xx=X.copy()
        xx[i,j]=xx[j,i]=s
        magnet_argument=b*(xx[1,1]-xx[0,1]**2/xx[0,0])
        deformed=-xx[0,0]*f(magnet_argument)/(2*sp.sqrt(xx.det()))
        ratio=sp.factor(sp.diff(deformed,s,2).subs(s,0)/l)
        expected=(1-2*b*c*sp.diff(f(z),z).subs(z,b*c)/f(b*c)) if (i,j)==(0,1) else 1
        assert sp.simplify(ratio-expected/(X[i,i]*X[j,j]))==0
        modes[str(i)+str(j)]= "D/(f*x0*x1)" if (i,j)==(0,1) else "1/(xi*xj)"
# The remaining fourth diagonal direction is transverse trace-free.
xx=X.copy()
xx[2,2]+=s
xx[3,3]-=s
asym=-a*f(b*c)/(2*sp.sqrt(xx.det()))
assert sp.factor(sp.diff(asym,s,2).subs(s,0)/l-1/h**2)==0

# ADM constraints on an initially flat homogeneous slice with K^i_j=-H delta^i_j.
# Give the Fourier mode arbitrary proper dust density and longitudinal velocity.
# The coordinate flux F23 stays fixed. A transverse metric trace changes proper B.
k, kap, rho, er, BeB = sp.symbols("k kappa rho e_rho B_times_e_B",positive=True)
drho,vhat=sp.symbols("delta_rho delta_v")
sigma=kap*er*drho/(k*k+kap*BeB)
dx=kap*rho*er*vhat/(sp.I*k)
delta_L=sp.diag(dx,-dx/2,-dx/2) # perturbation of the mixed extrinsic curvature
hamiltonian=2*k*k*sigma - 2*kap*(er*drho-BeB*sigma)
momentum=sp.I*k*(delta_L[0,0]-sp.trace(delta_L))-kap*rho*er*vhat
assert sp.factor(hamiltonian)==0 and sp.factor(momentum)==0
assert sp.trace(delta_L)==0
# Two opposite characteristic roots; density is a physical scalar on this slice.
err, cs2 = sp.symbols("e_rhorho c_squared")
acoustic=sp.Matrix([[0,rho],[err/er,0]])
assert sp.factor(acoustic.det()+rho*err/er)==0
print(json.dumps({
  "curvature_dimensions": {"three_diagonal":"positive determinant when f>0, D>0, f''>=0 and f'>=0",
      "transverse_trace_free":"negative", "six_shear_second_derivatives_over_negative_l":modes},
  "Fourier_initial_data":"arbitrary delta rho and delta v parallel to magnetic flux, k nonzero; delta h22=delta h33=sigma, other delta h=0, tr(delta K^i_j)=0",
  "sigma":"kappa e_rho delta_rho/(k^2+kappa B e_B)",
  "constraint_residuals":{"Hamiltonian":str(sp.factor(hamiltonian)),"longitudinal_momentum":str(sp.factor(momentum))},
  "high_frequency":"metric and its spatial first derivatives are O(k^-2), O(k^-1); mixed extrinsic curvature changes by O(k^-1). The fixed coordinate magnetic flux gives delta B=-B sigma.",
  "scope":"Algebra at the homogeneous initial slice and the frozen material block. The Einstein gauge conditions, full source variation, phase transport and time-dependent evolution require the accompanying field arguments."
},indent=2))
