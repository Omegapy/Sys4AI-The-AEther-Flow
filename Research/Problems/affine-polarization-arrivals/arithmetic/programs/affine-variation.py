"""Exact tangent-map, rank and constraint controls at the magnetic event."""
from fractions import Fraction as Q
import json

SIZE=4
SLOTS=[(i,j) for i in range(SIZE) for j in range(i,SIZE)]


def zeros(rows=4,cols=4):return [[Q(0) for _ in range(cols)] for _ in range(rows)]
def diag(values):return [[Q(values[i]) if i==j else Q(0) for j in range(len(values))] for i in range(len(values))]
def transpose(A):return [list(r) for r in zip(*A)]
def mm(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def scale(A,c):return [[v*c for v in r] for r in A]
def plus(*mats):return [[sum(z) for z in zip(*rows)] for rows in zip(*mats)]
def inner(A,B):return sum(x*y for r,s in zip(A,B) for x,y in zip(r,s))
def flatten(A):return [A[i][j] for i,j in SLOTS]


def reduce(A, rhs=None):
    """Exact determinant and, when requested, the unique solution."""
    n=len(A)
    a=[r[:] + ([rhs[i]] if rhs is not None else []) for i,r in enumerate(A)]
    determinant=Q(1)
    for j in range(n):
        k=next((i for i in range(j,n) if a[i][j]),None)
        if k is None:return Q(0),None
        if k!=j:
            determinant=-determinant
            a[k],a[j]=a[j],a[k]
        pivot=a[j][j]; determinant*=pivot
        a[j]=[v/pivot for v in a[j]]
        for i in range(n):
            if i==j:continue
            s=a[i][j];a[i]=[v-s*w for v,w in zip(a[i],a[j])]
    return determinant,([r[-1] for r in a] if rhs is not None else None)


def basis(pair,antisym=False):
    a=zeros();i,j=pair;a[i][j]=Q(1);a[j][i]=Q(-1 if antisym else 1)
    return a


def main():
    # Rescale the y coordinate to keep every two-form and metric entry rational.
    g=diag([-1,1,2,1]);J=diag([-1,1,Q(1,2),1]);F=basis((1,2),True)
    I=inner(F,mm(mm(J,F),J))/4
    K=plus(scale(g,1-I),mm(mm(F,J),transpose(F)))
    ricci=plus(K,diag([Q(3,4),0,0,0]))
    assert I==Q(1,4) and inner(J,K)==4
    detK,_=reduce(K);detG,_=reduce(g); assert detK/detG==(1-I**2)**2
    assert reduce(ricci)[0]==0 and all(ricci[i][i] for i in (1,2,3))
    assert not any(ricci[i][j] for i in range(4) for j in range(4) if i!=j)
    def tangent(h,f):
        dJ=scale(mm(mm(J,h),J),-1)
        Fup=mm(mm(J,F),J)
        dFup=plus(mm(mm(dJ,F),J),mm(mm(J,f),J),mm(mm(J,F),dJ))
        dI=(inner(f,Fup)+inner(F,dFup))/4
        dK=plus(scale(h,1-I),scale(g,-dI),mm(mm(f,J),transpose(F)),
                mm(mm(F,dJ),transpose(F)),mm(mm(F,J),transpose(f)))
        stationarity=inner(J,h)/2*(inner(J,K)/2-1-I)+inner(dJ,K)/2-dI
        dDensityMomentum=scale(plus(scale(J,inner(J,h)/2),dJ),Q(1,2))
        return dK,dDensityMomentum,stationarity
    directions=[basis(pair) for pair in SLOTS]
    M=transpose([flatten(tangent(h,zeros())[0]) for h in directions])
    trace_reverse=transpose([flatten(tangent(h,zeros())[1]) for h in directions])
    assert all(tangent(h,zeros())[2]==0 for h in directions)
    jac,_=reduce(M); dp,_=reduce(trace_reverse)
    assert jac==(1-I)**8*(1+I)**2 and dp
    controls=0
    for h in [zeros(),*directions]:
        for f in [zeros(),*[basis((i,j),True) for i in range(4) for j in range(i+1,4)]]:
            total,p,_=tangent(h,f)
            dKf=tangent(zeros(),f)[0]
            _,hrec=reduce(M,flatten(plus(total,scale(dKf,-1))))
            _,from_p=reduce(trace_reverse,flatten(p))
            assert hrec==flatten(h)==from_p
            controls+=1
    # A pure magnetic perturbation that changes the field magnitude has nonzero
    # curvature-jet amplitude even if the reconstructed metric amplitude vanishes.
    active_jet=tangent(zeros(),F)[0]
    assert any(flatten(active_jet)) and tangent(zeros(),F)[1]==zeros()
    H=Q(1,2);Jz=Q(11,8);s2=Q(3,4);theta=2*H+Jz
    Hdot=1+I-theta*H; Jdot=1-I-theta*Jz
    udot=-4*H*I;s2dot=-2*theta*s2
    C=H**2+2*H*Jz-1-I-s2/2
    dC=2*H*Hdot+2*Hdot*Jz+2*H*Jdot-udot-s2dot/2
    assert C==dC==0
    rdot=udot+s2dot
    assert rdot==Q(-65,16) and rdot*(1+I)**2*(1-I)==Q(-4875,1024)
    print(json.dumps({'u':str(I),'det_K_over_det_g':str(detK/detG),
           'ten_component_metric_Jacobian_determinant':str(jac),
           'normalized_density_metric_determinant':str(dp),'mixed_tensor_controls':controls,
           'Hdot':str(Hdot),'Jdot':str(Jdot),'R00dot':str(rdot),
           'Ricci_frame_determinant_derivative':str(rdot*(1+I)**2*(1-I)),
           'algebraic_constraint':str(C),'constraint_derivative':str(dC)},sort_keys=True,indent=2))
if __name__=='__main__':main()
