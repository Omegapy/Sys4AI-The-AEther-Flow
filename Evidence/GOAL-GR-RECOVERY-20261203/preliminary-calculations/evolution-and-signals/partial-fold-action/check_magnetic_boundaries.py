"""Challenge the added density variable at two exact pure magnetic preparations."""
from itertools import combinations_with_replacement
import json
import sympy as s

b=s.symbols("b",real=True)
I=s.eye(4); G=s.diag(-1,1,1,1)
e=s.Matrix([1,0,0,0]); E=e*e.T
F=s.zeros(4);F[1,2]=1;F[2,1]=-1
C=F*G*F.T
pairs=list(combinations_with_replacement(range(4),2))
coord=lambda M:s.Matrix([M[i,j] for i,j in pairs])
dual=lambda M:s.Matrix([M[i,j]*(1 if i==j else 2) for i,j in pairs])
seed=[];curvature=[];dn=[]
for i,j in pairs:
    v=s.zeros(4);v[i,j]=v[j,i]=1
    seed.append(dual((v[0,0]*I-v)/2-v.trace()*(I/2-E)/2))
    dg=(v[0,0]-v.trace())*G+v-2*(v*E+E*v-v[0,0]*E)
    dgi=-G*dg*G;dC=F*dgi*F.T
    dT=dC-dg*(C*G).trace()/4-G*(dC*G+C*dgi).trace()/4
    curvature.append(coord(v+2*b*dT))
    dn.append(v.trace()-v[0,0])
A=s.Matrix.hstack(*seed);J=s.Matrix.hstack(*curvature);dn=s.Matrix(dn)
assert s.factor(J.det()-(1-b)**2*(1+b)**7*(1-2*b))==0
baseK=I+2*b*(C-G*(C*G).trace()/4)
assert baseK==s.diag(1+b,1+b,1+b,1-b)
results={}
for value in (s.Rational(1,2),s.S.One):
    M=-A.T*J.subs(b,value)
    assert M==M.T
    kernels=M.nullspace()
    border=M.row_join(-dn).col_join(dn.T.row_join(s.zeros(1)))
    columns=s.eye(10)[:,[pairs.index((1,3)),pairs.index((2,3))]]
    shear_border=M.row_join(-columns).col_join(columns.T.row_join(s.zeros(2)))
    results[str(value)]={"seed_to_curvature_rank":J.subs(b,value).rank(),
                         "density_derivatives_on_kernel":[str(dn.dot(k)) for k in kernels],
                         "density_bordered_rank":border.rank(),"density_bordered_determinant":str(border.det()),
                         "shear_pair_bordered_rank":shear_border.rank(),"shear_pair_bordered_determinant":str(shear_border.det()),
                         "prescribed_curvature_rank":baseK.subs(b,value).rank()}
    if value==1:
        assert kernels==[columns[:,0],columns[:,1]] and shear_border.det()==16 and border.rank()==9
    else:
        assert dn.dot(kernels[0])==s.Rational(1,3) and border.det()==-s.Rational(729,8192)

a,c,rho,energy,kappa=s.symbols("H_A H_C rho e kappa")
da=(kappa*energy-3*a**2)/2
dc=-kappa*energy-da-a**2-a*c-c**2
dr=-(2*a+c)*rho; de=-4*a*energy
constraint=a**2+2*a*c-kappa*(rho+energy)
dconstraint=s.expand(2*(a+c)*da+2*a*dc-kappa*(dr+de))
assert s.expand(dconstraint+(2*a+c)*constraint)==0
assert s.factor((2*de/rho-2*energy*dr/rho**2)-(c-2*a)*2*energy/rho)==0
print(json.dumps({"pure_magnetic_determinant":"(1-b)^2 (1+b)^7 (1-2b)","preparations":results,
                  "Hamiltonian_propagation_residual":0,"proper_bias_rate":"(H_C-2H_A)*b"},sort_keys=True,indent=2))
