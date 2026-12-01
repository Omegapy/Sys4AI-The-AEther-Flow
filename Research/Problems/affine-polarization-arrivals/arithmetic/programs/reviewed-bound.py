"""Replay independent optics review checks with Python 3.12's standard library."""
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from itertools import combinations_with_replacement
import json


def determinant(rows):
    matrix = [list(map(F, row)) for row in rows]
    sign = 1
    value = F(1)
    for i in range(len(matrix)):
        pivot = next((j for j in range(i, len(matrix)) if matrix[j][i]), None)
        if pivot is None:
            return F(0)
        if i != pivot:
            matrix[pivot], matrix[i] = matrix[i], matrix[pivot]
            sign *= -1
        entry = matrix[i][i]
        value *= entry
        for j in range(i + 1, len(matrix)):
            factor = matrix[j][i] / entry
            matrix[j] = [u - factor*v for u, v in zip(matrix[j], matrix[i])]
    return sign*value


def hessian(rho):
    """Second variation of J in the ten independent inverse-metric directions."""
    g = (-1, 1, 1, 1)
    directions = []
    for i, j in combinations_with_replacement(range(4), 2):
        directions.append({(i, j), (j, i)})
    flux = {(1, 2): 1, (2, 1): -1}
    def entry(X, Y):
        tx = sum(g[a] for a, b in X if a == b)
        ty = sum(g[a] for a, b in Y if a == b)
        product = sum(g[a]*g[b] for a, b in X if (b, a) in Y)
        magnetic = sum(flux.get((a, c), 0)*flux.get((b, d), 0)
                       for a, b in X for c, d in Y)
        return (1-rho)*(F(product, 2) - F(tx*ty, 4)) - rho*magnetic
    return [[entry(x, y) for y in directions] for x in directions]


def dot(v, w):
    return sum(a*b for a, b in zip(v, w))


def cross(v, w):
    return tuple(v[(i+1)%3]*w[(i+2)%3] - v[(i+2)%3]*w[(i+1)%3]
                 for i in range(3))


def rank(rows):
    matrix = [list(map(F,row)) for row in rows]
    i = 0
    for j in range(len(matrix[0])):
        pivot = next((s for s in range(i,len(matrix)) if matrix[s][j]),None)
        if pivot is None:
            continue
        matrix[i],matrix[pivot] = matrix[pivot],matrix[i]
        for s in range(i+1,len(matrix)):
            k = matrix[s][j]/matrix[i][j]
            matrix[s] = [a-k*b for a,b in zip(matrix[s],matrix[i])]
        i += 1
        if i==len(matrix): break
    return i


def gauge_count():
    """Check the null harmonic constraint and coordinate-gauge quotient."""
    cov = (-13,3,4,12)
    g = (-1,1,1,1)
    contr = [a*b for a,b in zip(cov,g)]
    assert dot(cov,contr)==0
    entries = list(combinations_with_replacement(range(4),2))
    def harmonic(q):
        tr = sum(g[a]*q[a][a] for a in range(4))
        return [sum(contr[a]*q[a][b] for a in range(4))-F(cov[b]*tr,2) for b in range(4)]
    harm = []
    for a,b in entries:
        q = [[0]*4 for _ in range(4)]
        q[a][b] = q[b][a] = 1
        harm.append(harmonic(q))
    gauge = []
    for j in range(4):
        q = [[cov[a]*(b==j)+cov[b]*(a==j) for b in range(4)] for a in range(4)]
        assert harmonic(q) == [0]*4
        gauge.append([q[a][b] for a,b in entries])
    h_rank,g_rank=rank(harm),rank(gauge)
    assert h_rank==g_rank==4
    return {'null_covector':cov, 'harmonic_constraint_rank':h_rank,
            'residual_coordinate_gauge_rank':g_rank,'physical_tensor_amplitudes':10-h_rank-g_rank}


def symbol(n, u, dielectric):
    """Compress the D,B evolution to the Gauss plane perpendicular to n."""
    v = cross(n, u)
    assert dot(n,n) == dot(u,u) == dot(v,v) == 1
    zero = (F(0),)*3
    basis = [(u, zero), (v, zero), (zero, u), (zero, v)]
    matrix, energy = [], []
    for disp, mag in basis:
        electric = (disp[0],disp[1],disp[2]/dielectric)
        waves = (tuple(-x for x in cross(n,mag)), cross(n,electric))
        assert dot(n,waves[0]) == dot(n,waves[1]) == 0
        matrix.append([dot(i,waves[0])+dot(j,waves[1]) for i,j in basis])
        energy.append([dot(i,electric)+dot(j,mag) for i,j in basis])
    # The rows so far are images of each basis vector. Transpose to the column action.
    M = list(zip(*matrix))
    S = [[dot(energy[i],col) for col in zip(*M)] for i in range(4)]
    assert all(S[i][j] == S[j][i] for i in range(4) for j in range(4))
    assert all(determinant([row[:j] for row in energy[:j]])>0 for j in range(1,5))
    xroot = n[2]**2 + (1-n[2]**2)/dielectric
    for omega in (-2,-1,0,1,2):
        assert determinant([[F(omega)*(i==j)-M[i][j] for j in range(4)] for i in range(4)]) == (omega**2-1)*(omega**2-xroot)
    return str(xroot)


