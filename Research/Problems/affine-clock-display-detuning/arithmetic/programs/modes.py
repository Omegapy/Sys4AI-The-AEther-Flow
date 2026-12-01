from fractions import Fraction as F
from itertools import product
import json

def normal_modes(q,Q,p,P,omega,r):
    c,d=(q+Q)/2,(q-Q)/2
    pc,pd=p+P,p-P
    energy=(p*p+P*P)/2+omega**2*(q*q+Q*Q)/2+(r*r-1)*omega**2*(q-Q)**2/4
    modal=(pc*pc+pd*pd)/4+omega**2*c*c+(omega*r)**2*d*d
    assert modal==energy
    f_q=-omega**2*q-(r*r-1)*omega**2*(q-Q)/2
    f_Q=-omega**2*Q+(r*r-1)*omega**2*(q-Q)/2
    assert (f_q+f_Q)/2==-omega**2*c
    assert (f_q-f_Q)/2==-(omega*r)**2*d
    return True

def main():
    n=0
    for vars0 in product([F(-2,3),F(0),F(5,4)],repeat=4):
        for r in [F(511,256),F(2),F(513,256),F(199,100)]:
            n+=int(normal_modes(*vars0,F(7,3),r))
    return {'rational_controls':n,'basis':'q=c+d, Q=c-d, pc=p+P, pd=p-P. The conjugate variables preserve p dq+P dQ=pc dc+pd dd. Mode spring squares are both positive over the chosen detuning interval. The controls check energy and both mode accelerations.','scope':'Finite canonical transformation and equations of the uncoupled normal modes in each species internal time. It does not certify threshold counts or the gravitational and electromagnetic solution.'}
if __name__=='__main__':print(json.dumps(main(),sort_keys=True,indent=2))

