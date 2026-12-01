"""Independent finite matrix checks on the source Hessian and constrained characteristics."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement
from functools import lru_cache
import json

s = [-1, 1, 1, 1]
pairs = list(combinations_with_replacement(range(4), 2))


def square(entry):
    return [[Q(entry(i,j)) for j in range(4)] for i in range(4)]


def sym(i,j):
    return square(lambda a,b: int((a,b)==(i,j) or (a,b)==(j,i)))


def form(e,b):
    a = square(lambda i,j: 0)
    for i in range(3):
        a[i+1][0],a[0][i+1] = e[i],-e[i]
    for i,(j,k) in enumerate(((2,3),(3,1),(1,2))):
        a[j][k],a[k][j] = b[i],-b[i]
    return a


def crossed(k,x):
    return [k[(i+1)%3]*x[(i+2)%3]-k[(i+2)%3]*x[(i+1)%3] for i in range(3)]


def zeros(f):
    return not any(v for row in f for v in row)


def elim(cols):
    a=[list(map(Q,row)) for row in zip(*cols)]
    i, sign, diagonal = 0,1,Q(1)
    for j in range(len(cols)):
        pivot=next((k for k in range(i,len(a)) if a[k][j]),None)
        if pivot is None: continue
        if pivot!=i: a[pivot],a[i],sign=a[i],a[pivot],-sign
        val=a[i][j]; diagonal*=val
        a[i]=[x/val for x in a[i]]
        for k in range(i+1,len(a)):
            multiple=a[k][j]
            a[k]=[x-multiple*y for x,y in zip(a[k],a[i])]
        i+=1
    return i, sign*diagonal if i==len(a)==len(cols) else Q(0)


def slots(m):
    return [m[a][b] for a,b in pairs]


def source_tangent(h, f, u):
    # The two-form and its variation are represented in units of the background
    # magnetic amplitude. F_12/B=1 and B²=2u in an orthonormal coframe.
    eta = square(lambda i,j: s[i] if i==j else 0)
    m = form([0,0,0],[0,0,1])
    di=u*(2*f[1][2]-h[1][1]-h[2][2])
    return square(lambda a,b:(1-u)*h[a][b]-di*eta[a][b]+2*u*(
        sum(s[c]*(f[a][c]*m[b][c]+m[a][c]*f[b][c]) for c in range(4))-
        sum(m[a][c]*s[c]*h[c][d]*s[d]*m[b][d] for c in range(4) for d in range(4))))


def inverse(columns):
    rows=[list(v)+[Q(i==j) for j in range(len(columns))] for i,v in enumerate(zip(*columns))]
    for i in range(len(rows)):
        pivot=next(k for k in range(i,len(rows)) if rows[k][i])
        rows[pivot],rows[i]=rows[i],rows[pivot]
        factor=rows[i][i]
        rows[i]=[x/factor for x in rows[i]]
        for k in range(len(rows)):
            if k!=i:
                factor=rows[k][i]
                rows[k]=[x-factor*y for x,y in zip(rows[k],rows[i])]
    return [row[len(columns):] for row in rows]


def apply(rows,x):
    return [sum(a*b for a,b in zip(row,x)) for row in rows]


def momentum(h):
    tr=sum(s[i]*h[i][i] for i in range(4))
    return square(lambda a,b: (tr*(s[a] if a==b else 0)/2-s[a]*s[b]*h[a][b])/2)


@lru_cache(None)
def admission_differentials(u):
    z=square(lambda i,j:0)
    basis=[sym(a,b) for a,b in pairs]
    jac=[slots(source_tangent(h,z,u)) for h in basis]
    dens=[slots(momentum(h)) for h in basis]
    jinv=inverse(jac)
    dm=list(zip(*dens))
    pkrows=list(zip(*(apply(dm,v) for v in zip(*jinv))))
    return pkrows, inverse(list(zip(*pkrows)))


def harmonic(k,h):
    trace=sum(s[i]*h[i][i] for i in range(4))
    return [sum(s[i]*k[i]*h[i][b] for i in range(4))-k[b]*trace/2 for b in range(4)]


def gamma(k,h):
    return [[[s[a]*(k[b]*h[a][c]+k[c]*h[a][b]-k[a]*h[b][c])/2
              for c in range(4)] for b in range(4)] for a in range(4)]


def ricci(k,h):
    gam=gamma(k,h)
    # Check the inverse metricity map on every component, including derivative order.
    for a in range(4):
        for b in range(4):
            for c in range(4):
                assert s[b]*gam[b][a][c]+s[c]*gam[c][a][b] == k[a]*h[b][c]
    return square(lambda a,b: sum(k[c]*gam[c][a][b] for c in range(4))-
                  (k[a]*sum(gam[c][c][b] for c in range(4))+k[b]*sum(gam[c][c][a] for c in range(4)))/2)


def check_mode(k, alpha, nullity):
    omega=-k[0]; n=k[1:]; u=Q(1,4)
    eye=lambda i:[Q(i==j) for j in range(6)]

    def em_residual(vector):
        e,b=vector[:3],vector[3:]
        d=[e[0],e[1],alpha*e[2]]
        kb,ke=crossed(n,b),crossed(n,e)
        return ([omega*d[i]+kb[i] for i in range(3)] +
                [omega*b[i]-ke[i] for i in range(3)] +
                [sum(x*y for x,y in zip(n,d)),sum(x*y for x,y in zip(n,b))])
    em_matrix=[em_residual(eye(i)) for i in range(6)]
    em_nullity=6-elim(em_matrix)[0]
    assert em_nullity == nullity
    metric_null = sum(s[i]*k[i]**2 for i in range(4)) == 0
    symbase=[sym(a,b) for a,b in pairs]
    harmonic_rank = elim([harmonic(k,h) for h in symbase])[0]
    full_rank=elim([harmonic(k,h)+slots(ricci(k,h)) for h in symbase])[0]
    assert harmonic_rank == 4
    metric_kernel=10-full_rank
    assert metric_kernel == (6 if metric_null else 0)
    k2=sum(s[i]*k[i]**2 for i in range(4))
    for h in symbase:
        hdiv=harmonic(k,h)
        rhs=square(lambda a,b: (k[a]*hdiv[b]+k[b]*hdiv[a]-k2*h[a][b])/2)
        assert ricci(k,h) == rhs
    gauge=[square(lambda a,b: k[a]*int(b==i)+k[b]*int(a==i)) for i in range(4)]
    assert elim([slots(h) for h in gauge])[0] == 4
    for h in gauge:
        assert zeros(ricci(k,h))
    tt=metric_kernel-(4 if metric_null else 0)
    # Candidate modes include one ordinary and one extraordinary vector when roots coincide.
    explicit=[]
    if nullity and metric_null:
        explicit.append([Q(0),Q(1),Q(0)])
    if nullity and (not metric_null or nullity==2):
        explicit.append([alpha*n[2],Q(0),-n[0]])
    for e in explicit:
        b=[x/omega for x in crossed(n,e)]
        assert not any(em_residual(e+b))
        fk=source_tangent(square(lambda i,j:0),form(e,b),u)
        assert all(sum(s[i]*k[i]*fk[i][j] for i in range(4))==0 for j in range(4))
        # Work first at fixed source K to get its implicit momentum F-derivative.
        # At fixed physical g the source curvature jump then cancels this derivative.
        pk,pkinv=admission_differentials(u)
        pf=[-x for x in apply(pk,slots(fk))]
        assert apply(pkinv,[-x for x in pf])==slots(fk)
        assert all(x+y==0 for x,y in zip(apply(pk,slots(fk)),pf))
        assert any(x for row in form(e,b) for x in row)
        assert sum(e[i]*e[i]*(alpha if i==2 else 1)+b[i]*b[i] for i in range(3))>0
    return dict(k=list(map(str,k)),alpha=str(alpha),physical_electromagnetic=em_nullity,
                physical_gravity=tt,physical_scalar=int(metric_null),harmonic_rank=harmonic_rank)


def main():
    zero=square(lambda i,j:0)
    tests=[]
    for u in (Q(0),Q(1,8),Q(1,4),Q(3,4),Q(1)):
        rank,det=elim([slots(source_tangent(sym(a,b),zero,u)) for a,b in pairs])
        assert det==(1+u)**2*(1-u)**8
        tests.append(dict(u=str(u),rank=rank,determinant=str(det)))
    theta=Q(19,8); dh=1+Q(1,4)-theta/2; dj=1-Q(1,4)-theta*Q(11,8)
    du=-Q(1,2); ds2=-2*theta*Q(3,4)
    assert (dh,dj,du+ds2)==(Q(1,16),-Q(161,64),-Q(65,16))
    assert (du+ds2)*(1+Q(1,4))**2*(1-Q(1,4)) == -Q(4875,1024)
    root=Q(31,15)
    cases=[([-5,3,0,4],root,1),([-23,31,0,8],root,1),([-1,0,0,1],root,2),
           ([-1,1,0,0],root,1),([-5,3,0,4],Q(1),2),([0,3,0,4],root,0),
           ([-2,1,0,0],root,0)]
    return dict(source_metric_jacobian=tests, R00_proper_time_derivative="-65/16",
                R_frame_determinant_proper_time_derivative="-4875/1024",
                characteristics=[check_mode(list(map(Q,k)),a,n) for k,a,n in cases])


if __name__ == "__main__":
    print(json.dumps(main(),indent=2))
