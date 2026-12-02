"""Exact final senior checks for finite clock schedules and a curved model.

The Kasner curvature coefficients use R^a_bcd = ∂c Γ^a_db − ∂d Γ^a_cb + …
and the signature (−+++). Run with standard-library Python 3.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
import json


def pair_certificate(first, second):
    """The two endpoint products of w(t)=c(t-p) determine the pole p."""
    a,b=first
    c,d=second
    if a+b == c+d:
        return None
    p=Q(a*b-c*d,a+b-c-d)
    if min(a,c)<=p<=max(b,d):
        return None
    scale=(a-p)*(b-p)
    assert scale==(c-p)*(d-p)>0
    return p,scale


def compatible(arcs):
    distinct=sorted(set(arcs))
    if len(distinct)<2:
        return True
    candidate=pair_certificate(*distinct[:2])
    if candidate is None:
        return False
    p,scale=candidate
    return (not min(a for a,b in distinct)<=p<=max(b for a,b in distinct)
            and all((a-p)*(b-p)==scale for a,b in distinct))


def finite_schedules():
    # Count triples with pairwise fits but no joint fit, then ask whether
    # each impossible quadruple is detected by a subset of size at most 3.
    arcs=list(combinations(range(8),2))
    triples=Counter()
    for test in combinations(arcs,3):
        all_pairs=all(compatible(pair) for pair in combinations(test,2))
        joint=compatible(test)
        assert not joint or all_pairs
        triples['joint' if joint else 'min3' if all_pairs else 'min2']+=1
    quads=Counter()
    for test in combinations(arcs,4):
        joint=compatible(test)
        all_triples=all(compatible(t) for t in combinations(test,3))
        assert joint==all_triples
        quads['joint' if joint else 'certified_rigid']+=1
    prescribed=[(0,9),(1,6),(2,4)]
    expected={(0,1):('-3','36','72/35'),(1,2):('-2','24','108/11'),(0,2):('-8/3','280/9','700/143')}
    details=[]
    for i,j in combinations(range(3),2):
        p,S=pair_certificate(prescribed[i],prescribed[j])
        a,b=prescribed[3-i-j]
        duration=(b-a)*S/((a-p)*(b-p))
        assert tuple(map(str,(p,S,duration)))==expected[i,j]
        details.append({'matched':[i+1,j+1], 'p':str(p),'Q':str(S),'omitted_duration':str(duration)})
    assert not compatible(prescribed)
    assert compatible([(0,9),(0,9)])
    assert not compatible([(0,4),(1,3)])
    assert not compatible([(-4,-2),(2,4)])  # same product about p=0, on opposite sides
    left=[Q(0),Q(1,4),Q(1,2),Q(2,3),Q(3,4),Q(1)]
    positive_list=[(a,8/(1+a)-1) for a in left]
    assert compatible(positive_list)
    assert all(a<b and (1+a)*(1+b)==8 for a,b in positive_list)
    return {'all_triples_on_8_marks':dict(triples),'all_quadruples_on_8_marks':dict(quads),
            'three_nested_records':details,'three_distinct_poles':True,
            'six_arcs_on_one_nonconstant_model':[[str(a),str(b)] for a,b in positive_list],
            'opposite_side_test':'Equal products about 0 do not permit a positive affine factor between -4 and 4.'}


def kasner():
    # Direct coordinate curvature at T=cube(t) (T*=1). Only the temporal
    # metric derivatives are nonzero, so no symbolic tensor library is needed.
    p=(Q(-1,3),Q(2,3),Q(2,3))
    assert sum(p)==sum(x*x for x in p)==1
    dims=range(4)
    all_components=list(product(dims,repeat=4))
    observations=[]
    for step in [1,2]:
        T=Q(step**3)
        scale=[Q(step)**int(3*alpha) for alpha in p]
        diag=[Q(-1)]+[a*a for a in scale]
        ds=[Q(0)]+[2*p[i]*diag[i+1]/T for i in range(3)]
        dds=[Q(0)]+[2*p[i]*(2*p[i]-1)*diag[i+1]/T**2 for i in range(3)]
        def first(i,j,k):
            return ds[i] if i==j and k==0 else 0
        def second(i,j,k,l):
            return dds[i] if i==j and k==l==0 else 0
        gamma={}
        dg={}
        for a,i,j in product(dims,repeat=3):
            term=first(a,i,j)+first(a,j,i)-first(i,j,a)
            gamma[a,i,j]=term/(2*diag[a])
            for d in dims:
                delta=(second(a,i,j,d)+second(a,j,i,d)-second(i,j,a,d))/(2*diag[a])
                if d==0:
                    delta-=term*ds[a]/(2*diag[a]**2)
                dg[d,a,i,j]=delta
        R={}
        for a,b,c,d in all_components:
            r=dg[c,a,d,b]-dg[d,a,c,b]
            r+=sum(gamma[a,c,n]*gamma[n,d,b]-gamma[a,d,n]*gamma[n,c,b] for n in dims)
            R[a,b,c,d]=diag[a]*r
        assert all(sum(R[a,b,a,d]/diag[a] for a in dims)==0 for b,d in product(dims,repeat=2))
        E=[R[0,i,0,i]/diag[i] for i in range(1,4)]
        K=sum(R[a,b,c,d]**2/(diag[a]*diag[b]*diag[c]*diag[d]) for a,b,c,d in all_components)
        assert E==[Q(-4,9)/T**2,Q(2,9)/T**2,Q(2,9)/T**2]
        assert K==Q(64,27)/T**4
        # F(T,x,y,z)=(T,x+1,-z,y) preserves the equal y,z factors; swapping
        # x and y would fail except on the unit-time slice.
        assert diag[2]==diag[3]
        assert (diag[1]==diag[2])==(T==1)
        assert all(gamma[a,0,0]==0 for a in dims)
        observations.append({'T':str(T),'Ricci_nonzero':0,'tidal_diagonal':list(map(str,E)),
                             'K':str(K),'proper_time_at_fixed_spatial_position':'dT'})
    marks=[Q(i) for i in (1,3,6,11)]
    nodes=[Q(3,2),Q(4),Q(17,2)]
    assert all(x<t<y for x,t,y in zip(marks,nodes,marks[1:]))
    center=(nodes[0]+nodes[1])/2
    radius=(nodes[1]-nodes[0])/2
    later=nodes[2]-center
    assert (center,radius,later)==(Q(11,4),Q(5,4),Q(23,4))
    return {'exponents':list(map(str,p)),'observed':observations,'elapsed':[2,3,5],
            'center_radius_later':list(map(str,(center,radius,later))),
            'uniform_summary':'K=64/(27T^4), for T>0, deduced from the power-law connection.'}


def branch_controls():
    def q(a,b,k,t):
        return a+b*t-k*t*t/2
    A=Q(9,8); r=Q(1,2)
    assert q(A,0,1,-r)==q(A,0,1,r)==1
    assert q(A,0,1,Q(3,4))==Q(27,32)
    mid=Q(1,4); now=q(A,0,1,mid)
    assert now==Q(35,32)
    old_derivative=-mid
    spatial=sum(x*x for x in [Q(1,2),1,1])
    signed=-old_derivative**2 + spatial
    wrong=old_derivative**2 + spatial
    assert (signed,wrong,wrong-signed)==(Q(35,16),Q(37,16),Q(1,8))
    # Rate near-miss in the second signed review: at the lower point e^3>7,
    # while at the upper point exp(98/25)<exp(4)<3^4<99.
    lo,hi=Q(3,2),Q(49,25)
    assert (2+lo)/(2-lo)==7 < 1+3+Q(9,2)
    assert (2+hi)/(2-hi)==99 and 3**4<99 and 2*hi<4
    # The separate radius and positive-scale cancellations can each fail.
    assert q(0,0,-2,Q(1))==q(0,0,-2,Q(-1))==1
    assert q(1,1,Q(-1,2),Q(0))==1 and -(Q(1)**2)==2*Q(-1,2)
    return {'centered_point_example_q_3_over_4':'27/32','physical_model_without_extra_data':'bracket (3/2,49/25) supplies two elapsed-time matches',
            'temporal_sign_control':[str(signed),str(wrong),str(wrong-signed)],'separate_positivity_degeneracies_tested':True}


if __name__=='__main__':
    print(json.dumps({'schedules':finite_schedules(),'model':kasner(),'branches':branch_controls()},
                     indent=2,sort_keys=True))
