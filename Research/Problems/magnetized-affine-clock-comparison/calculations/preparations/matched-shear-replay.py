"""Replay the altered-shear radar test in accumulated comoving optical distance.

The Hamiltonian constraint eliminates longitudinal expansion. The terminal coordinate
is the known path length, so the replay uses neither a return-time root nor the
proper-time Taylor recurrence of the rational certificate.
"""
import json
from pathlib import Path
import mpmath as mp

def main():
    mp.mp.dps=45
    rho0=mp.mpf(193)/80
    values=[]
    for B, sigma in ((mp.mpf(1)/5,mp.mpf(3)/20),(mp.mpf(2)/5,mp.mpf(1)/20)):
        def rhs(x, y):
            a, c, H, tau, phi = y
            volume=a*c*c
            rho=rho0/volume
            M=B**2/(2*c**4)
            S=1/(2*volume**2)
            Hlong=(rho+M+S-H**2)/(2*H)
            return [a*a*Hlong,a*c*H,a*(-(Hlong+2*H)*H+rho/2+M),a,1/c**2]
        sol=mp.odefun(rhs,0,(1,1,1-sigma,0,0),tol=mp.mpf('1e-36'),degree=18)
        _,_,_,tau,phi=sol(mp.mpf(1)/80)
        values.append((tau,phi,tau/phi))
    result=values[1][2]/values[0][2]
    bound=json.loads(Path(__file__).with_name('matched-shear-control.json').read_bytes())
    for name,idx in (('return_times',0),('scalar_increments',1),('individual_S',2)):
        for i,r in enumerate(values):
            lo,hi=map(mp.mpf,bound[name][i]);assert lo<r[idx]<hi
    lo,hi=map(mp.mpf,bound['finite_R'])
    assert lo<result<hi
    print(json.dumps({'independent_variable':'total comoving optical distance',
        'variables':['a_parallel','a_perp','H_perp','proper time','scalar increment'],
        'returns':[dict(tau=mp.nstr(k[0],30),phi=mp.nstr(k[1],30),S=mp.nstr(k[2],30)) for k in values],
        'R':mp.nstr(result,30),'inside_rational_enclosure':True},indent=2,sort_keys=True))
if __name__=='__main__':
    main()

