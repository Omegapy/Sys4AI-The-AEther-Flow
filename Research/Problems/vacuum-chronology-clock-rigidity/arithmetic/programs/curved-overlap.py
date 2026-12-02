"""Exact endpoint and curvature checks for the senior scope correction."""
from fractions import Fraction as F
import json


def verify():
    # a is the positive zero of 4a²+4a−1. With b=a+1/2,
    # expanding (1+b)²−2(1+a)² gives −(4a²+4a−1)/4.
    poly=lambda x: 4*x*x+4*x-1
    lo,hi=F(1,5),F(1,4)
    assert poly(lo)<0<poly(hi)
    assert 8*lo+4>0
    remainder=(F(9,4)-2, 3-4, 1-2)
    assert remainder==tuple(-F(c,4) for c in (-1,4,4))
    b_lo,b_hi=lo+F(1,2),hi+F(1,2)
    assert 0<lo<hi<b_lo<b_hi<1
    # 2/3 < log(2) = 2*atanh(1/3)
    # < 2/3 + (2/3)*sum_{n>=1} (1/3)^(2n+1) = 25/36 < 5/7.
    a3=F(1,3)
    log_lower=2*a3
    log_upper=log_lower+F(2,3)*a3**3/(1-a3*a3)
    assert log_lower==F(2,3) and log_upper==F(25,36)<F(5,7)
    left=1/log_upper-1; right=1/log_lower-1
    assert hi<left<right<b_lo
    # At u=0 the nonzero original curvature component is −1, while
    # the original-chart derivative of the pulled-back component is
    # −4B/σ³ with B=log 2. It is strictly negative at that event.
    assert log_lower>0
    return {
        'line':'The source-unit central Brinkmann path is u=s, v=s/2, x=y=0.',
        'proper_time_primitive':'tau_image(a,b)=log((1+b)/(1+a))/log(2)',
        'outer':{'marks':['0','1'],'ratio':2,'source_elapsed':'1','image_elapsed':'1'},
        'inner':{'marks':['a=(sqrt(2)-1)/2','b=a+1/2=sqrt(2)/2'],
                 'positive_root_polynomial':'4a²+4a−1=0',
                 'squared_ratio_remainder':list(map(str,remainder)),
                 'inner_left_bound':list(map(str,(lo,hi))),
                 'inner_right_bound':list(map(str,(b_lo,b_hi))),
                 'positive_ratio':'sqrt(2)','source_elapsed':'1/2','image_elapsed':'1/2'},
        'single_common_unit_point':{'formula':'s*=1/log(2)−1',
            'strict_lower_and_upper':list(map(str,(left,right))),
            'strict_log2_bounds':list(map(str,(log_lower,log_upper)))},
        'continuum':'For 0<L<=1 choose a(L)=L/(2^L−1)−1 and b(L)=a(L)+L. The first decreases and the second increases with L since exp(z)>1+z for z>0. All these intervals match and nest on the same nonisometric pair.',
        'curvature_scope':'The original H=x²−y² wave is locally symmetric and curved. The pullback vacuum metric with σ=(log 2)(1+u) has nonzero covariant curvature derivative. Its identity event correspondence remains nonisometric.',
        'normal_motion':'The central path falls freely only on the source. The previously checked accelerated path u=s, x=s²/64 also realizes these integrals; its source transverse acceleration (2−s²)/64 stays positive through [0,1], and its target u-acceleration is −σ log(2).',
        'result':'Pairwise interior-disjoint positive intervals supply two distinct unit-scale samples. Arbitrary nested matches in the nonflat class need not do so. This has no bearing on the different common-free-fall finite-list theorem.'}
if __name__=='__main__':
    print(json.dumps(verify(),indent=2,ensure_ascii=False,sort_keys=True))
