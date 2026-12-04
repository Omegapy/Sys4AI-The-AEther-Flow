"""Recompute the unconstrained scalar algebra, strain elimination, and optical controls."""
from pathlib import Path
from itertools import product
import json, math
import sympy as sp

P, eta = sp.symbols("P eta", real=True)
z = 2*(P**2-1)/(P**2+1)**2
f = (1-eta)*4*P**3/(1+P**2)**2+eta*(1+z)
def dz(q): return sp.factor(sp.diff(q,P)/sp.diff(z,P))
fz, fzz = dz(f), dz(dz(f))
D, M = (sp.factor(f-i*z*fz) for i in (2,1))
N=sp.factor(fz**2*M-f*fzz*(f-3*z*fz))
u=P**2-1
B0=(4-2*u-3*u**2)/(2*(2-u))
B1=(16-12*u**2-u**3)/(8*P*(2-u))
H=(1-eta)**2*B0+2*eta*(1-eta)*B1+eta**2
a,l,h=sp.factor(z*fz/f), sp.factor(z**2*fzz/f), sp.factor(D/f)
E=sp.factor(2*f**2-2*f*z*fz-(z*fz)**2+3*f*z**2*fzz)
S=sp.factor(1+z*fz/(4*f)+3*z*(fz+2*z*fzz)/(4*D))
c2=sp.factor(-z**2*N/(M*E))
# Logarithmic derivatives of r^4=M^4/(fD) and b^4=z^4*f/D^3.
r4=sp.factor(M**4/(f*D))
b4=sp.factor(z**4*f/D**3)
thermo=sp.factor(-sp.diff(r4,P)/r4* b4/sp.diff(b4,P))
residuals=dict(fz=sp.factor(fz-((1-eta)*P+eta)),fzz=sp.factor(fzz-(1-eta)*(P**2+1)**3/(4*P*(3-P**2))),
               numerator=sp.factor(N-eta*H),curvature=sp.factor(E-2*f*D*S),energy_speed=sp.factor(c2-thermo))
assert all(x==0 for x in residuals.values())
# Take the stationary strain entries prior to applying the thermodynamic comparison.
q=sp.Rational
def point(p,e):
    sub={P:p,eta:e}
    aa,ll,hh=(sp.factor(x.subs(sub)) for x in (a,l,h))
    C=sp.Matrix([[-q(1,4),(aa-q(1,2))/2,-q(1,2)],[(aa-q(1,2))/2,q(3,4)-aa+ll,q(1,2)-aa],[-q(1,2),q(1,2)-aa,2]])/2
    v=sp.Matrix([(aa-1)/2,(1-aa)/2+ll,1-aa])
    stiffness=1-aa+2*ll-(v.T*C.inv()*v)[0]
    inertia=-hh*(1-aa-(1-aa)**2/(hh/2))
    c=sp.factor(stiffness/inertia)
    assert c==sp.factor(thermo.subs(sub)) and inertia>0
    return {k:str(v) for k,v in dict(P=p,eta=e,b=sp.N(b4.subs(sub)**q(1,4),17),kinetic_per_rho=sp.N(r4.subs(sub)**q(1,4),17),normalized_inertia=inertia,curvature_strain_det=sp.factor(C.det()),c2=c,c2_decimal=sp.N(c,17)).items()}
optics=[]
for label,lam,gamma,Bsq,rho,k,expected in [
 ('preliminary dimensionless control',1,q(2),q(1,16),1,(0,1),q(4,5)),
 ('affine investigator',1,1,q(1,9),2,(1,2),q(47,55)),
 ('displacement investigator and assigned referee',1,q(8,3),q(1,16),1,(3,4),q(21,25)),
 ('affine assigned referee',1,q(3,2),q(1,25),1,(2,3),q(337,364))]:
    # The preliminary paper fixes only the response ratio; the other inputs in its row are an illustrative compatible realization.
    kx,ky=k; n=sp.Matrix([kx,ky,0]); n2=n.dot(n)
    right=sp.Matrix([ky,-kx,0]); ordinary=sp.Matrix([0,0,1])
    eps=sp.diag(lam+2*gamma*Bsq,lam,lam)
    O=lam*(sp.eye(3)-n*n.T/n2)*eps.inv()
    cp=q(lam)/(lam+2*gamma*Bsq)
    assert O*ordinary==ordinary and O*right==expected*right and n.dot(right)==0
    optics.append(dict(preparation=label,weak_b=str(lam*Bsq/rho),response_ratio=str(2*gamma*Bsq/lam),perpendicular_c2=str(cp),direction=k,extraordinary_c2=str(expected),perpendicular_time_ratio=str(sp.sqrt(1/cp))))
k=sp.Matrix([2,-3,6]); U=sp.Matrix([3,2,0])
assert k.cross(k)==sp.zeros(3,1) and k.cross(U)!=sp.zeros(3,1)
rho0,T,ik,dr,du,rd=sp.symbols("rho0 T ik dr du rd")
assert sp.expand(ik*(dr-rd*T)+rd*(du+ik*T)-(ik*dr+rd*du))==0
A=sp.Matrix([[0,rho0],[0,0]])
assert A**2==sp.zeros(2) and A.subs(rho0,2).rank()==1
pts=[point(p,e) for p,e in [(q(17,16),q(2,5)),(q(13,12),q(3,7)),(q(18,17),q(3,7)),(q(35,33),q(5,11)),(q(7,5),q(1,8))]]
assert pts[0]['c2']=='-3927487632462900/6469955933485379411' and pts[-1]['c2']=='1027860/3045792371'
rtime=1/(2*math.pi*math.sqrt(-float(sp.Rational(pts[0]['c2']))))
assert q(1,8)<q(1050,6877)<q(28,169)<q(2688,15125)<q(24,47)<q(5,7)<q(3,4)
print(json.dumps(dict(sympy=sp.__version__,zero_symbolic_residuals={k:str(v) for k,v in residuals.items()},material_points=pts,optical_preparations=optics,physical_variables={'projected_density_gauge_residual':0,'oblique_wavevector':list(map(int,k)),'excluded_covariant_velocity':list(map(int,U)),'excluded_curl':list(map(int,k.cross(U))),'dust_symbol_rank_and_square':[1,0]},weak_enclosures=['1/8','1050/6877','28/169','2688/15125','24/47','5/7','3/4'],efold_in_light_crossing_times=rtime),indent=2))
