"""Independent exact controls for the marked-clock reconciliation.

Run with python3 -B check.py. No third-party package is required.
The interval survey and frame computations supplement the analytical proofs.
"""
from fractions import Fraction as Q
from itertools import combinations, product
import json


def schedule_survey():
    """Compare interval geometry with a direct algebraic existence test."""
    times = [Q(i, 3) for i in range(-4, 6)]
    arcs = list(combinations(times, 2))
    exceptional = 0
    negative_and_positive_slopes = set()
    for (a, b), (c, d) in combinations(arcs, 2):
        nested = (a < c < d < b) or (c < a < b < d)
        predicted = nested and a+b != c+d
        # For nonconstant w, eliminate its slope from the two products.
        # k is the intercept divided by the slope. The affine factor must
        # stay strictly positive on the entire connected clock segment.
        acceptable = False
        if a+b != c+d:
            k = (c*d-a*b)/(a+b-c-d)
            endpoints = [k+t for t in (a, b, c, d)]
            acceptable = min(endpoints) > 0 or max(endpoints) < 0
            if acceptable:
                scale_squared = 1/((k+a)*(k+b))
                assert scale_squared*(k+c)*(k+d) == 1
                negative_and_positive_slopes.add(1 if endpoints[0] > 0 else -1)
                # In a slightly enlarged diamond both endpoint factors stay
                # positive, while the new endpoint product is strictly below 1.
                first, last = min(a, c), max(b, d)
                extension = min(abs(k+first), abs(k+last)) / 4
                tip_product = scale_squared*(k+first-extension)*(k+last+extension)
                assert 0 < tip_product < 1
                exceptional += 1
        else:
            assert a*b != c*d     # distinct unordered pairs with the same sum
        assert predicted == acceptable, (a, b, c, d)
    assert negative_and_positive_slopes == {-1, 1}
    examples = []
    for b in [Q(j, 40) for j in range(1, 20)]:
        a = -b/(1+b)
        assert Q(-1, 2) < a < 0 < b < Q(1, 2)
        assert (1+a)*(1+b) == 1
        if b in (Q(1, 10), Q(1, 4), Q(2, 5)):
            examples.append([str(a), str(b), str(b-a)])
    target_piece = 2*Q(9, 20)/(1-Q(9, 20)**2)
    assert target_piece == Q(360, 319) > 1
    total = len(arcs)*(len(arcs)-1)//2
    return {"grid_points": list(map(str, times)), "distinct_pairs": total,
            "permitting_nonconstant_scale": exceptional, "forcing_constant_scale": total-exceptional,
            "both_possible_signs_of_slope_seen": True, "nested_examples_a_b_duration": examples,
            "unit_source_diameter_target_interior_length": str(target_piece),
            "source_and_target_duration_on_0_to_1_over_4": ["1/4", "1/5"]}


def candidate_clocks():
    z = list(map(Q, ["2/5","4/5","16/5","32/5"]))
    t = [(x-1)/(x+1) for x in z]
    ds = [b-a for a,b in zip(t, t[1:])]
    assert ds == list(map(Q,["20/63","40/63","160/777"]))
    assert [b/a for a,b in zip(z,z[1:])] == [2,4,2]
    assert Q(40,21)>Q(8,5) and Q(24,11)>Q(8,5)
    marks = [0, 1, 3, 4]
    transformed = [Q(9+5*s, 9-2*s) for s in marks]
    assert transformed == [1,2,8,29]
    assert 2 < transformed[-1]/transformed[-2] < 4
    assert Q(126,25)<Q(21,4) and Q(5,6)!=Q(1,2)
    return {"geometry_source_elapsed": list(map(str,ds)), "geometry_target_elapsed":
            ["20/63","40/63","20/63"], "geometry_other_free_target_elapsed":["1/2","5/6"],
            "measurement_primitive_arguments": list(map(str,transformed)),
            "measurement_other_free_target_elapsed":["1","4/5"]}


AXES = range(4)
SIGN = (-1,1,1,1)
FOUR = list(product(AXES,repeat=4))


def vacuum_frame(electric, magnetic):
    """Return C_abcd in the oriented bivector basis (01,02,03,23,31,12)."""
    pairs = ((0,1),(0,2),(0,3),(2,3),(3,1),(1,2))
    loc = {}
    for i,(a,b) in enumerate(pairs):
        loc[a,b] = (i,1)
        loc[b,a] = (i,-1)
    tensor = {}
    for a,b,c,d in FOUR:
        value = 0
        if a != b and c != d:
            i, left_sign = loc[a,b]
            j, right_sign = loc[c,d]
            if i%3 == j%3:
                if i<3 and j<3:
                    block = electric[i]
                elif i>=3 and j>=3:
                    block = -electric[i%3]
                else:
                    block = magnetic[i%3]
                value = left_sign*right_sign*block
        tensor[a,b,c,d] = value
    return tensor


def column_rank(matrix):
    rows = [list(map(Q,row)) for row in matrix]
    pivot = 0
    for col in AXES:
        target = next((i for i in range(pivot,len(rows)) if rows[i][col]),None)
        if target is None:
            continue
        rows[pivot],rows[target]=rows[target],rows[pivot]
        value=rows[pivot][col]
        rows[pivot]=[x/value for x in rows[pivot]]
        for i in range(pivot+1,len(rows)):
            if rows[i][col]:
                m=rows[i][col]
                rows[i]=[x-m*y for x,y in zip(rows[i],rows[pivot])]
        pivot+=1
    return pivot


