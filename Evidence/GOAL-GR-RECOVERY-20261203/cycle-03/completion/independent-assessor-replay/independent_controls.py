"""Independent rational, radical and symbolic controls for the prepared affine evolution assessment."""
from itertools import combinations_with_replacement
from pathlib import Path
import json
import sympy as sp

rows = {}
M = sp.Matrix
I = sp.eye
R = sp.Rational
G = sp.diag(-1, 1, 1, 1)
pairs = list(combinations_with_replacement(range(4), 2))


def record(name, condition, **observed):
    assert condition, (name, observed)
    rows[name] = {key: str(value) for key, value in observed.items()}


def zero(matrix):
    return all(sp.simplify(value) == 0 for value in matrix)


def components(matrix):
    return M([matrix[a, b] for a, b in pairs])


B = M([[1, 0, 0, 0], [1, 2, 0, 0], [0, 1, 2, 0], [1, 0, 1, 1]])
Y = B * B.T
J = M([1, 2, -1, 3])
mu = 3
W = J.dot(Y * J)
d = sp.sqrt(Y.det())
scale = mu**2 * W / (4*d)
pi = scale*(Y.inv() - 2*J*J.T/W)
vol = sp.sqrt(-pi.det())
g = vol*pi.inv()
nj = sp.sqrt(-J.dot(g*J))
ell = g*J/nj
rho = mu*nj/vol
record("constitutive inverse and source variations", zero(Y-rho*(g/2+ell*ell.T))
       and zero(-mu**2*Y*J/(2*d)-mu*ell) and -mu*W/(2*d)==-nj
       and (pi*Y).trace()/2+scale==mu*nj, seed_det=Y.det(), current_norm=nj, density=rho)

eps=R(1,16)
x,z=sp.symbols('x z', real=True)
D=3-eps**2*(2+sp.cos(x)**2/2+3*sp.cos(z)**2/2)
P=M([-eps*sp.sin(z)+eps**2*(sp.cos(x)+sp.cos(z)),0,-eps**2*sp.cos(z)])
S=D**2-P.dot(P)
curl=(P[0]/sp.sqrt(S)).diff(z)-(P[2]/sp.sqrt(S)).diff(x)
at={x:0,z:0}
mark=sp.simplify((curl*S**R(3,2)).subs(at))
bound=R(1,64)/(R(191,64)*(1-R(19,764))**2)
record("rotating constrained torus",mark==-eps*(D.subs(at)**2-P[2].subs(at)**2)
       and mark<0 and bound==R(3056,555025) and bound<R(1,16),
       marked_momentum=P.subs(at).T, scaled_vorticity=mark, uniform_bias_bound=bound)
v,alpha,Ivar,omega,m=sp.symbols('v alpha I omega m',positive=True)
q=sp.sqrt(2*Ivar/omega)*sp.sin(alpha)
p=sp.sqrt(2*Ivar*omega)*sp.cos(alpha)
oneform=[sp.trigsimp(p*sp.diff(q,t)-sp.diff(p*q/2,t)) for t in (Ivar,alpha)]
record("clock contact on the prepared patch",oneform==[0,Ivar] and
       sp.simplify((-m-omega*Ivar).subs(Ivar,(1/v-m)/omega)+1/v)==0,
       coefficients_I_and_alpha=oneform, perturbing_theta_by_x_adds="dx")

jet_variables=[(a,b,c) for a in range(4) for b,c in pairs]
columns=[]
for upper,k,j in jet_variables:
    def W(a,b,c):
        return int((a,min(b,c),max(b,c))==(upper,k,j))
    columns.append(M([W(0,d,b) - int(d==0)*sum(W(a,a,b) for a in range(4))
                      for b in range(4) for d in range(4)]))
full=M.hstack(*columns)
sym=M([[R(1,2)*(full[4*b+d,c]+full[4*d+b,c]) for c in range(40)] for b,d in pairs])
record("raw connection jet invisible to Ricci", full.rank()==13 and sym.rank()==10
       and zero(full[:,jet_variables.index((1,2,2))]), full_ricci_rank=full.rank(),
       symmetric_rank=sym.rank(), invisible_normal_derivative="W^1_22", curvature_component_change="R^1_202 = 1")

xi=M([2,-1,2])
b=M([R(1,4),R(1,3),-R(1,5)])
def symbol(b):
    a=b.dot(xi)
    return M.vstack(M.hstack(M([[0]]),xi.T,M([[R(4,3)]])),
                    M.hstack(xi,xi*b.T-a*I(3),sp.zeros(3,1)),
                    M([[0,0,0,0,-a]]))
