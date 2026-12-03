"""Exact Einstein data on the two algebraic sheets of the incremental source."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
import json


def geometry(metric, sectional):
    """Build R_abcd from diagonal bivector data, then raise the first index."""
    R = {}
    for (i,j), value in sectional.items():
        for a,b,sgn in [(i,j,1),(j,i,-1)]:
            for c,d,sgn2 in [(i,j,1),(j,i,-1)]:
                R[a,b,c,d] = value*sgn*sgn2
    def mixed(a,b,c,d):
        return R.get((a,b,c,d),F(0))/metric[a]
    ric = [[sum(mixed(a,b,a,d) for a in range(4)) for d in range(4)] for b in range(4)]
    return mixed,ric


def dimension_of_compatible_forms(R):
    variables = list(combinations_with_replacement(range(4),2))
    rows = []
    for c,d in combinations(range(4),2):
        for a,b in variables:
            row = [F(0)]*len(variables)
            for e in range(4):
                row[variables.index(tuple(sorted((a,e))))] += R(e,b,c,d)
                row[variables.index(tuple(sorted((b,e))))] += R(e,a,c,d)
            rows.append(row)
    pivot = 0
    for col in range(len(variables)):
        r = next((i for i in range(pivot,len(rows)) if rows[i][col]),None)
        if r is None:
            continue
        rows[pivot],rows[r] = rows[r],rows[pivot]
        lead = rows[pivot][col]
        rows[pivot] = [n/lead for n in rows[pivot]]
        for j in range(pivot+1,len(rows)):
            q = rows[j][col]
            if q:
                rows[j] = [x-q*y for x,y in zip(rows[j],rows[pivot])]
        pivot += 1
    return len(variables)-pivot


def valid_metric(R, diagonal):
    return all(diagonal[a]*R(a,b,c,d)+diagonal[b]*R(b,a,c,d)==0
               for a,b,c,d in product(range(4),repeat=4))


def solution(lapse2, longitudinal_scale, transverse_scale2):
    lengths = [longitudinal_scale**2,transverse_scale2,transverse_scale2]
    metric = [-lapse2,*lengths]
    spatial_volume = longitudinal_scale*transverse_scale2
    density = 2/spatial_volume  # J^0=1, mu=2 in both charts
    B2 = F(2,3)/transverse_scale2**2
    scalar_rate2 = 1/lapse2   # same coordinate gradient, dphi/ds = 1
    energy = density+B2/2+scalar_rate2/2
    pressure = [(-B2+scalar_rate2)/2,(B2+scalar_rate2)/2,(B2+scalar_rate2)/2]
    H2 = energy/3
    Hdot = [-3*H2+P+(energy-sum(pressure))/2 for P in pressure]
    components = {(0,i+1):-lapse2*lengths[i]*(Hdot[i]+H2) for i in range(3)}
    for i,j in combinations(range(3),2):
        components[i+1,j+1]=lengths[i]*lengths[j]*H2
    R, ric = geometry(metric,components)
    K = [[v-(1 if i==j==0 else 0) for j,v in enumerate(row)] for i,row in enumerate(ric)]
    expected = [F(4,3),F(2,3),F(4,3),F(4,3)]
    assert K == [[k if i==j else 0 for j in range(4)] for i,k in enumerate(expected)]
    assert all(ric[i][i]>0 for i in range(4))
    scalar = sum(ric[i][i]/metric[i] for i in range(4))
    assert scalar==density-scalar_rate2
    assert valid_metric(R,metric) and dimension_of_compatible_forms(R)==1
    return R,metric,{"proper_density":str(density),"proper_magnetic_field_squared":str(B2),
                     "dimensionless_bias":str(B2/density),"initial_expansion_squared":str(H2),
                     "Ricci_scalar":str(scalar),"Ricci_components":list(map(str,[ric[i][i] for i in range(4)])),
                     "mixed_tidal_R1_212":str(R(1,2,1,2)),
                     "coordinate_axial_light_speed_squared":str(lapse2/lengths[0]),
                     "compatible_symmetric_forms_dimension":1}


if __name__ == "__main__":
    low,g,out1=solution(F(1),F(1),F(1))
    high,h,out2=solution(F(5,8),F(5,4),F(5,8))
    assert not valid_metric(low,h) and not valid_metric(high,g)
    assert out1["dimensionless_bias"]=="1/3" and out2["dimensionless_bias"]=="2/3"
    assert F(out1["mixed_tidal_R1_212"])-F(out2["mixed_tidal_R1_212"])==F(1,15)
    assert out1["Ricci_scalar"]=="1" and out2["Ricci_scalar"]=="24/25"
    product_R,ric=geometry(g,{(0,1):F(-1),(2,3):F(1)})
    assert dimension_of_compatible_forms(product_R)==2
    assert valid_metric(product_R,g) and valid_metric(product_R,[F(-2),F(2),F(3),F(3)])
    assert [ric[i][i] for i in range(4)]==[F(-1),F(1),F(1),F(1)]
    print(json.dumps({"lower":out1,"upper_metric_dual_chart":out2,
                      "nondefinite_Ricci_product_control":{"Ricci_rank":4,"compatible_forms":2}},
                     sort_keys=True,indent=2))

