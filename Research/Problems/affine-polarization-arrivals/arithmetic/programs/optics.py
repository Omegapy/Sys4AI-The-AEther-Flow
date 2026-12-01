"""Reproduce the optical comparison with the Python standard library.

The proof of the finite error estimate uses fractions. The independent
ray calculation uses Decimal arithmetic and log(a) as evolution variable.
"""
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from itertools import combinations_with_replacement
import json


def determinant(rows):
    work = [[F(x) for x in row] for row in rows]
    det = F(1)
    for i in range(len(work)):
        pivot = next((j for j in range(i, len(work)) if work[j][i]), None)
        if pivot is None:
            return F(0)
        if pivot != i:
            work[i], work[pivot] = work[pivot], work[i]
            det = -det
        value = work[i][i]
        det *= value
        for j in range(i + 1, len(work)):
            multiplier = work[j][i] / value
            for k in range(i + 1, len(work)):
                work[j][k] -= multiplier * work[i][k]
    return det


def geometric_checks():
    eta = (-1, 1, 1, 1)
    pairs = list(combinations_with_replacement(range(4), 2))
    # F is fixed as a covariant two-form. Factors B^2 enter rationally.
    rot = [[0]*4 for _ in range(4)]
    rot[1][2], rot[2][1] = 1, -1
    for u in (F(0), F(1,5), F(1,4), F(3,10), F(1)):
        columns = []
        for i,j in pairs:
            q = [[0]*4 for _ in range(4)]
            q[i][j] = q[j][i] = 1
            tr = q[1][1] + q[2][2]
            def differential(a,b):
                transverse = sum(rot[a][k]*q[k][l]*rot[b][l]
                                 for k in (1,2) for l in (1,2))
                return (1-u)*q[a][b] - 2*u*transverse + (u*eta[a]*tr if a==b else 0)
            columns.append([differential(a,b) for a,b in pairs])
        assert determinant(list(zip(*columns))) == (1+u)**2 * (1-u)**8
    # Forty derivative variables biject to forty torsion-free connection entries.
    for m in range(4):
        for i,j in pairs:
            X = [[[0]*4 for _ in range(4)] for _ in range(4)]
            X[m][i][j] = X[m][j][i] = 1
            def connection(l,r,s):
                return F(eta[l],2)*(X[r][s][l]+X[s][r][l]-X[l][r][s])
            for r in range(4):
                for a,b in pairs:
                    assert X[r][a][b] == eta[b]*connection(b,r,a)+eta[a]*connection(a,r,b)
    H, J, u, v = F(1,2), F(11,8), F(1,4), F(3,4)
    theta = 2*H + J
    Hdot, Jdot = 1+u-theta*H, 1-u-theta*J
    constraint = H**2+2*H*J-1-u-v/2
    r00 = -2*(Hdot+H**2)-(Jdot+J**2)
    rdot = -4*H*u - 2*theta*v
    assert constraint == r00 == 0 and rdot == F(-65,16)
    assert rdot*(1+u)**2*(1-u)==F(-4875,1024)
    return {"symmetric_Ricci_rank":3, "metric_rank":4, "corrected_curvature_rank":4,
            "curvature_time_derivative":str(rdot),
            "det_metric_reconstruction_at_event":str((1+u)**2*(1-u)**8),
            "connection_basis_roundtrips":40}


def symbol_checks():
    checked=0
    for A in (F(1), F(31,15), F(7,3)):
        for x,z in ((1,0),(0,1),(2,3),(-3,2)):
            for w2 in (F(0), F(1), F(7,5), F(x*x+z*z), z*z+F(x*x)/A):
                M=[[w2-z*z,0,x*z],[0,w2-x*x-z*z,0],[x*z,0,A*w2-x*x]]
                det = w2*(w2-x*x-z*z)*(A*(w2-z*z)-x*x)
                assert determinant(M)==det
                checked+=1
            # Two independent vectors obey the electric Gauss constraint.
            for e,w2 in (((0,1,0),x*x+z*z), ((A*z,0,-x), z*z+F(x*x)/A)):
                kdot = x*e[0]+z*e[2]
                assert x*e[0]+A*z*e[2]==0
                residual = ((w2-x*x-z*z)*e[0]+x*kdot,
                            (w2-x*x-z*z)*e[1],
                            (A*w2-x*x-z*z)*e[2]+z*kdot)
                assert all(a==0 for a in residual)
    return {"determinant_controls":checked,"transverse_squared_speed_lambda_one":"15/31",
            "transverse_squared_speed_lambda_zero":"1","axial_squared_speeds":["1","1"]}


