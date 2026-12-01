"""Independent first-edition checks of the displaced roots and all printed timing intervals."""
from fractions import Fraction as F
from math import sin, pi
import json

def add(*p):
    n=max(map(len,p))
    a=[sum(q[i] for q in p if i<len(q)) for i in range(n)]
    while len(a)>1 and a[-1]==0: a.pop()
    return a

def prod(p,q):
    v=[F(0)]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(q): v[i+j]+=x*y
    return add(v)

def scale(a,p):
    return [a*b for b in p]

def series(x,atanh):
    n=64
    s=sum((1 if atanh or k%2==0 else -1)*x**(2*k+1)/(2*k+1) for k in range(n))
    rem=x**(2*n+1)/(2*n+1)
    return s,s+(rem/(1-x*x) if atanh else rem)

def dec(lo,hi):
    return [float(lo),float(hi)]

def calculate():
    G=[1,0,1]; L=[1,2]; N=[12,21,-8,11]; Nprime=[21,-16,33]
    GG=prod(G,G)
    coeffs=add(scale(F(24,125),prod(G,GG)),prod([F(73,375),F(-12,125)],prod(L,GG)),
               scale(F(1,75),prod(L,add(prod(Nprime,G),prod([0,-4],N)))),
               scale(F(-2,3),prod([-1,0,1],[-1,0,1])))
    assert coeffs==[0]
    h0,h1=series(F(7,1163),True)
    a0,a1=series(F(1,2),False); b0,b1=series(F(1,5),False)
    t0,t1=series(F(7,10),True); t0*=F(2,3);t1*=F(2,3)
    W0=F(-1309,12675)-F(12,125)*h1+F(73,375)*(a0+b0)
    W1=F(-1309,12675)-F(12,125)*h0+F(73,375)*(a1+b1)
    base=F(513,4)
    s0,s1=base*W0/(2*t1),base*W1/(2*t0)
    assert F('2.753878223195834')<s0<s1<F('2.753878223195835')
    assert s1-s0<F(1,10**20)
    proof={}
    published=[['128.3481765','128.6518235','125.5942983','125.8979453','131.1020547','131.4057017'],
               ['128.2848367','128.7151633','125.5309585','125.9612851','131.0387149','131.4690415']]
    w=F(1,26);lo,hi=F(3,20),F(7,20)
    # Check all printed digits including both stopping envelopes and all three counts.
    for j,eps in enumerate([F(1,2500),F(1,1125)]):
        slip=base*F(99,98)*eps
        ranges=[];gaps=[]
        for i,(ds0,ds1,m) in enumerate([(0,0,128),(-s1,-s0,125),(s0,s1,131)]):
            x,y=base+lo+ds0-slip,base+hi+ds1+slip
            assert F(published[j][2*i])<=x<=y<=F(published[j][2*i+1])
            gap=min(x-m-w,m+1-w-y);assert gap>0
            ranges.append(dict(count=m,bounds=dec(x,y)))
            gaps.append(gap)
        if j==1: assert min(gaps)>F('0.0002534')
        proof[str(eps)]={'stops':ranges,'minimum_gap':float(min(gaps))}
    et=F(1,1080);rA=2-F(1,716);rB=2+F(19,14152)
    zA=126-F(1,27);zB=131+F(1,27)
    assert rA*zA==F(1007,4) and rB*zB==F(1049,4)
    assert F(3,4)*F(44,7*27)-1/(4*F(513,256))==F(179,3591)<F(1,20)
    l=F(97,98);u=F(99,98)
    a=(base+hi-s1+base*l*et,base+hi-s0+base*et)
    b=(base+lo+s0-base*u*et,base+lo+s1-base*et)
    assert F('125.9636600')<a[0]<a[1]<F('125.9648718')
    assert F('131.0339164')<b[0]<b[1]<F('131.0351283')
    assert a[0]-zA>F('0.0006970') and zB-b[1]>F('0.0019088')
    assert 126+w<a[0]+1 and a[1]<127-w and 130+w<b[0]
    assert F(3,4)*(1-F(44,189)**2/2)*l>F(18,25)
    for value in (base+hi+base*et,base+lo-base*et):
        assert 128+w<value<129-w

    # D1: analytic endpoint signs and independent nearby numerical root locations.
    r=F(513,256); alpha=F(1,4); mark=sin(pi/128)/(8*float(r))
    assert 0<mark<.05 and r*128%1==F(1,2) and r*129%1==F(129,256)
    def residual(z):
        return (3*sin(2*pi*(z%1))-sin(2*pi*((float(r)*z)%1))/float(r))/4-mark
    def root(a,b):
        assert residual(a)<0<residual(b)
        for _ in range(48):
            m=(a+b)/2
            if residual(m)<0:a=m
            else:b=m
        return (a+b)/2
    roots=[root(128,128+float(w)),root(129-float(w),129)]
    assert 128<roots[0]<roots[1]<129 and alpha+base+s0>129
    k=F(513,256);s=F(1,16)
    low_bound=3*(s-s**3/6)-(F(22,7*128)+k*s)/k
    upper_bound=3*s-(1-(k*s)**2/2)/k
    assert low_bound>0>upper_bound
    return dict(primitive_polynomial_coefficients=list(map(str,coeffs)),series_terms=64,
      phase_shift_strict_decimals=['2.753878223195834','2.753878223195835'],
      enclosing_series_width=float(s1-s0),two_safe_tolerances=proof,
      enlarged_witness=dict(delta=['-1/716','19/14152'],minimal=[128,128],scalar=[126,130],
        test_fast_cycles=[str(rA*zA),str(rB*zB)],root_mark_bound='179/3591',
        timing_margins=dec(a[0]-zA,zB-b[1]),speed_strict_floor='18/25'),
      unequal_spacing=dict(exterior_test_lower=str(low_bound),middle_test_upper=str(upper_bound)),
      reader_two_root_witness=dict(r=str(r),mark=mark,alpha=str(alpha),
        slow_intervals=[[128,129]],two_rising_roots_cycles=roots,exact_endpoint_order='X(128)=0 < e < X(129)=2e',
        coupled_B_ideal_stop_lower=float(alpha+base+s0)))
if __name__=='__main__':
    print(json.dumps(calculate(),indent=2))
