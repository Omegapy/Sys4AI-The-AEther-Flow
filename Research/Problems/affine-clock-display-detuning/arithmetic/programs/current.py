"""Independent first derivatives of the affine dust density under arbitrary tilted current variations."""
from fractions import Fraction as F
from itertools import product
import json

def dot(g,x,y):
    return sum(g[i][j]*x[i]*y[j] for i in range(4) for j in range(4))

def main():
    # For this control choose an inertial tetrad and three rational dust velocities.
    boosts=[(F(1),F(0)),(F(5,4),F(3,4)),(F(13,5),F(12,5))]
    eta=[[-1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]]
    V=F(3);mu=F(2);totals={}
    for rho,(ch,sh) in product([F(1,7),F(3),F(599,100)],boosts):
        plus=V+rho/2;minus=V-rho/2
        u=[ch,sh,F(0),F(0)];cov=[-ch,sh,F(0),F(0)]
        k=[[plus*eta[i][j]+rho*cov[i]*cov[j] for j in range(4)] for i in range(4)]
        D=rho/mu;J=[D*x for x in u];M=-dot(k,J,J);detk=-minus*plus**3
        assert M==D**2*minus and -detk==minus*plus**3
        for dJ in [(i,j,l,m) for i,j,l,m in product([-1,0,1],repeat=4)]:
            dM=-2*dot(k,J,dJ)
            drho=rho*plus/(V-rho/4)*dM/(2*M)
            # L=Vol_g*(V-rho/2) at the base state; when J alone varies, K is held fixed.
            dL=minus*(-1/(4*minus)-3/(4*plus))*drho
            h=mu*dot(eta,u,dJ)
            assert dL==h
        totals[str(rho)]=totals.get(str(rho),0)+81
    return {'directional_current_variations':sum(totals.values()),'per_density':totals,'identity':'At fixed K, mu and F=0 in the equal-energy sector, dL_base/dJ along dJ equals mu g(u,dJ). The current-potential equation then requires d ell plus the sum of p dq and P dQ to equal minus mu u_flat; the homogeneous example has dot ell = mu - sums.','scope':'Local affine density, fixed internal coordinates, current varying in a neighborhood of each timelike base state. Does not test off-shell gravitational light coupling or the detuned counting result.'}

if __name__=='__main__':
    print(json.dumps(main(),sort_keys=True,indent=2))