def frame_tests():
    out=[]
    for e,b,expected in [((1,-1,0),(0,0,0),(16,0)), ((1,1,-2),(1,1,-2),(0,-2))]:
        C=vacuum_frame(e,b)
        for i,j,k,l in FOUR:
            assert C[i,j,k,l] == C[k,l,i,j] == -C[j,i,k,l]
            assert C[i,j,k,l]+C[i,k,l,j]+C[i,l,j,k] == 0
        assert all(sum(SIGN[a]*C[a,i,a,j] for a in AXES)==0 for i,j in product(AXES,repeat=2))
        K=sum(SIGN[i]*SIGN[j]*SIGN[k]*SIGN[l]*C[i,j,k,l]**2 for i,j,k,l in FOUR)
        det=e[0]*e[1]*e[2]
        assert (K,det)==expected
        nullity=4-column_rank([[C[i,j,k,l] for l in AXES] for i,j,k in product(AXES,repeat=3)])
        assert nullity == 0
        out.append({"E_diagonal":e,"B_diagonal":b,"K":K,"det_E":det,"curvature_nullity":nullity})
    return out


def wave_tensor(a,b,c,d):
    """Original R_abcd for H=x²−y², from the transverse Hessian."""
    def du_wedge(index,i,j):
        return int(i==0 and j==index)-int(i==index and j==0)
    return (-du_wedge(2,a,b)*du_wedge(2,c,d) +
            du_wedge(3,a,b)*du_wedge(3,c,d))


def wave_check():
    # In the original (u,v,x,y) chart, evaluate both covariant derivatives.
    # The vacuum Weyl transformation gives Rbar_abcd = R_abcd / q².
    checks=[]
    for u,x,y,B in [(Q(0),Q(0),Q(0),Q(1)),(Q(1),Q(1,13),Q(-1,17),Q(3,2))]:
        q=B*(1+u)
        h=x*x-y*y
        g=((h,-1,0,0),(-1,0,0,0),(0,0,1,0),(0,0,0,1))
        inv=((0,-1,0,0),(-1,-h,0,0),(0,0,1,0),(0,0,0,1))
        def dg(k,i,j):
            if i==j==0:
                return (0,0,2*x,-2*y)[k]
            return 0
        def connection(transformed,a,i,j):
            base=sum(Q(inv[a][k],2)*(dg(i,k,j)+dg(j,k,i)-dg(k,i,j)) for k in AXES)
            if transformed:
                base-=(B/q)*(int(a==i)*int(j==0)+int(a==j)*int(i==0)-g[i][j]*inv[a][0])
            return base
        component_counts=[]
        for transformed in (False,True):
            gamma={(a,i,j):connection(transformed,a,i,j) for a,i,j in product(AXES,repeat=3)}
            curvature={inds:wave_tensor(*inds)/(q*q if transformed else Q(1)) for inds in FOUR}
            assert all(sum(inv[a][b]*curvature[a,i,b,j] for a,b in product(AXES,repeat=2))==0
                       for i,j in product(AXES,repeat=2))
            nonzero=0
            for m in AXES:
                for indices in FOUR:
                    value=(-2*B/q*curvature[indices] if transformed and m==0 else 0)
                    for slot,i in enumerate(indices):
                        for k in AXES:
                            subst=indices[:slot]+(k,)+indices[slot+1:]
                            value-=gamma[k,m,i]*curvature[subst]
                    if m==0 and indices==(0,2,0,2):
                        assert value == (-4*B/q**3 if transformed else 0)
                    nonzero+=bool(value)
            component_counts.append(nonzero)
        assert component_counts == [0,8]
        checks.append({"u_x_y_B":list(map(str,(u,x,y,B))),"nonzero_components_nabla_R":component_counts,
                       "transformed_u_uxux":str(-4*B/q**3)})
    eps=Q(1,64)
    for s in [Q(0),Q(1,3),Q(1),Q(2)]:
        x=eps*s*s
        v=(s+eps*eps*(4*s**3/3+s**5/5))/2
        dv=(1+eps*eps*(4*s*s+s**4))/2
        assert x*x-2*dv+(2*eps*s)**2 == -1
        assert abs(x)<Q(1,8) and abs(v)<2
        if s<=1:
            assert eps*(2-s*s) != 0
    return checks


def accelerated_flat():
    for rho in [Q(3,4),Q(1),Q(4,3)]:  # rho=exp(s/2)
        t,X=rho-1/rho,rho+1/rho
        assert X**2-t**2==4
        assert (-(X/2)**2+(t/2)**2)==-1
        assert (-(t/4)**2+(X/4)**2)==Q(1,4)
        assert (t/2,X/2)==(2*(t/4),2*(X/4))
        assert abs(t)+abs(X-2)<1
    T=Q(19,20)
    bound=2*T+T**3/6
    assert bound==Q(98059,48000)>2
    assert 4*Q(1,3)-(-4*Q(1,3))==Q(8,3)
    return {"equal_accelerometer_magnitude":"1/2","axis_segment_strict_lower_bound":str(bound),
            "source_diameter":"2","inverted_tip_diameter":"8/3"}


if __name__=="__main__":
    print(json.dumps({"two_arc_survey":schedule_survey(),"frozen_witnesses":candidate_clocks(),
                      "algebraic_curvature":frame_tests(),"plane_wave_original_chart":wave_check(),
                      "flat_accelerated":accelerated_flat()},sort_keys=True,indent=2))
