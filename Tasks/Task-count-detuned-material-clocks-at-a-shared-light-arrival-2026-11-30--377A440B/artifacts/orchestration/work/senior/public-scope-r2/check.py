"""Recheck the two phase-window examples and the digits printed in article R2."""
from fractions import Fraction as R
import json
import math


RATIO = R(513,256)


def event_phase(n, mark):
    """Locate the unique rising root in the nth centered window, for display only."""
    lo,hi = -1/26,1/26
    fast_base = float((n*RATIO)%1)
    def signed(s):
        fast = fast_base+float(RATIO)*s
        return 3*math.sin(math.tau*s)/4-math.sin(math.tau*fast)/(4*float(RATIO))-mark
    assert signed(lo)<0<signed(hi)
    for _ in range(60):
        mid=(lo+hi)/2
        if signed(mid)<0: lo=mid
        else: hi=mid
    return n+(lo+hi)/2


def primitive_derivative(y):
    b=1+y*y
    return (R(12,125)/(y+R(1,2))-R(12,125)*y/b+R(73,375)/b
            +(11*(1-y*y)+16*y)/(75*b*b)+(2*(1-3*y*y)-16*y)/(15*b**3))


def series(x, alternating=False):
    partial=sum(((-1)**k if alternating else 1)*x**(2*k+1)/(2*k+1) for k in range(96))
    nxt=x**193/193
    return (partial, partial+nxt) if alternating else (partial,partial+nxt/(1-x*x))


def verify():
    # An exact relative phase: endpoint 128 has fast phase one half turn;
    # endpoint 129 is an extra 1/256 turn beyond a half turn.
    assert 128*RATIO%1==R(1,2) and 129*RATIO%1==R(129,256)
    phi=math.pi/128
    mark=math.sin(phi)/(8*float(RATIO))
    two=[event_phase(n,mark) for n in [128,129]]
    assert 128 < two[0] < 128+1/26 < 129-1/26 < two[1] < 129
    # With the other allowed, rational mark, sign at four integer centers
    # follows from sin(pi/128)<pi/128<11/448 and sin(pi/64)>z-z^3/6.
    cutoff=RATIO/64;small=R(22,7)/128;large=R(3,64)-(R(22,7)/64)**3/6
    assert small < cutoff < large
    signs={1:1,2:-1,126:-1,127:1}
    turns={n:event_phase(n,-1/256) for n in range(129)}
    assert turns[1]<1<2<turns[2] and 126<turns[126]<turns[127]<127
    assert sum(R(1,4)<value<R(257,2) for value in turns.values())==128
    # The proof assumes neither a floating-point sign test nor a sweep over r.
    for y in map(R,range(1,8)):
        assert primitive_derivative(y)==2*(y*y-1)**2/(3*(2*y+1)*(y*y+1)**3)
    a,b=(series(x,True) for x in [R(1,2),R(1,5)])
    h=series(R(7,1163)); t=series(R(7,10))
    lo=R(-1309,12675)+R(73,375)*(a[0]+b[0])-R(12,125)*h[1]
    hi=R(-1309,12675)+R(73,375)*(a[1]+b[1])-R(12,125)*h[0]
    L=R(513,8)*lo/(R(2,3)*t[1]);U=R(513,8)*hi/(R(2,3)*t[0])
    assert R('2.753878223195834')<L<U<R('2.753878223195835')
    assert U-L < R(5,10**32)
    return {'reader':{'fast_cycles_mod_one':['1/2','129/256'],'signed_endpoint_values_in_mark_units':[-1,1],
                      'illustrative_rising_roots_in_128_to_129':two},'minimal':{'mark':'-1/256','center_signs':signs,
                      'sine_upper':str(small),'sine_threshold':str(cutoff),'sine_lower':str(large),
                      'illustrative_roots':{n:turns[n] for n in signs},'counts_in_open_intervals':{'1_to_2':0,'126_to_127':2},
                      'count_over_actual_interval':128},
            'article_numeric_recipe':{'exact_derivative_nodes':list(range(1,8)),'terms':96,
                      'strict_shift_bounds':['2.753878223195834','2.753878223195835'],'width_upper':'5e-32'}}
if __name__=='__main__': print(json.dumps(verify(),indent=2))
