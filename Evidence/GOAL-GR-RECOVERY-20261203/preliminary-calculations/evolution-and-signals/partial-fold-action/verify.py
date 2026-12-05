"""Check a one-variable stationary continuation of the incremental action at its null-field fold."""
import json
from itertools import combinations_with_replacement
import sympy as s

r=s.sqrt(2)
beta=1+r
I=s.eye(4)
G=s.diag(-1,1,1,1)
e=s.Matrix([1,0,0,0])
E=e*e.T
F=s.Matrix([[0,-1,0,0],[1,0,0,-1],[0,0,0,0],[0,1,0,0]])
pairs=list(combinations_with_replacement(range(4),2))
basis=[]
for i,j in pairs:
    entry=s.zeros(4)
    entry[i,j]=entry[j,i]=1
    basis.append(entry)

def coords(v):
    return s.Matrix([v[i,j] for i,j in pairs])

def dual(v):
    return s.Matrix([v[i,j] if i==j else 2*v[i,j] for i,j in pairs])

def simple(v):
    return v.applyfunc(s.expand)

H=s.Matrix([[3+2*r,0,0,-2-r],[0,1+r,0,0],[0,0,-1-r,0],[-2-r,0,0,1]])
stress0=F*G*F.T
seed_derivatives=[]
curvature_derivatives=[]
for B in basis:
    dP=(B[0,0]*I-B)/2-B.trace()*(I/2-E)/2
    seed_derivatives.append(dual(dP))
    dg=(B[0,0]-B.trace())*G+B-2*(B*E+E*B-B[0,0]*E)
    dgi=-G*dg*G
    dC=F*dgi*F.T
    dT=dC-dg*(stress0*G).trace()/4-G*(dC*G+stress0*dgi).trace()/4
    curvature_derivatives.append(coords(B+beta*dT))
A=s.Matrix.hstack(*seed_derivatives)
J=s.Matrix.hstack(*curvature_derivatives)
hessian=simple(-A.T*J)
assert A==A.T and A.det()!=0 and hessian==hessian.T
assert simple(J*coords(H))==s.zeros(10,1)
w=simple(A*coords(H))
assert simple(J.T*w)==s.zeros(10,1) and w[9]==r/2
minor=s.simplify(hessian[:9,:9].det(method="domain-ge"))
assert minor!=0

# Direct third derivative of the original auxiliary density at fixed K.
# Series coefficients are ordinary Taylor coefficients in Z=I+tH.
tr=[0]+[s.expand((H**j).trace()) for j in range(1,4)]
det=[1,tr[1],s.expand((tr[1]**2-tr[2])/2),
     s.expand((tr[1]**3-3*tr[1]*tr[2]+2*tr[3])/6)]
sqrt_det=[s.S.One]
inverse_sqrt=[s.S.One]
for j in range(1,4):
    sqrt_det.append(s.expand((det[j]-sum(sqrt_det[i]*sqrt_det[j-i] for i in range(1,j)))/2))
    inverse_sqrt.append(s.expand(-sum(sqrt_det[i]*inverse_sqrt[j-i] for i in range(1,j+1))))
h=H[0,0]
zinv=[(-H)**j for j in range(4)]
M=[zinv[j]-2*(-h)**j*E for j in range(4)]
P=[]
for j in range(4):
    matrix=s.zeros(4)
    for i in range(j+1):
        value=(zinv[i]+(h*zinv[i-1] if i else s.zeros(4)))/2-(E if i==0 else s.zeros(4))
        matrix+=inverse_sqrt[j-i]*value
    P.append(simple(matrix))
def pairing(a,b):return (a.T*b).trace()
def coefficient(j):
    l0=-inverse_sqrt[j]-(h*inverse_sqrt[j-1] if j else 0)
    legendre=pairing(P[j],beta*stress0)-(pairing(P[j-1],H) if j else 0)
    maxwell=-beta*sum(sqrt_det[j-i-k]*(F*M[i]*F.T*M[k]).trace()
                     for i in range(j+1) for k in range(j-i+1))/4
    return s.expand(l0+legendre+maxwell)
assert coefficient(1)==coefficient(2)==0
cubic=s.expand(6*coefficient(3))
assert cubic==42+30*r
assert s.expand(w[9]*cubic)>0
print(json.dumps({"seed_hessian_determinant":str(A.det()),"transverse_nine_variable_hessian_determinant":str(minor),
                  "mixed_reduced_derivative_for_K33":str(w[9]),"third_derivative_at_fixed_curvature":str(cubic),
                  "rank_of_stationary_hessian":9,"negative_K33_side_has_two_nearby_stationary_points":True},
                 sort_keys=True,indent=2))
