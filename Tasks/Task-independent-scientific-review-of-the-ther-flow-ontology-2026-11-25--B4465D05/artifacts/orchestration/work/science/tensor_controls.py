"""Independent exact-rational spot checks. Run with Python 3 from any directory."""
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path

I = range(4)
def zero2(): return [[F(0) for _ in I] for _ in I]
def zero3(): return [zero2() for _ in I]

def curvature(g, first, second):
    """Diagonal metric jets in (ct,x,y,z). first[d][i]=∂d g_ii."""
    def entry(derivatives, i, j):
        return derivatives[i] if i == j else F(0)
    def bracket(d, r, m, n):
        layer = first if d is None else second[d]
        return entry(layer[m],r,n) + entry(layer[n],r,m) - entry(layer[r],m,n)
    def gamma(r,m,n):
        return bracket(None,r,m,n)/(2*g[r])
    def dgamma(d,r,m,n):
        return bracket(d,r,m,n)/(2*g[r]) - first[d][r]*gamma(r,m,n)/g[r]
    def riemann(r,s,m,n):
        return (dgamma(m,r,n,s)-dgamma(n,r,m,s)
                + sum(gamma(r,m,k)*gamma(k,n,s)-gamma(r,n,k)*gamma(k,m,s) for k in I))
    ricci=[[sum(riemann(r,i,r,j) for r in I) for j in I] for i in I]
    scalar=sum(ricci[i][i]/g[i] for i in I)
    einstein=[[ricci[i][j] - (g[i]*scalar/2 if i==j else 0) for j in I] for i in I]
    return gamma,riemann,ricci,einstein

def flrw(a,ad,add,k):
    # The spatial metric is γ_ij=(1+k|x|²/4)^(-2)δ_ij, evaluated at x=0.
    g=[F(-1),a*a,a*a,a*a]
    d,dd=zero2(),zero3()
    for i in (1,2,3):
        d[0][i]=2*a*ad
        dd[0][0][i]=2*(ad**2+a*add)
        for j in (1,2,3):
            dd[j][j][i]=-k*a*a
    _,_,ric,G=curvature(g,d,dd)
    assert ric[0][0]==-3*add/a
    assert G[0][0]==3*(ad**2+k)/a**2
    assert all(G[i][i]==-(2*a*add+ad**2+k) for i in (1,2,3))
    assert all(G[i][j]==0 for i,j in product(I,repeat=2) if i!=j)
    return [str(G[i][i]) for i in I]

def static(lapse,slope,bend,c):
    g=[-lapse**2,F(1),F(1),F(1)]
    d,dd=zero2(),zero3()
    d[1][0]=-2*lapse*slope
    dd[1][1][0]=-2*(slope**2+lapse*bend)
    gamma,R,ric,_=curvature(g,d,dd)
    u0=c/lapse
    assert gamma(1,0,0)*u0**2==c**2*slope/lapse
    assert R(1,0,1,0)==lapse*bend and ric[0][0]*u0**2==c*c*bend/lapse
    if bend==0: assert all(R(*indices)==0 for indices in product(I,repeat=4))
    return {'support':str(gamma(1,0,0)*u0**2),'Ricci_uu':str(ric[0][0]*u0**2)}

def wave_peak(amplitude,k):
    # g_xx=1+h, g_yy=1−h, h=ε cos(k(z−x⁰)). At a crest ∂h=0.
    g=[F(-1),1+amplitude,1-amplitude,F(1)]
    d,dd=zero2(),zero3()
    for d1,d2 in product((0,3),repeat=2):
        hdd=amplitude*k*k*(1 if d1!=d2 else -1)
        dd[d1][d2][1]=hdd
        dd[d1][d2][2]=-hdd
    gamma,R,_,_=curvature(g,d,dd)
    tidal=[g[i]*R(i,0,i,0) for i in (1,2)]
    assert tidal==[amplitude*k*k/2,-amplitude*k*k/2]
    assert gamma(1,0,1)==gamma(2,0,2)==0
    return [str(t) for t in tidal]

def det(m):
    if len(m)==1:return m[0][0]
    return sum((-1)**j*m[0][j]*det([row[:j]+row[j+1:] for row in m[1:]]) for j in range(len(m)))
def inverse_metric_variation():
    # Inverse metric B and symmetric H need not be simultaneously diagonal.
    b=[[F(v) for v in row] for row in [[-2,1,0,0],[1,1,0,0],[0,0,2,0],[0,0,0,3]]]
    h=[[F(v) for v in row] for row in [[1,2,0,0],[2,-1,0,0],[0,0,3,0],[0,0,0,-2]]]
    # det derivative by multilinearity, replacing one row at a time.
    delta=sum(det(b[:i]+[h[i]]+b[i+1:]) for i in I)
    g=[[F(v) for v in row] for row in [[F(-1,3),F(1,3),0,0],[F(1,3),F(2,3),0,0],[0,0,F(1,2),0],[0,0,0,F(1,3)]]]
    assert all(sum(b[i][k]*g[k][j] for k in I)==(i==j) for i,j in product(I,repeat=2))
    trace=sum(g[i][j]*h[i][j] for i,j in product(I,repeat=2))
    assert delta/det(b)==trace
    # sqrt(-g) = (-det B)^(-1/2), hence its logarithmic derivative is −trace/2.
    return str(-trace/2)

def joint_probes():
    a={(0,0),(1,1)};b={(0,1),(1,0)}
    assert all({v[p] for v in a}=={v[p] for v in b} for p in range(2))
    assert not any(bv==av for av in a for bv in b)
    return 'Both marginal ranges agree. No simultaneous two-probe match exists.'

def main():
    return {'curvature_convention':'[∇μ,∇ν]Vρ = Rρ_σμν Vσ. s=x⁰=ct in tensor calculations.',
            'volume_log_variation':inverse_metric_variation(),
            'FLRW':{str(k):flrw(F(2),F(1,7),F(-1,5),F(k)) for k in (-1,0,1)},
            'Milne_flat_Einstein':flrw(F(2),F(1),F(0),F(-1)),
            'static_linear':static(F(2),F(2,3),F(0),F(3)),
            'static_quadratic_stationary_point':static(F(2),F(0),F(1,5),F(3)),
            'weak_wave_crest_covariant_R_i0i0':wave_peak(F(1,1000),F(2)),
            'joint_probe_diagnostic':joint_probes()}
if __name__=='__main__': print(json.dumps(main(),ensure_ascii=False,indent=2))