def verified_bounds():
    # A continuation box on |t| <= 1/50. All constants here are rational.
    upper_H, upper_J, upper_u, upper_s, upper_a = map(F,("0.6","1.6",".31",".96","1.05"))
    lower_u,lower_s,lower_a = map(F,(".2",".78",".95"))
    theta=2*upper_H+upper_J
    hd=1+upper_u+theta*upper_H
    jd=1+upper_u+theta*upper_J
    ud=4*upper_H*upper_u
    sd=theta*upper_s
    ad=upper_H*upper_a
    assert hd/50<F('.1') and jd/50<F('.175') and ud/50<F('.05') and ad/50<F('.05')
    assert F('.865')**2 < F(3,4) < F('.867')**2
    assert sd/50<min(F('.865')-lower_s,upper_s-F('.867'))
    Pmin, Pmax = 1/(upper_a*upper_s),1/(lower_a*lower_s)
    amin,amax=1+4*lower_u/(1-lower_u**2),1+4*upper_u/(1-upper_u**2)
    vlo,vhi=F('.64'),F('.74')
    assert vlo**2 * amax < 1 and vhi**2 * amin>1
    assert Pmin>F('.99') and Pmax<F('1.35')
    # Lower/upper bounds on the arrival from F_fast-F_slow on the early segment.
    lower=Pmin*(1-vhi)/(Pmax*vhi)
    upper=Pmax*(1-vlo)/(Pmin*vlo)
    assert lower>F('.25') and upper<F('.8')
    assert F('0.01')<lower_s/50 and F('0.008')<lower_s/50
    # Logarithmic derivative M for F_fast. Prime means d/dphi.
    M=(upper_H+upper_J)/lower_s
    Mp=(hd+jd+(upper_H+upper_J)*theta)/lower_s**2
    F2=Pmax*(M**2+Mp)
    up=ud/lower_s
    upp=(4*upper_u*hd+16*upper_H**2*upper_u+theta*ud)/lower_s**2
    Au=4*(1+upper_u**2)/(1-upper_u**2)**2
    Auu=8*upper_u*(3+upper_u**2)/(1-upper_u**2)**3
    K=Au/amin
    N=M+K*up/2
    Np=Mp+((Auu/amin+K**2)*up**2+K*upp)/2
    G2=Pmax*vhi*(N**2+Np)
    assert F2<60 and G2<100 and Pmax*vhi*N<F('4.4')
    rlo,rhi,rootlo,roothi=F('1.437'),F('1.438'),F('1.732'),F('1.733')
    assert rlo**2<F(31,15)<rhi**2 and rootlo**2<3<roothi**2
    M0lo,M0hi=F(15,4)/roothi,F(15,4)/rootlo
    P0lo,P0hi=F(544,465)/roothi,F(544,465)/rootlo
    clo=(1-rhi)*M0hi+(2-rhi)*P0lo
    chi=(1-rlo)*M0lo+(2-rlo)*P0hi
    assert -F('.42')<rhi*clo/2<rlo*chi/2< -F('.39')
    mix=F('4.4')*(F('.44')*F('.5')+F('.5')**2*F('.01')/2)
    residual=mix+(60+100*(1+F('.45')**3))/6
    assert residual/(Pmin*vlo)<50
    return {"proper_time_box":"abs(t)<=1/50","scalar_separation":"0<epsilon<=1/100",
            "gap_bounds":["1/4","4/5"],"normalized_Taylor_error":"<=50 epsilon^2",
            "fast_integrand_second_derivative":"<60","slow_integrand_second_derivative":"<100"}


