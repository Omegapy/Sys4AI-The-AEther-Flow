"""Independent, standard-library checks of local affine clock correspondence.

Run from any directory with Python 3.12: python -I -B check_synthesis.py
The coordinate Taylor intervals use f^2=E^2-P^2 and f B=P. No project
calculation code is imported. Exact rational results are kept as strings.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import cos, factorial, isqrt, prod, sin, sqrt
import json


def transpose(matrix):
    return list(map(list, zip(*matrix)))


def dot(left, right):
    return sum(a * b for a, b in zip(left, right))


def mm(a, b):
    return [[dot(row, col) for col in transpose(b)] for row in a]


def det(a):
    if len(a) == 1:
        return a[0][0]
    return sum((-1)**j * a[0][j] * det([row[:j] + row[j+1:] for row in a[1:]])
               for j in range(len(a)))


def inv(a):
    n = len(a)
    cof = [[(-1)**(i+j) * det([row[:j] + row[j+1:] for row in a[:i]+a[i+1:]])
            for j in range(n)] for i in range(n)]
    return [[F(v, det(a)) for v in row] for row in transpose(cof)]


def seed_check():
    c = [[2, 1, 0, 0], [0, 1, 1, 0], [0, 0, 1, 1], [0, 0, 0, 1]]
    signature = [[(-1 if i == 0 else 1) * int(i == j) for j in range(4)] for i in range(4)]
    g = mm(mm(transpose(c), signature), c)
    rho, mu, volume = F(5), F(7, 2), F(abs(det(c)))
    u = [dot(row, [F(5,3), F(4,3), 0, 0]) for row in inv(c)]
    ell = [dot(row, u) for row in g]
    assert dot(u, ell) == -1 and det(g) == -volume**2
    n = volume*rho/mu
    jden = [n*v for v in u]
    y = [[rho*(F(g[i][j], 2) + ell[i]*ell[j]) for j in range(4)] for i in range(4)]
    assert all(det([row[:size] for row in y[:size]]) > 0 for size in range(1,5))
    yj = [dot(row, jden) for row in y]
    w = dot(jden, yj)
    dy = rho**2*volume/4
    assert det(y) == dy**2 and w == rho*n**2/2
    s = mu**2*w/(4*dy)
    iy = inv(y)
    pi = [[s*(iy[i][j]-2*jden[i]*jden[j]/w) for j in range(4)] for i in range(4)]
    assert pi == [[volume*v for v in row] for row in inv(g)]
    assert [-mu**2*t/(2*dy) for t in yj] == [mu*t for t in ell]
    assert -mu*w/(2*dy) == -n
    return {"volume": str(volume), "proper_mass_density": str(rho), "per_particle_mass":str(mu),
            "seed_principal_minors_positive":True, "recovered_inverse_metric_density":True,
            "current_and_oscillator_mass_variations":True}


def oscillator_checks():
    count = reslice = zeros = 0
    for p, q in product(map(F, [-2, 0, 1]), repeat=2):
        for m, k in [(F(3,2), F(1)), (F(2),F(2))]:
            om = k*k
            energy = (p*p+om**2*q*q)/2
            mu = m+energy
            for C,S in [(F(3,5),F(4,5)),(F(0),F(-1)),(F(1),F(0))]:
                for dp,dq,dh,df in [(F(1),F(2),F(3),F(2)),(F(-3),F(1),F(2),F(-1))]:
                    # Disk coordinates v,w are x,y divided by sqrt(mu), with angle -omega*T.
                    dT = (dh+(dp*q+p*dq)/2)/m
                    x,y=C*p/k+S*k*q, C*k*q-S*p/k
                    dx=C*dp/k+S*k*dq + om*y*dT
                    dy=C*k*dq-S*dp/k - om*x*dT
                    assert -(dh+p*dq)/mu == -dT-(x*dy-y*dx)/(2*mu)
                    assert mu*(1-om*(x*x+y*y)/(2*mu)) == m
                    assert (C*x-S*y)*k == p and (S*x+C*y)/k == q
                    zeros += int(p == q == 0)
                    count += 1
                    # Same physical clocks on tau'=tau+f, old time t=-f on tau'=0.
                    pt,qt = C*p-om*S*q, C*q+S*p/om
                    dqt = C*dq+S*dp/om -pt*df
                    dpt = C*dp-om*S*dq +om**2*qt*df
                    dexact = (pt*dqt+qt*dpt-p*dq-q*dp)/2
                    assert -mu*df-pt*dqt+p*dq == -m*df-dexact
                    reslice += 1
    # At B=0, p=y,q=x with m=omega=1, retaining numerical p,q on tau'=tau+z
    # changes dD by -dmu wedge dz. At (x,y)=(1,0) this is -dx wedge dz.
    return {"strict_chart_directional_controls":count,"zero_amplitude_directions":zeros,
            "physical_slice_directional_controls":reslice,"reprepared_dD_xz_difference_at_x1y0":-1}


def weighted_columns():
    def cross(a,b):
        return [a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3] for i in range(3)]
    def columns(a,b,da,db):
        w,dw=3,[2,3,5]
        base=cross(a,b)
        return [[dw[i]*base[k]+w*(cross(da[i],b)[k]+cross(a,db[i])[k])
                 for k in range(3)] for i in range(3)]
    eye=[[1,0,0],[0,1,0],[0,0,1]]
    a,b=[1,0,0],[2,0,0]
    zero_matrix=[[0,0,0] for _ in range(3)]
    atzero=columns(a,b,zero_matrix,eye)
    assert atzero==[[0,0,0],[0,0,3],[0,-3,0]] and det(atzero)==0
    # Covectors of x+xz and y+yz with genuine symmetric Hessians at the origin.
    ax=[[0,0,1],[0,0,0],[1,0,0]]
    by=[[0,0,0],[0,0,1],[0,1,0]]
    away=columns([1,0,0],[0,1,0],ax,by)
    assert det(away)==99
    return {"nonconstant_weight":3,"weighted_zero_rank_two_columns":atzero,
            "missing_zero_condition_determinant":det(away)}


@dataclass(frozen=True)
class I:
    lo: F
    hi: F

    @classmethod
    def point(cls,x):
        return cls(F(x),F(x))

    def __neg__(self):
        return I(-self.hi,-self.lo)

    def __add__(self,other):
        return I(self.lo+other.lo,self.hi+other.hi)

    def __sub__(self,other):
        return self + (-other)

    def __mul__(self,other):
        bounds = [x*y for x in (self.lo,self.hi) for y in (other.lo,other.hi)]
        return I(min(bounds),max(bounds))

    def __truediv__(self,other):
        assert other.lo > 0
        return self * I(1/other.hi,1/other.lo)

    def mag(self):
        return max(abs(self.lo),abs(self.hi))


ZERO = (0,0,0)
O = I.point(0)
IND = sorted((z for z in product(range(5),repeat=3) if sum(z)<=4),key=sum)


@cache
def partitions(index):
    return [(i,tuple(x-y for x,y in zip(index,i)))
            for i in product(*(range(x+1) for x in index))]


def scalar(value):
    return {ZERO:I.point(value)}


def add(a,b):
    return {i:a.get(i,O)+b.get(i,O) for i in a.keys() | b.keys()}


def minus(a,b):
    return add(a,{i:-v for i,v in b.items()})


def mul(a,b):
    return {i:sum((a[j]*b[k] for j,k in partitions(i) if j in a and k in b),O)
            for i in IND}


def root_interval(t):
    denom=10**12
    def low(x):
        return F(isqrt(x.numerator*denom**2//x.denominator),denom)
    lo,hi=low(t.lo),low(t.hi)
    return I(lo,hi if hi*hi==t.hi else hi+F(1,denom))


def jet_sqrt(q):
    f = {ZERO:root_interval(q[ZERO])}
    for index in IND[1:]:
        inner = sum((f[j]*f[k] for j,k in partitions(index) if j!=ZERO and k!=ZERO),O)
        f[index] = (q[index]-inner)/(I.point(2)*f[ZERO])
    return f


def jet_quotient(p,f):
    out = {}
    for index in IND:
        rest=sum((f[j]*out[k] for j,k in partitions(index) if j!=ZERO),O)
        out[index]=(p.get(index,O)-rest)/f[ZERO]
    return out


def trig(axis,R):
    sc,cc=I(-R,R),I(1-R*R/2,F(1))
    output=[]
    for cycle in [(sc,cc,-sc,-cc),(cc,-sc,-cc,sc)]:
        output.append({tuple(n if axis==k else 0 for k in range(3)):
                       cycle[n%4]*I.point(F(1,factorial(n))) for n in range(5)})
    return output


def rotations(eta,R):
    (sx,_),(sy,_),(sz,cz)=[trig(axis,R) for axis in range(3)]
    rz=minus(scalar(1),cz)
    lx,ly = mul(scalar(eta),mul(sy,rz)),mul(scalar(-eta),mul(sx,rz))
    px,py = mul(scalar(eta),mul(sy,sz)),mul(scalar(-eta),mul(sx,sz))
    energy = minus(minus(scalar(3),mul(lx,lx)),mul(ly,ly))
    rad=minus(minus(mul(energy,energy),mul(px,px)),mul(py,py))
    f=jet_sqrt(rad)
    bx,by=jet_quotient(px,f),jet_quotient(py,f)
    B=[bx,by,{}]
    def deriv(vals,idx,axis):
        n=tuple(x+int(k==axis) for k,x in enumerate(idx))
        return vals.get(n,O)*I.point(prod(factorial(x) for x in n))
    return {(i,n):deriv(B[(i+2)%3],n,(i+1)%3)-deriv(B[(i+1)%3],n,(i+2)%3)
            for i in range(3) for n in IND if sum(n)<=3}


def ceilq(x):
    return F(-(-x.numerator*10**10//x.denominator),10**10)


def response(eta,r):
    target=[[eta/3 if i==j<2 else -2*eta/3 if i==j==2 else F(0)
             for j in range(3)] for i in range(3)]
    exact=rotations(eta,F(0))
    def unit(j):
        return tuple(int(k==j) for k in range(3))
    assert all(exact[i,ZERO]==O for i in range(3))
    assert all(exact[i,unit(j)]==I.point(target[i][j]) for i,j in product(range(3),repeat=2))
    sample=rotations(eta,r*2)
    k2,k3=[ceilq(max(iv.mag() for (_,idx),iv in sample.items() if sum(idx)==n)) for n in (2,3)]
    delta=F(1,10**8)
    radius=F(1,32)
    near=rotations(eta,radius)
    var=ceilq(3*max((near[i,unit(j)]-I.point(target[i][j])).mag()
                    for i,j in product(range(3),repeat=2)))
    ej=ceilq(3*k3*r*r/2+3*delta/(4*r**3))
    ex=ceilq(F(7,4)*(k2*r*r/3+delta/(4*r*r)))
    lower=max(F(0),abs(eta)/3-ej)
    floor=lower-ej-var
    displacement=ceilq(2*ex/floor) if floor>0 else None
    assert (displacement is not None and displacement<radius) == bool(eta)
    return {"eta":str(eta),"r":str(r),"K2":str(k2),"K3":str(k3),
            "marked_jet":[[str(x) for x in row] for row in target],"marked_determinant":str(det(target)),
            "r_box":str(2*r),"R":str(radius),"offset_error":str(delta),
            "center_error":str(ex),"central_derivative_error":str(ej),"ball_variation":str(var),
            "singular_value_floor":str(floor) if floor>0 else None,
            "zero_displacement_upper":str(displacement) if displacement is not None else None}


def finite_edges():
    axis_count=outer_count=0
    for normal,shift,sgn in product(range(3),range(3),(-1,1)):
        for direction in [i for i in range(3) if i!=normal]:
            other=3-normal-direction
            for side in [-1,1]:
                # The two fixed coordinates give the lower bound on distance to each edge.
                fixed=[sgn*(i==shift)+side*(i==other) for i in range(3) if i!=direction]
                if any(fixed):
                    assert sum(v*v for v in fixed)>=1
                    outer_count+=1
                else:
                    axis_count+=1
    assert (axis_count,outer_count)==(12,60)
    # Simpson integration of the original three-component one-form along actual oriented square edges.
    def cov(eta,x):
        a,b,c=x
        E=3-eta**2*(sin(a)**2+sin(b)**2)*(1-cos(c))**2
        px,py=eta*sin(c)*sin(b),-eta*sin(c)*sin(a)
        f=sqrt(E**2-px**2-py**2)
        return (px/f,py/f,0)
    def line(eta,v,w):
        d=[b-a for a,b in zip(v,w)]
        n=32
        def f(j):
            return dot(d,cov(eta,[v[i]+d[i]*j/n for i in range(3)]))
        return sum((1 if j in (0,n) else 4 if j%2 else 2)*f(j) for j in range(n+1))/(3*n)
    def loop(eta,r,i,j,sgn):
        center=[sgn*r*(k==j) for k in range(3)]
        t,u=(i+1)%3,(i+2)%3
        vertices=[[center[k]+r*(a*(k==t)+b*(k==u)) for k in range(3)] for a,b in
                  [(-1,-1),(1,-1),(1,1),(-1,1)]]
        return sum(line(eta,v,vertices[(n+1)%4]) for n,v in enumerate(vertices))
    control=[]
    for e,r in [(-1/8,1/8),(0,1/8),(1/8,1/8),(1/11,1/9)]:
        mat=[[(loop(e,r,i,j,1)-loop(e,r,i,j,-1))/(8*r**3) for j in range(3)] for i in range(3)]
        assert max(abs(mat[i][j]) for i,j in product(range(3),repeat=2) if i!=j)<1e-14
        assert abs(mat[0][0]-mat[1][1])+abs(mat[2][2]+2*mat[0][0])<1e-13
        assert abs(mat[0][0]-e/3)<=abs(e)*r*r/9+1e-14
        control.append({"eta":e,"r":r,"a":round(mat[0][0],13),"H_x_plus":round(loop(e,r,0,0,1),15)})
    r=F(1,8)
    lower=4*r*(1-r*r/6)**2/(3*r*r)
    assert lower==F(146689,13824)
    return {"axis_edges":axis_count,"outside_edges":outer_count,"cutoff_K3_lower":str(lower),
            "oriented_quadrature":control}


if __name__=="__main__":
    fixed=F(527,184)
    assert F(23,8)-F(1,32)/F(23,8)==fixed
    results={"seed":seed_check(),"clock":oscillator_checks(),"density_lower":str(fixed),
             "finite_product_rule":weighted_columns(),
             "quadrature_and_cutoff":finite_edges(),
             "rational_certificates":[response(e,r) for e,r in
                 [(F(-1,8),F(1,16)),(F(0),F(1,16)),(F(1,8),F(1,16)),(F(1,8),F(1,8))]]}
    large=results["rational_certificates"][-1]
    assert F(large["K3"])<F(1,10)<F(results["quadrature_and_cutoff"]["cutoff_K3_lower"])
    print(json.dumps(results,indent=2,sort_keys=True))