A=symbol(b)
a=b.dot(xi)
spectral_residual=(A*A-9*I(5))*(A+a*I(5))
altered=A.copy()
altered[1,4]+=1
altered[2,4]+=2
bad=(altered*altered-9*I(5))*(altered+a*I(5))
null=symbol(xi/3)
record("five component symbol and two adverse controls",
       zero(spectral_residual) and A.eigenvals()=={-3:1,3:1,-a:3}
       and not zero(bad) and zero((null*null-9*I(5))*(null+3*I(5)))
       and len((null+3*I(5)).nullspace())<null.eigenvals()[-3],
       timelike_separation=9-a*a, eigenvalues=A.eigenvals(), modified_residual_rank=bad.rank(),
       null_root_algebraic_multiplicity=null.eigenvals()[-3],
       null_root_geometric_multiplicity=len((null+3*I(5)).nullspace()))

J=M([1,0,0,0])
q=G*J
l=M([-1,1,0,0])
e=M([0,0,1,0])
F=l*e.T-e*l.T
q0=q*q.T
basis=[]
for a,b in pairs:
    E=sp.zeros(4)
    E[a,b]=E[b,a]=1
    basis.append(E)

def derivatives(H, second=False):
    y=H*J
    q1=y*q.T+q*y.T+H[0,0]*q0
    r1=(-H[0,0]-(G*H).trace())/2
    u=-G*H*G
    i1=2*(u*F*G*F.T).trace()
    if not second:
        return r1*(G+2*q0)+H+2*q1,F*u*F.T-G*i1/4
    r2=(-H[0,0]**2+(G*H*G*H).trace())/2+r1**2
    q2=2*(y*y.T+H[0,0]*(y*q.T+q*y.T)+H[0,0]**2*q0)
    v2=2*G*H*G*H*G
    i2=2*(v2*F*G*F.T).trace()+2*(u*F*u*F.T).trace()
    return r2*(G+2*q0)+2*r1*(H+2*q1)+2*q2,F*v2*F.T-G*i2/4-H*i1/2

D0=M.hstack(*[components(derivatives(H)[0]) for H in basis])
D1=M.hstack(*[components(derivatives(H)[1]) for H in basis])
bias=sp.symbols('beta')
pol=sp.factor((D0+bias*D1).det()/D0.det())
rad=sp.sqrt(2)
star=1+rad
mat=D0+star*D1
H=sp.diag(rad,0,1-rad,1)
H[0,1]=H[1,0]=-1
left=M([1+rad if (a,b)==(0,0) else 2+2*rad if (a,b)==(0,1)
        else 2+rad if (a,b)==(3,3) else 1 if (a,b)==(1,1) else 0 for a,b in pairs])
z2,t2=derivatives(H,True)
hessian=sp.simplify(left.dot(components(z2+star*t2)))
expected=(1+2*bias)*(1+2*bias-bias**2)
record("rotated null Maxwell ten coordinate fold",
       sp.expand(pol-expected)==0 and mat.rank()==9 and zero(mat*components(H))
       and zero(left.T*mat) and hessian==-6-3*rad,
       determinant_ratio=pol, positive_fold=star, rank=mat.rank(),
       contracted_hessian=hessian, null_direction="x", polarization="y")

v=rad-1
gamma=1/sp.sqrt(1-v*v)
mass=2*gamma
w=2*gamma*v
e0=1/(1-v)
es=R(1,18)
Z=(1-e0-es)/2
speed=sp.simplify(-Z*(1+v)**2*star)
record("separate transverse constrained crossing with scalar speed 1/3",
       sp.simplify(mass*w-2)==0 and sp.simplify(1-2*Z-e0-es)==0
       and sp.simplify(2*v/(1-v)**2-star)==0 and sp.simplify(speed-(R(19,18)+5*rad/9))==0,
       hamiltonian=sp.simplify(1-2*Z-e0-es), momentum=sp.simplify(mass*w-2),
       Z=sp.simplify(Z), d_beta_dt=speed, d_tau_dt=1/gamma)

output=Path(__file__).with_name("independent-controls.json")
output.write_text(json.dumps({"engine":"SymPy "+sp.__version__, "checks":rows},sort_keys=True,indent=2)+"\n")
print(len(rows),"independent controls passed")

