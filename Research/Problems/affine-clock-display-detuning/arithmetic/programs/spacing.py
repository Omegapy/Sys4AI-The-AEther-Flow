"""Pointwise sign controls for consecutive upward ticks at one allowed nonresonant spring."""
from fractions import Fraction as F
import json

def run():
    r=F(513,256)
    x=F(1,16)
    width=F(1,4)
    pi_upper=F(22,7)
    # F_n(z)=3*sin(z)-sin(2*pi*n/256+r*z)/r for theta=2*pi*n+z.
    # An upward threshold at zero has its displacement in the central +/-1/4 radian strip.
    # |sin(theta)|<=1/(3r), and 3*cos(1/4)>1 bounds the derivative there away from zero.
    lower_sin_width=width-width**3/6
    slope_margin=3*(1-width**2/2)-1
    assert 3*lower_sin_width>1/r and slope_margin>0
    # At n=1 or 127, phase is pi/128 or pi-pi/128. At z=0 it is strictly positive.
    # sin(phase+r*x) <= |sin(phase+r*x)| <= pi/128 + r*x.
    f_ends_at_x_lower=3*(x-x**3/6)-(pi_upper/128+r*x)/r
    assert f_ends_at_x_lower>0
    # At n=64, phase=pi/2, and so sin(phase+r*x)=cos(r*x). The same test point stays below zero.
    f_middle_at_x_upper=3*x-(1-(r*x)**2/2)/r
    assert f_middle_at_x_upper<0
    # Positions s1,s127 lie in (0,x) and s64 in (x,width).
    # Equal proper-time spacings through these consecutive events would force s_n to be affine in n.
    # The internal time equals proper time for gamma=0; all three ticks lie in the stated interval.
    # Initial phase lies in [.15,.35] cycles and minimal-law endpoint phase exceeds 128.3 cycles.
    assert F(35,100)<1 and 127+width/6<F(1283,10)
    return {'spring_ratio':str(r),'readout':'zero physical dial threshold, minimal law, stated equal-energy seed and phase translation, nominal trigger','controls':{'strip_half_width_radians':str(width),'root_derivative_lower':str(slope_margin),'intermediate_offset_radians':str(x),'scaled_dial_lower_at_1_and_127_at_intermediate_offset':str(f_ends_at_x_lower),'scaled_dial_upper_at_64_at_intermediate_offset':str(f_middle_at_x_upper)},'consequence':'The unique upward root near 2 pi n has strictly smaller displacement at n=1 and n=127 than at n=64. Its displacement cannot be affine in n on the actual count interval. Some successive proper-time tick spacings differ even for the minimal clock law and stable exact carrier calibration.','scope':'One allowed detuning +1/256, fixed zero threshold and minimal law. Does not assert this for all detunings, and by itself gives no comparison of the two laws’ final counts.'}

if __name__=='__main__':
    print(json.dumps(run(),sort_keys=True,indent=2))

