"""Direct rational coordinate-tensor checks for the Maxwell stress clarification."""
from fractions import Fraction as Q
from itertools import product
import json


def form(electric, magnetic):
    field = [[Q(0) for _ in range(4)] for _ in range(4)]
    field[2][0], field[0][2] = electric, -electric
    field[1][2], field[2][1] = magnetic, -magnetic
    return field


def coordinate_stress(z, h, electric, magnetic, background):
    metric = [-Q(1), Q(1), 1+z*h, 1-z*h]
    assert min(metric[2:]) > 0
    inverse = [1/g for g in metric]
    field = form(z*electric, background+z*magnetic)
    invariant = sum(inverse[i]*inverse[j]*field[i][j]**2
                    for i,j in product(range(4), repeat=2))/4
    return [sum(inverse[j]*field[i][j]**2 for j in range(4))-metric[i]*invariant
            for i in range(4)]


def tangent(h, electric, magnetic, background):
    g = [-Q(1),Q(1),Q(1),Q(1)]
    q = [0,0,h,-h]
    gi = [1/x for x in g]
    dgi = [-v/x**2 for x,v in zip(g,q)]
    F = form(0,background)
    f = form(electric,magnetic)
    I = dI = Q(0)
    for i,j in product(range(4), repeat=2):
        I += gi[i]*gi[j]*F[i][j]**2/4
        dI += ((dgi[i]*gi[j]+gi[i]*dgi[j])*F[i][j]**2
               +2*gi[i]*gi[j]*F[i][j]*f[i][j])/4
    stress = []
    for i in (2,3):
        stress.append(sum(dgi[j]*F[i][j]**2+2*gi[j]*F[i][j]*f[i][j] for j in range(4))
                      - q[i]*I - g[i]*dI)
    dvolume = sum(gi[i]*q[i] for i in range(4))/2
    def excitation(i,j):
        return (dvolume*gi[i]*gi[j]+dgi[i]*gi[j]+gi[i]*dgi[j])*F[i][j]+gi[i]*gi[j]*f[i][j]
    return (stress[0]-stress[1])/2, excitation(0,2), excitation(1,2)


def check():
    trials = 0
    for B,h,e,b,z in product([Q(-2,3),Q(0),Q(1,2),Q(1)],
                               [Q(-2,3),Q(0),Q(1),Q(4,3)],
                               [Q(-5,7),Q(0),Q(3,4)],
                               [Q(-1),Q(0),Q(7,5)],
                               [Q(-2,3),Q(0),Q(3,5),Q(1)]):
        if abs(z*h)>=1:
            continue
        trials += 1
        T=coordinate_stress(z,h,e,b,B)
        plus=(T[2]-T[3])/2
        exact=((B+z*b)**2-z*z*e*e)/(2*(1+z*h))
        remainder=z*z*((b-B*h)**2-e*e)/(2*(1+z*h))
        slope=B*b-B*B*h/2
        assert plus==exact==B*B/2+z*slope+remainder
        assert tangent(h,e,b,B)==(slope,e,b-B*h)
    unit_B_pure_metric=tangent(Q(1),Q(0),Q(0),Q(1))[0]
    crossing_pure_metric=Q(1,2)*unit_B_pure_metric
    assert crossing_pure_metric==-Q(1,4)
    # Isolate offsets in the right-travelling gravitational and electric equations.
    # For (h_t,h_x,e,b)=(G,-G,E,E), take half the two wave and curl rows.
    for B,G,E,h in product([Q(-2,3),Q(1,2)],repeat=4):
        source_gravity=2*tangent(h,E,E,B)[0]
        source_light=B*(-G)
        assert source_gravity/2==B*E-B**2*h/2
        assert source_light/2==-B*G/2
        assert 2*G*(B*E)+4*E*(-B*G/2)==0
    return {'method':'Independent direct covariant contractions and their metric and field differentials using Python Fraction.',
            'finite_rational_samples':trials,
            'signature_domain':'|z h| < 1 for the chosen diagonal chart family; the two affine laws are used only in their local regular magnetic branches.',
            'exact_screen':'[(B+zb)^2−z²e²]/[2(1+zh)]',
            'linear_screen':'B b−B²h/2','field_only':'B b','metric_only':'−B²h/2',
            'exact_residual':'z²[(b−Bh)²−e²]/[2(1+zh)]',
            'magnetic_only_residual_at_z_one':'(b−Bh)²/[2(1+h)] with e=0 and |h|<1',
            'crossing_metric_only_h_one_b_e_zero':str(crossing_pure_metric),
            'linear_excitation':{'H0y':'e','Hxy':'b−Bh'},
            'right_going_cross_terms':['B E','−B G/2'],
            'weight':'diag(1,2) on (G,E) for the isolated reciprocal exchange',
            'interpretation':'The metric-only diagonal Maxwell term is algebraic in h. The high-frequency fronts and given path coefficients depend on the principal sheets.'}


if __name__=='__main__':
    print(json.dumps(check(),ensure_ascii=False,indent=2))