def exact_symbol():
    vacuum = determinant(hessian(0))
    assert vacuum
    samples = [F(i, 8) for i in range(11)]
    for rho in samples:
        assert determinant(hessian(rho)) == vacuum*(1-rho)**8*(1+rho)**2
    # The Hessian entries are affine in rho. Equality at eleven distinct rationals
    # proves the degree-at-most-ten determinant identity at every real rho.
    roots = {}
    unit = tuple(map(F,(0,1,0)))
    for name, n, u in [('transverse',(F(1),F(0),F(0)),unit),
                       ('axial',(F(0),F(0),F(1)),unit),
                       ('oblique',(F(3,13),F(4,13),F(12,13)),(F(-4,5),F(3,5),F(0)))]:
        roots[name] = {str(A):symbol(n,u,A) for A in (F(1),F(31,15),F(7,4))}
    h,j,r,w=F(1,2),F(11,8),F(1,4),F(3,4)
    th=2*h+j
    C=h*h+2*h*j-1-r-w/2
    dC=2*(h+j)*(1+r-th*h)+2*h*(1-r-th*j)+4*h*r+th*w
    R=r+w-1
    dR=-4*h*r-2*th*w
    assert C==dC==R==0 and dR==F(-65,16)
    return {'hessian_vacuum_det':str(vacuum), 'unisolvent_rho_points':[str(q) for q in samples],
            'harmonic_null_quotient':gauge_count(),
            'hessian_ratio_at_crossing':str(determinant(hessian(r))/vacuum),
            'gauss_plane_extraordinary_frequency_squared':roots, 'ricci_time_slope':str(dR),
            'det_ricci_time_slope':str(dR*(1+r)**2*(1-r))}


def box_bound():
    """Bounding logarithmic slopes after exact cancellation in the scalar coordinate."""
    lo_h, hi_h, lo_j, hi_j, lo_r, hi_r, lo_s, hi_s, lo_a, hi_a = map(
        F,('.4','.6','1.2','1.6','.2','.31','.78','.96','.95','1.05'))
    lo_th, hi_th=2*lo_h+lo_j,2*hi_h+hi_j
    proper_derivs = [max(abs(1+lo_r-hi_th*hi_h),abs(1+hi_r-lo_th*lo_h)),
                     max(abs(1-hi_r-hi_th*hi_j),abs(1-lo_r-lo_th*lo_j)),
                     4*hi_h*hi_r,hi_th*hi_s,hi_a*hi_h]
    margins = [F('.1'),F('.175'),F('.05'),F('.08'),F('.05')]
    assert (lo_s+margins[3])**2<F(3,4)<(hi_s-margins[3])**2
    assert all(v/50 < margin for v,margin in zip(proper_derivs,margins))
    lo_v,hi_v=F('.64'),F('.74')
    def v2(r):
        return (1-r*r)/(1+4*r-r*r)
    assert lo_v**2<v2(hi_r)<v2(lo_r)<hi_v**2
    lo_U,hi_U=1/(hi_a*hi_s),1/(lo_a*lo_s)
    lo_W,hi_W=lo_v*lo_U,hi_v*hi_U
    low_y=lo_U*(1-hi_v)/hi_W
    high_y=hi_U*(1-lo_v)/lo_W
    assert F(1,4)<low_y<high_y<F(4,5)
    assert max(F(1,100), F(4,5)/100)<lo_s/50
    M=(hi_h+hi_j)/lo_s
    Mp=2/lo_s**2
    rp=4*hi_h*hi_r/lo_s
    rpp=4*hi_r*max(abs(4*lo_h**2-1-hi_r),abs(4*hi_h**2-1-lo_r))/lo_s**2
    # Fv = log v. Both rational denominators are strictly positive.
    d1=1-hi_r**2; d2=1+4*lo_r-lo_r**2
    Fv1=hi_r/d1+(2-lo_r)/d2
    Fv2=(1+hi_r**2)/d1**2+1/d2+2*(2-lo_r)**2/d2**2
    N=M+Fv1*rp
    Np=Mp+Fv2*rp**2+Fv1*rpp
    U2=hi_U*(M*M+Mp); W2=hi_W*(N*N+Np); W1=hi_W*N
    assert U2<16 and W2<26 and W1<F('4.2')
    # Bound d and l with enclosing rational radicals. Signs are explicit.
    rl,rh,s3l,s3h=map(F,('1.437','1.438','1.732','1.733'))
    assert rl**2<F(31,15)<rh**2 and s3l**2<3<s3h**2
    Ml,Mh=F(15,4)/s3h,F(15,4)/s3l
    Pl,Ph=F(544,465)/s3h,F(544,465)/s3l
    ll=rh*((1-rh)*Mh+(2-rh)*Pl)/2
    lh=rl*((1-rl)*Ml+(2-rl)*Ph)/2
    assert F('-.42')<ll<lh<F('-.39')
    assert rh-1 + F('.42')/100 < F('.45')
    residual=(16+26*(1+F('.45')**3))/6 + F('4.2')*(F('.44')*F('.42')+F('.42')**2/200)
    normalized_bound=residual/lo_W
    assert normalized_bound < 14
    return {'proper_interval':'[-1/50,1/50]','epsilon_interval':'(0,1/100]',
            'rigorous_bounds':{'U_second':'<16','W_second':'<26','W_first':'<4.2',
                'Taylor_error_in_normalized_delay':'<14*epsilon^2'},
            'exact_upper_error_factor':str(normalized_bound),
            'exact_lower_delay':str(low_y), 'exact_upper_delay':str(high_y)}


