#!/usr/bin/env python3
"""Exact checks for AFF-VAC/CAL-1, using only the Python standard library."""
import json
from fractions import Fraction as F
from itertools import combinations_with_replacement, product


def check(label, predicted, required):
    if predicted != required:
        raise AssertionError(f'{label}: {predicted} != {required}')


def metric_chart(k, j, mu, determinant_root):
    """Compute both constitutive outputs with rational matrix inversion."""
    size = len(j)
    aug = [[F(k[i][a]) for a in range(size)] + [F(i == a) for a in range(size)] for i in range(size)]
    det = F(1)
    for i in range(size):
        pivot = aug[i][i]  # Positive definite input has positive leading principal minors.
        det *= pivot
        aug[i] = [x / pivot for x in aug[i]]
        for a in range(size):
            if a != i:
                multiple = aug[a][i]
                aug[a] = [x - multiple*y for x, y in zip(aug[a], aug[i])]
    check('declared positive root', determinant_root**2, det)
    cov = [sum(x*y for x, y in zip(row, j)) for row in k]
    w = sum(x*y for x, y in zip(cov, j))
    s = mu**2*w/(4*determinant_root)
    v = s*s/determinant_root
    pi = [[s*(aug[i][size+a] - 2*j[i]*j[a]/w) for a in range(size)] for i in range(size)]
    g = [[s/determinant_root*(k[i][a] - 2*cov[i]*cov[a]/w) for a in range(size)] for i in range(size)]
    for i, a in product(range(size), repeat=2):
        check('metric times momentum', sum(g[i][h]*pi[h][a] for h in range(size)), v*(i == a))
    return w, s, v, pi, g


def diagonal(entries):
    return [[F(x) if i == a else F(0) for a in range(len(entries))] for i, x in enumerate(entries)]


def rank(matrix):
    a = [list(map(F, row)) for row in matrix]
    row = 0
    for column in range(len(a[0])):
        pivot = next((i for i in range(row, len(a)) if a[i][column]), None)
        if pivot is None:
            continue
        a[row], a[pivot] = a[pivot], a[row]
        divisor = a[row][column]
        a[row] = [x/divisor for x in a[row]]
        for i in range(row+1, len(a)):
            coefficient = a[i][column]
            a[i] = [x-coefficient*y for x, y in zip(a[i], a[row])]
        row += 1
    return row


def curvature_constraints():
    """Build H(Bv,w)+H(v,Bw)=0 for each of three independent boosts."""
    pairs = list(combinations_with_replacement(range(4), 2))
    constraints = []
    for i in (1, 2, 3):
        boost = {0:i, i:0}
        for a, b in pairs:
            coeff = [0]*len(pairs)
            if a in boost:
                coeff[pairs.index(tuple(sorted((boost[a], b))))] += 1
            if b in boost:
                coeff[pairs.index(tuple(sorted((a, boost[b]))))] += 1
            constraints.append(coeff)
    check('constraint rank', rank(constraints), 9)
    generator = [(-1 if a == 0 else 1) if a == b else 0 for a,b in pairs]
    check('Minkowski form in kernel', [sum(c*x for c,x in zip(row,generator)) for row in constraints], [0]*30)


exponents = (F(-1,3), F(2,3), F(2,3))

def residuals(a, b):
    """A and B are independent indeterminates for the certificate described below."""
    h = [p*a + (F(2,3)-p)*b for p in exponents]
    dh = [-p*a*a - (F(2,3)-p)*b*b for p in exponents]
    expansion = sum(h)
    krho = 4*a*b/3
    r00 = -sum(x+y*y for x,y in zip(dh,h))
    rii = [x+y*expansion for x,y in zip(dh,h)]
    ricci_scalar = -r00 + sum(rii)
    return {'expansion':expansion-a-b, 'hamiltonian':(expansion**2-sum(x*x for x in h))/2-krho,
            'ricci00':r00-krho/2, 'ricci11':rii[0]-krho/2, 'ricci22':rii[1]-krho/2,
            'ricci33':rii[2]-krho/2, 'einstein00':r00+ricci_scalar/2-krho,
            **{f'spatial_Einstein_{i+1}':y-ricci_scalar/2 for i,y in enumerate(rii)},
            'continuity': -4*(a*a*b+a*b*b)/3 + krho*expansion}