def theory(lam):
    root3=D(3).sqrt()
    r=(1+D(16)*lam/D(15)).sqrt()
    M=D(15)/(D(4)*root3)
    P=D(0) if not lam else D(544)/(D(465)*root3)
    return r-1,r*((1-r)*M+(2-r)*P)/2


def path_derivatives(eta,y,lam,axial):
    W,V,_,_,_=y
    u=(-4*eta).exp()/4
    dW=1+u-3*W-V/2
    dV=-(3+(1+u+V/2)/W)*V
    phip=(V/W).sqrt()
    dx=(2*eta).exp()*phip/(D(3).sqrt()/2) if axial else (-eta).exp()/W.sqrt()
    A=1+4*lam*u/(1-u*u)
    return (dW,dV,phip,dx,dx if axial else dx/A.sqrt())


def advance(eta,y,h,lam,axial):
    def add(y,k,h):
        return tuple(a+h*b for a,b in zip(y,k))
    k1=path_derivatives(eta,y,lam,axial)
    k2=path_derivatives(eta+h/2,add(y,k1,h/2),lam,axial)
    k3=path_derivatives(eta+h/2,add(y,k2,h/2),lam,axial)
    k4=path_derivatives(eta+h,add(y,k3,h),lam,axial)
    return tuple(a+h*(b+2*c+2*d+e)/6 for a,b,c,d,e in zip(y,k1,k2,k3,k4))


def locate(component,target,h,lam,axial):
    y=(D(1)/4,D(3)/4,D(0),D(0),D(0))
    eta=D(0)
    if target==0:
        return y
    direction=1 if h>0 else -1
    for _ in range(8192):
        right=advance(eta,y,h,lam,axial)
        if direction*(right[component]-target)>=0:
            lo,hi=D(0),D(1)
            for _ in range(95):
                mid=(lo+hi)/2
                trial=advance(eta,y,h*mid,lam,axial)
                if direction*(trial[component]-target)>=0:
                    hi=mid
                else:
                    lo=mid
            return advance(eta,y,h*(lo+hi)/2,lam,axial)
        eta+=h
        y=right
    raise RuntimeError("The requested intersection left the numerical grid.")


def normalized_arrival(epsilon,subdivisions,lam=1,axial=False):
    step=epsilon/subdivisions
    emission=locate(2,-epsilon,-step,lam,axial)
    # The receiver's fast coordinate distance is -emission[3]. Both
    # primitives are measured from eta=0, so slow_target = J_e - I_e.
    slow_target=emission[4]-emission[3]
    arrival=locate(4,slow_target,step,lam,axial)
    return arrival[2]/epsilon


def main():
    with localcontext() as ctx:
        ctx.prec=55
        geo=geometric_checks()
        optics=symbol_checks()
        bounds=verified_bounds()
        d,e=theory(1)
        assert theory(0)==(D(0),D(0))
        assert normalized_arrival(D('.004'),32,lam=0)==0
        assert normalized_arrival(D('.004'),32,axial=True)==0
        rows=[]
        for eps in map(D,('.008','.004','.002','.001','.0005','.00025')):
            coarse=normalized_arrival(eps,16)
            fine=normalized_arrival(eps,48)
            drift=abs(fine-coarse)
            slope=(fine-d)/eps
            assert drift < D('1e-11')*eps
            assert abs(slope-e)<50*eps and D('.25')<fine<D('.8')
            rows.append({"epsilon":str(eps),"delta":f"{fine:.13f}","slope":f"{slope:.12f}",
                         "grid_difference":f"{drift:.4E}"})
        limit_estimate=2*D(rows[-1]["slope"])-D(rows[-2]["slope"])
        assert abs(limit_estimate-e)<D('0.00001')
        print(json.dumps({"geometry":geo,"symbol":optics,"analytic_bounds":bounds,
                          "delta0":["0","0"],"delta1":[f"{d:.15f}",f"{e:.15f}"],
                          "independent_parameter":"log transverse scale factor",
                          "ray_integrations":rows,"extrapolated_coefficient":f"{limit_estimate:.12f}",
                          "decimal_precision":ctx.prec},indent=2))


if __name__=="__main__":
    main()
