"""Finite-difference check of both radar polarizations' common axial speed.

The full 10-entry curvature, a transverse current, an electric and a magnetic
probe enter the original affine action. Natural units: rho=mu=2, J^0=1.
The 13x13 Hessian is reduced at fixed gravitational momentum. A rotation
about the bias exchanges the two transverse polarizations.
"""
from decimal import Decimal as D, getcontext
from itertools import combinations_with_replacement
import json
getcontext().prec=65
pairs=list(combinations_with_replacement(range(4),2))

def solve(A, rhs):
    n=len(A)
    a=[row[:]+[b] for row,b in zip(A,rhs)]
    det=D(1)
    for i in range(n):
        pivot=max(range(i,n),key=lambda j:abs(a[j][i]))
        if i!=pivot:
            a[i],a[pivot]=a[pivot],a[i]
            det=-det
        z=a[i][i]
        assert z
        det*=z
        a[i]=[v/z for v in a[i]]
        for j in range(n):
            if i!=j:
                scale=a[j][i]
                a[j]=[v-scale*w for v,w in zip(a[j],a[i])]
    return [row[-1] for row in a],det

def action(values,B):
    K=[[D(0) for _ in range(4)] for _ in range(4)]
    for (i,j),v in zip(pairs,values):
        K[i][j]=K[j][i]=v
    current=[D(1),D(0),D(0),values[10]]
    U=sum(current[i]*K[i][j]*current[j] for i in range(4) for j in range(4))
    a=[values[11],values[12],D(0),-B] # F=a wedge dy, F23=B
    b=[D(0),D(0),D(1),D(0)]
    ia,det=solve(K,a)
    ib,_=solve(K,b)
    def contracted(left,invright,right):
        return (sum(p*q for p,q in zip(left,invright))
                -2*sum(p*q for p,q in zip(left,current))*sum(p*q for p,q in zip(right,current))/U)
    V=det.sqrt()
    return -U/V - V*(contracted(a,ia,a)*contracted(b,ib,b)-contracted(a,ib,b)**2)/2

def check(x,step):
    y=(2*x**3/(1+x*x)).sqrt()
    B=(y*(x-1/x)).sqrt()
    diag=[y,y/(x*x),y,y]
    base=[diag[i] if i==j else D(0) for i,j in pairs]+[D(0)]*3
    def delta(*changes):
        val=base[:]
        for i,z in changes: val[i]+=z
        return action(val,B)
    baseval=delta()
    gradient=[(delta((i,step))-delta((i,-step)))/(2*step) for i in range(10)]
    target=[D(-1 if i==0 else 1)/2 if i==j else D(0) for i,j in pairs]
    grad_error=max(abs(a-b) for a,b in zip(gradient,target))
    Hess=[[D(0) for i in range(13)] for j in range(13)]
    for j in range(13):
        for i in range(j+1):
            if i==j: h=(delta((i,step))+delta((i,-step))-2*baseval)/(step*step)
            else:
                h=(delta((i,step),(j,step))+delta((i,-step),(j,-step))
                   -delta((i,step),(j,-step))-delta((i,-step),(j,step)))/(4*step*step)
            Hess[i][j]=Hess[j][i]=h
    def schur(s,k,l):
        A=[row[:s] for row in Hess[:s]]
        sol,det=solve(A,[row[l] for row in Hess[:s]])
        return Hess[k][l]-sum(a*b for a,b in zip(Hess[k][:s],sol)),det
    eps_fixed,_=schur(10,11,11)
    eps_free,det=schur(11,11,11)
    mb,_=schur(11,12,12)
    cross,_=schur(11,11,12)
    v2=-mb/eps_free
    expected=(2*x**4-x*x+1)/(3*x**4-x*x)
    assert max(grad_error,abs(v2-expected),abs(cross),abs(-mb-1/x)) < 25*step*step+D("1e-37")
    assert 0 < -mb/eps_fixed < v2 < 1 and det!=0
    return {"step":str(step),"source_momentum_max_error":str(grad_error),
            "full_speed_squared":str(v2),"formula_absolute_error":str(abs(v2-expected)),
            "held_current_speed_squared":str(-mb/eps_fixed),"mixed_optical_term":str(cross)}

if __name__=="__main__":
    x=D(5)/4
    print(json.dumps({"x":str(x),"checks":[check(x,D("1e-7")),check(x,D("1e-11"))]},indent=2))

