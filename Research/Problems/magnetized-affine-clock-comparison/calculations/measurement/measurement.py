"""Exact rational certificates for the two-bias clock study. Python 3 standard library."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import prod
import json

PAIRS = tuple(combinations_with_replacement(range(4), 2))
ONE = F(1)
ZERO = F(0)
A = F(1001, 1000)
TIME = F(1, 3000)
REFINED = 1 + F(3, 4) * A * TIME
LENGTH = F(1, 8192)
DL = F(1, 2**27)
DC = F(1, 4096)
DA = F(1, 2**20)
DP = F(1, 2**32)
SIGMA, OMEGA = F(1, 2), F(8192)
BIASES = (F(1, 16), F(1, 4))


def floor_dec(x, places=9):
    return F(x * 10**places // 1, 10**places)


def ceil_dec(x, places=9):
    return -floor_dec(-x, places)


def show_interval(ab):
    lo, hi = ab
    def decimal(value):
        digits = abs(value * 10**9)
        assert digits.denominator == 1
        units, fraction = divmod(digits.numerator, 10**9)
        return ("-" if value < 0 else "") + f"{units}.{fraction:09d}"
    return [decimal(floor_dec(lo)), decimal(ceil_dec(hi))]


def bracket(f, low, high, steps=80):
    low, high = F(low), F(high)
    assert f(low) <= 0 <= f(high)
    for _ in range(steps):
        mid = (low + high) / 2
        sign = f(mid)
        if sign == 0:
            return mid, mid
        if sign < 0:
            low = mid
        else:
            high = mid
    return low, high


def root(a, n):
    return bracket(lambda x: x**n - a, 0, max(2, a))


def r_at(b):
    return bracket(lambda r: r**4 * (1+r) - b**4 * (1-r)**3, 0, 1)


def h_at(r):
    return root(1 / (1 - r*r), 4)


def c_squared(r):
    return (1+r+2*r*r) / (1+3*r+2*r*r)


def density_speed_squared(r):
    return -r*r/(2+2*r-r*r)


def optical(r):
    return root(c_squared(r), 2)


def energy(r, bias, law, high):
    if law == "incremental":
        return 1 + bias/2
    return h_at(r)[high] * (1+r/2)


def prepare(b, law, da):
    lo0, hi0 = r_at(b)
    lo, hi = r_at(b / REFINED**2)[0], r_at(b*REFINED)[1]
    if law == "incremental":
        h_low = h_high = h0_low = h0_high = c_low = c_high = ONE
        material = (ZERO, ZERO)
    else:
        h_low, h_high = h_at(lo)[0], h_at(hi)[1]
        h0_low, h0_high = h_at(lo0)[0], h_at(hi0)[1]
        c_low, c_high = optical(hi)[0], optical(lo)[1]
        material = (density_speed_squared(hi0), density_speed_squared(lo0))
    e = (energy(lo0, b, law, 0), energy(hi0, b, law, 1))
    expansion = (root((e[0]+SIGMA**2/2)/3, 2)[0],
                 root((e[1]+SIGMA**2/2)/3, 2)[1])
    assert F(3, 5) < expansion[0] and expansion[1] < F(2, 3)
    assert b*A < F(1, 2) and hi < F(1, 4)
    assert h_high < F(103, 100) and F(4, 5) < c_low <= c_high <= 1
    t_low = 2*(LENGTH-DL)/(c_high+DC)
    t_high = 2*(LENGTH+DL)*REFINED/(c_low-DC)
    assert 0 < t_low < t_high < TIME
    phase_low, phase_high = OMEGA*h_low*t_low, OMEGA*h_high*t_high
    scalar_low, scalar_high = SIGMA*t_low/REFINED**3, SIGMA*t_high
    assert 0 < phase_low-da < phase_high+da < 3
    assert scalar_low-DP > 0 and c_low-DC > 0
    # The true S/(omega/sigma) is a positive scalar-increment-weighted
    # mean of h times the volume. Endpoint errors act multiplicatively.
    small_alpha, small_phi = da/phase_low, DP/scalar_low
    observed = (h_low*(1-small_alpha)/(1+small_phi),
                h_high*REFINED**3*(1+small_alpha)/(1-small_phi))
    intervals = {'emission_r': (lo0, hi0) if law=='direct' else (ZERO,ZERO),
                 'emission_rate': (h0_low,h0_high), 'background_H0': expansion,
                 'material_speed_squared': material, 'physical_light_speed_on_run': (c_low,c_high),
                 'return_time': (t_low,t_high), 'phase_increment_with_error': (phase_low-da,phase_high+da),
                 'scalar_increment_with_error': (scalar_low-DP,scalar_high+DP),
                 'normalized_observed_S': observed}
    if law == 'direct':
        def factors(r):
            return (1-r, (1+r)**7, 2+2*r-r*r)
        lower = [min(a,b) for a,b in zip(factors(lo0),factors(hi0))]
        upper = [max(a,b) for a,b in zip(factors(lo0),factors(hi0))]
        intervals['normalized_curvature_hessian_determinant'] = (-prod(upper)/16,-prod(lower)/16)
    return intervals


def ratio(a,b):
    return a[0]/b[1], a[1]/b[0]


def echo(da):
    out = {}
    for law in ('incremental','direct'):
        sets = [prepare(b,law,da) for b in BIASES]
        out[law] = {'low_bias': {k: show_interval(v) for k,v in sets[0].items()},
                    'high_bias': {k: show_interval(v) for k,v in sets[1].items()},
                    'limiting_R': show_interval(ratio(sets[1]['emission_rate'],sets[0]['emission_rate'])),
                    'finite_R': show_interval(ratio(sets[1]['normalized_observed_S'],sets[0]['normalized_observed_S']))}
    return out


def rank_det(M):
    """Exact row elimination; unit-less independent symmetric-entry basis."""
    a = [[F(v) for v in row] for row in M]
    d, row = ONE, 0
    for col in range(len(a[0])):
        pivot = next((i for i in range(row,len(a)) if a[i][col]),None)
        if pivot is None:
            continue
        if pivot != row:
            a[row], a[pivot] = a[pivot], a[row]
            d = -d
        v = a[row][col]
        d *= v
        for i in range(row+1,len(a)):
            q = a[i][col]/v
            a[i] = [x-q*y for x,y in zip(a[i],a[row])]
        row += 1
    return row, d if row == len(a) else ZERO


def matrix(f):
    return [[F(f(i,j)) for j in range(4)] for i in range(4)]


def direction(i,j):
    return matrix(lambda k,l: (i,j)==(k,l) or (i,j)==(l,k))


def tr(U):
    return sum(U[i][i] for i in range(4))


def inner(U,V):
    return sum(U[i][j]*V[i][j] for i in range(4) for j in range(4))


def direct_hessian(r):
    basis = [direction(*ij) for ij in PAIRS]
    def n1(U):
        return (1+r)*U[0][0]+r*U[1][1]
    def second(U,V):
        n2 = r*(U[0][0]*V[1][1]+U[1][1]*V[0][0]-2*U[0][1]*V[0][1])
        return -(n2 - (n1(U)*tr(V)+n1(V)*tr(U))/2
                 +(1+r)*(tr(U)*tr(V)/4+inner(U,V)/2))
    return [[second(U,V) for V in basis] for U in basis]


def incremental_jacobian(b):
    eta = (-1,1,1,1)
    twoform = matrix(lambda i,j: int((i,j)==(2,3))-int((i,j)==(3,2)))
    def apply(U):
        dg = matrix(lambda i,j: (U[0][0]-tr(U))*eta[i]*(i==j)+U[i][j]
                    -2*((i==0)*U[j][0]+U[i][0]*(j==0)-(i==j==0)*U[0][0]))
        di = matrix(lambda i,j: -eta[i]*eta[j]*dg[i][j])
        return matrix(lambda i,j: U[i][j]+2*b*(
            sum(twoform[i][k]*di[k][l]*twoform[j][l] for k in range(4) for l in range(4))
            -dg[i][j]/2-(i==j)*eta[i]*(di[2][2]+di[3][3])/2))
    columns = [apply(direction(*ij)) for ij in PAIRS]
    return [[col[i][j] for col in columns] for i,j in PAIRS]


def reconstruction():
    # Every entry is affine in b or r. Eleven exact interpolation nodes
    # prove each printed determinant polynomial (degree at most ten).
    for k in range(11):
        z = F(k-3,7)
        assert rank_det(incremental_jacobian(z))[1] == (1-2*z)*(1-z)**2*(1+z)**7
        assert rank_det(direct_hessian(z))[1] == -(1-z)*(1+z)**7*(2+2*z-z*z)/16
    rank, det = rank_det(incremental_jacobian(F(1,2)))
    assert (rank,det) == (9,0)
    u = [-1 if i==j and i!=1 else 3 if i==j==1 else 0 for i,j in PAIRS]
    assert all(sum(a*b for a,b in zip(row,u))==0 for row in incremental_jacobian(F(1,2)))
    weak = {}
    for b in BIASES:
        jac = incremental_jacobian(b)
        j = PAIRS.index((1,2))
        assert jac[j][j] == 1-b and sum(abs(row[j]) for row in jac)==1-b
        weak[str(b)] = {'rank':rank_det(jac)[0],'determinant':str(rank_det(jac)[1]),
                        '12_shear':str(jac[j][j])}
    duplicates = []
    for b in (F(1,3), F(2,5)):
        w2=(1-b)/b; t=(1+b)/(1+b*w2)
        Ys = [(ONE,ONE,ONE,ONE),(t,w2,t,t)]
        def image(Y):
            a,w,c,d=Y
            return (a*(1+b*w),w*(1-b*w),c*(1+b*w),d*(1+b*w))
        def metric(Y):
            a,w,c,d=Y
            return tuple(a*v/prod(Y) for v in (-a,w,c,d))
        assert image(Ys[0])==image(Ys[1]) and metric(Ys[0])!=metric(Ys[1])
        duplicates.append({'b':str(b),'inputs':[[str(v) for v in Y] for Y in Ys],
                           'K':list(map(str,image(Ys[0]))),'metrics':[list(map(str,metric(Y))) for Y in Ys]})
    return {'incremental_polynomial':'(1-2b)(1-b)^2(1+b)^7',
            'direct_normalized_hessian_polynomial':'-(1-r)(1+r)^7(2+2r-r^2)/16',
            'fold_rank':rank,'fold_kernel':u,'weak':weak,'duplicates':duplicates}


def vector_control():
    # Independent unreduced Hessian using K03=t, J3=v and F02=E
    # with only this wave polarization. K00=K22=K33=a, K11=a/x².
    # Convert to tau=t/a and v=J3/J0. Normalize by w/2, set e=E/B.
    # Coefficients below follow from 1/det(K), K(J,J) and the
    # simple-two-form contraction, expanded to degree two.
    controls = []
    for r in (F(1,17),F(1,5),F(2,9)):
        # L/(w/2) = a*tau^2 + 2*b*tau*v + d*v^2
        # + 2*f*tau*e + 2*g*v*e + k*e^2, at fixed physical metric.
        # These coefficients come from the unreduced K,J,F action.
        a, b, d = -(1+r)/2, -ONE, 2*r-1
        f, g, k = -r, -2*r, r
        first = k-f*f/a
        final = k-(d*f*f-2*b*f*g+a*g*g)/(a*d-b*b)
        X, B2, w = ONE, r, ONE
        Arest = X*(1+2*r/(1+r))
        mix = Arest-X
        Aeff = X + mix*w/(w+mix*B2)
        assert first/r == Arest/X and final/r == Aeff/X
        assert r/final == c_squared(r) and Aeff > 0
        controls.append({'r':str(r),'rest_electric_over_X':str(Arest/X),
                         'coupled_speed_squared':str(X/Aeff)})
    return controls


def main():
    # One bootstrap box proves positive H, bounds a,c and maintains the regular branch.
    assert F(5,2)*TIME < min(F(3,5)-F(1,2),F(3,4)-F(2,3))
    assert REFINED < A and F(27,16)+F(103,200)*(1+F(1,4)) < F(5,2)
    assert BIASES[-1]*A < F(1,2) and r_at(BIASES[-1]*A)[1] < F(1,4)
    fine,coarse=echo(DA), echo(F(1,30))
    assert F(fine['incremental']['finite_R'][1]) < F(fine['direct']['finite_R'][0])
    assert F(coarse['direct']['finite_R'][0]) < 1 < F(coarse['direct']['finite_R'][1])
    print(json.dumps({'units':{'rho0':1,'bare_omega':8192,'initial_scalar_rate':'1/2',
                              'lambda':1,'kappa':1,'B':['1/4','1/2'],'L':str(LENGTH)},
                      'certified_interval':[0,str(TIME)],'scale_factor_upper':str(REFINED),
                      'errors':{'distance':str(DL),'physical_ray_speed':str(DC),'phase_increment':str(DA),
                                'scalar_increment':str(DP)},
                      'curvature':reconstruction(),'vector_checks':vector_control(),'readings':fine,
                      'coarse_phase_error':{k:v['finite_R'] for k,v in coarse.items()}},indent=2))

if __name__=='__main__':
    main()