def coeff_product(left, right, i):
    return sum((left[j]*right[i-j] for j in range(i+1)),D(0))


def time_series(order):
    """Proper-time Taylor polynomials for the background and distance primitives."""
    h=[D(1)/2]; j=[D(11)/8]; r=[D(1)/4]; s=[D(3).sqrt()/2]; inva=[D(1)]; invb=[D(1)]
    for k in range(order):
        theta=[2*h[i]+j[i] for i in range(k+1)]
        one=D(k==0)
        derivatives=[one+r[k]-coeff_product(theta,h,k),one-r[k]-coeff_product(theta,j,k),
                     -4*coeff_product(h,r,k),-coeff_product(theta,s,k),
                     -coeff_product(h,inva,k),-coeff_product(j,invb,k)]
        for seq, val in zip((h,j,r,s,inva,invb),derivatives):
            seq.append(val/(k+1))
    rr=[coeff_product(r,r,k) for k in range(order)]
    d=[D(k==0)+4*r[k]-rr[k] for k in range(order)]
    nom=[D(k==0)-rr[k] for k in range(order)]
    vv=[(nom[0]/d[0]).sqrt()]
    for k in range(1,order):
        # Solve d*v*v = 1-r^2 at the next order, where v[k] enters linearly.
        v0=vv+[D(0)]
        v2=[coeff_product(v0,v0,j) for j in range(k+1)]
        vv.append((nom[k]-coeff_product(d,v2,k))/(2*d[0]*vv[0]))
    def primitive(seq):
        return [D(0)]+[seq[k]/(k+1) for k in range(order)]
    return (primitive(s),primitive(inva),
            primitive([coeff_product(vv,inva,k) for k in range(order)]),primitive(invb))


def evaluate(poly, t):
    total=D(0)
    for coef in reversed(poly):
        total=total*t+coef
    return total


def invert(poly,target):
    if not target: return D(0)
    lo,hi=D('-.02'),D('.02')
    assert evaluate(poly,lo)<target<evaluate(poly,hi)
    for _ in range(185):
        mid=(lo+hi)/2
        if evaluate(poly,mid)<target: lo=mid
        else: hi=mid
    return (lo+hi)/2


def arrivals(series,eps,control=None):
    chi,I,S,axial = series
    if control=='axial': I=S=axial
    if control=='Maxwell': S=I
    te=invert(chi,-eps)
    target=evaluate(S,te)-evaluate(I,te)
    return evaluate(chi,invert(S,target))/eps


def numerical():
    with localcontext() as ctx:
        ctx.prec=65
        rho, h, theta, s0=D(1)/4,D(1)/2,D(19)/8,D(3).sqrt()/2
        r=(D(31)/15).sqrt()
        # t_r=(1-r)t_e + c*t_e^2 from proper-time distance primitives.
        # scalar label: chi=s0*(t-theta*t^2/2)+O(t^3).
        rhot=-4*h*rho
        logv_t=rhot*(-rho/(1-rho**2)-(2-rho)/(1+4*rho-rho**2))
        c=r*((2-r)*logv_t+(r-1)*h)/2
        d,l=r-1,(c+r*(1-r)*theta/2)/s0
        direct=r*((1-r)*D(15)/(4*D(3).sqrt())+(2-r)*D(544)/(D(465)*D(3).sqrt()))/2
        assert abs(l-direct)<D('1e-60')
        series12,series20=time_series(12),time_series(20)
        vals=[]
        for eps in map(D,('.01','.004','.001','.00025','.00001')):
            coarse,fine=arrivals(series12,eps),arrivals(series20,eps)
            assert abs(coarse-fine)<D('1e-14') and abs(fine-d-l*eps)<14*eps**2
            assert arrivals(series20,eps,'axial')==arrivals(series20,eps,'Maxwell')==0
            vals.append(dict(epsilon=str(eps), normalized_delay=f'{fine:.18f}',
                             convergence_change=f'{abs(fine-coarse):.4E}',
                             residual_over_epsilon_squared=f'{(fine-d-l*eps)/eps**2:.12f}'))
        return {'parameter':'background proper time','decimal_precision':ctx.prec,
                'Taylor_orders':[12,20], 'd':f'{d:.18f}','l':f'{l:.18f}',
                'Maxwell_and_axial_normalized_delay':'0','values':vals}


if __name__=='__main__':
    print(json.dumps({'source_and_symbol':exact_symbol(),'independent_bound':box_bound(),
                      'integrated_receptions':numerical()},sort_keys=True,indent=2))