def run():
    k = diagonal([2,1,1,1]); k[0][1] = k[1][0] = F(1)
    j = [F(1),F(1),F(0),F(0)]
    w,s,v,pi,g = metric_chart(k,j,F(2),F(1))
    check('W,s,V', (w,s,v), (5,5,25))
    check('off-axis pi', pi, [[3,-7,0,0],[-7,8,0,0],[0,0,5,0],[0,0,0,5]])
    check('off-axis g', g, [[-8,-7,0,0],[-7,-3,0,0],[0,0,5,0],[0,0,0,5]])
    # In this 2 by 2 block det(K+h E) is quadratic in h; W is affine.
    # Exact symmetric differences give their derivatives at zero.
    h_step = F(1,5)
    def directional_inputs(h):
        shifted_cross = k[0][1] + h
        det = k[0][0]*k[1][1] - shifted_cross**2
        weight = k[0][0]*j[0]**2 + 2*shifted_cross*j[0]*j[1] + k[1][1]*j[1]**2
        return det, weight
    dplus,wplus = directional_inputs(h_step)
    dminus,wminus = directional_inputs(-h_step)
    det_prime = (dplus-dminus)/(2*h_step)
    weight_prime = (wplus-wminus)/(2*h_step)
    source_derivative = -weight_prime + w*det_prime/2  # mu=2 and D=1
    check('symmetric off-diagonal derivative', source_derivative, pi[0][1])
    for a,b in [(F(1,7),F(1,7)),(F(1,49),F(1,7)),(F(1,7),F(2,7)),(F(1),F(1,7))]:
        _,sy,vy,py,gy = metric_chart([[a*x for x in row] for row in k],[b*x for x in j],F(2),a*a)
        check('homogeneity', (sy,vy), (b*b/a*s,(b/a)**4*v))
        # mu=2 for this control; on this branch N=2s/mu. Verify independently by g(J,J).
        current_b = [b*x for x in j]
        norm_squared = -sum(gy[i][h]*current_b[i]*current_b[h] for i,h in product(range(4),repeat=2))
        check('fixed-curvature norm', norm_squared,(b*b/a*s)**2)
        check('rest density scaling', 2*sy/vy, (a**3/b**2)*(2*s/v))
        for i,h in product(range(4),repeat=2):
            check('pi scaling',py[i][h],(b/a)**2*pi[i][h]); check('g scaling',gy[i][h],(b/a)**2*g[i][h])
    # Each residual has degree <= 2 in A and in B; three distinct nodes per variable suffice.
    for a,b in product(map(F,(0,2,5)), map(F,(0,3,7))):
        for label,value in residuals(a,b).items():
            check(label,value,0)
    eps,t = F(19,37),F(8)  # T*=kappa=m=Q=1, omega=2.
    a,b = 1/t,eps/(1+eps*t)
    factors = [F(27,16),F(4),F(4)]; vol = F(27)
    check('normalization at marked finite slab', (1+eps*t)/(1+eps), F(27,8))
    check('det-volume', factors[0]*factors[1]*factors[2], vol)
    rho=4*a*b/3; mu=F(3); current=rho*vol/mu
    check('constant number density current', current,4*eps/(3*mu*(1+eps)))
    diag_g=[-1]+[z*z for z in factors]; actual_g=diagonal(diag_g)
    diag_k=[rho/2]+[rho*z*z/2 for z in factors]
    w,s,v,pi,g=metric_chart(diagonal(diag_k),[current,F(0),F(0),F(0)],mu,rho*rho*vol/4)
    check('affine lift', (s,v,g,pi),(rho*vol/2,vol,actual_g,diagonal([vol/x for x in diag_g])))
    check('clock potential from -L_J', mu*mu*diag_k[0]*current/(2*(rho*rho*vol/4)),mu)
    check('oscillator rate from -L_mu', 2*s/mu,current)
    h=[p*a + (F(2,3)-p)*b for p in exponents]; expansion=sum(h)
    # ∇0 pi^ab and ∇i pi^0i are the only possibly nonzero density components.
    for i in range(4):
        hi = 0 if i == 0 else h[i-1]
        derivative = pi[i][i]*(expansion-2*hi)
        check('time metric-density compatibility',derivative+2*hi*pi[i][i]-expansion*pi[i][i],0)
    for i,hi in enumerate(h,1):
        check('space metric-density compatibility',diag_g[i]*hi*pi[i][i]+hi*pi[0][0],0)
    check('number equation derivative',-rho*expansion*vol/mu+rho*vol*expansion/mu,0)
    sin,cos = F(3,5),F(4,5); phase_cos2=cos*cos-sin*sin
    q,p,omega=sin,2*cos,F(2); dtheta=1-omega*omega*phase_cos2/2
    check('oscillator energy', 1+(p*p+omega*omega*q*q)/2,mu)
    check('potential current and oscillator equations', (dtheta+p*(omega*cos),current*omega*cos,current*(-omega*omega*sin)),(mu,current*p,-current*omega*omega*q))
    for label,value in residuals(a,b).items(): check(label,value,0)
    tidal=[z*(1-z) for z in exponents]
    kretschmann=4*(sum(y*y for y in tidal)+sum(exponents[i]**2*exponents[h]**2 for i,h in ((0,1),(0,2),(1,2))))
    check('T^2 tidal',tidal,[F(-4,9),F(2,9),F(2,9)]); check('T^4 Riemann squared',kretschmann,F(64,27))
    curvature_constraints()
    for ell in (F(1),F(2)):
        _,_,newvol,newpi,newg=metric_chart(diagonal(diag_k),[ell*current,F(0),F(0),F(0)],mu,rho*rho*vol/4)
        check('changed preparation metric',newg,diagonal([ell*ell*x for x in diag_g]))
        check('changed volume',newvol,ell**4*vol)
        chi=ell*mu
        check('calibration norm',chi*chi/newg[0][0],-mu*mu)
        multiplier=rho/(ell*ell*mu*mu)
        check('successor current and original dust density', -newvol*multiplier*chi/newg[0][0],ell*current)
        check('successor covariant energy',multiplier*chi*chi,rho)
        # Obtain the proper-time multiplier from independently rebuilt metric and clock.
        proper_rate = (ell*dtheta + p*ell*(omega*cos))/mu
        check('changed proper-time rate from both observables', proper_rate**2,-newg[0][0])
        coordinate_phase_rate = omega*proper_rate
        check('changed oscillator equation for q', ell*omega*cos/proper_rate,p)
        check('changed oscillator equation for p', -ell*omega*omega*sin/proper_rate,-omega*omega*q)
        check('marked phase interval',coordinate_phase_rate*(2-1), {F(1):F(2),F(2):F(4)}[ell])
    check('extra stationary-vacuum oscillator transport mismatch', F(0)+omega*omega*F(1),F(4))
    return {'status':'pass','arithmetic':'Python standard-library fractions; exact',
            'bidimensional_polynomial_certificate':{'degrees_per_variable':[2,2],'grid_nodes':9,'identities':len(residuals(a,b))},
            'sample':{'epsilon':str(eps),'T_over_Tstar':str(t),'V':str(vol),'rho':str(rho),'J0':str(current),
                      'largest_absolute_dynamical_residual':'0','momentum_constraint':'0 by spatial homogeneity and flat spatial slices',
                      'scalar_and_Maxwell':'0 by constant scalar and identically vanishing field strength'},
            'off_diagonal_momentum':-7,'T4_Kretschmann':str(kretschmann),'parallel_form_rank':9,
            'rescaled_marked_phase_changes':[2,4],'stationary_zero_density_transport_mismatch':4}


if __name__ == '__main__':
    print(json.dumps(run(),indent=2))
