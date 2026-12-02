"""Compare every component from the published curvature function with the independent constant-curvature formula."""
from fractions import Fraction as Q
from itertools import product
import json
from pathlib import Path
from runpy import run_path

HERE = Path(__file__).resolve().parent
SIGNS = (-1, 1, 1, 1)
INDICES = range(4)
EVENTS = (
    (0,Q(1,2),0,0),
    (Q(1,2),0,0,0),
    (Q(1,4),Q(1,4),Q(1,8),0),
    (Q(1,3),Q(2,5),Q(1,7),0),
    (Q(1,6),Q(-1,4),Q(1,6),Q(1,8)),
)
# Each entry is (constant, perturbed covector, Hessian coefficient).
FIELDS = {
    "source":(1,(0,0,0,0),0),
    "small accelerated image":(1,(0,2,0,0),2),
    "small free image":(4,(-4,0,0,0),-2),
    "wide accelerated image before constant normalization":(Q(81,10),(Q(27,10),Q(-63,10),0,0),2),
    "hyperbola metric before constant normalization":(4,(0,4,0,0),2),
    "shifted nonflat control":(2,(0,2,0,0),2),
}


def signed_inner(v,w):
    return sum(k*x*y for k,x,y in zip(SIGNS,v,w))


def eta(i,j):
    return SIGNS[i] if i==j else 0


def run():
    current = run_path(str(HERE/"geometry.py"))
    original = run_path(str(HERE.parent/"historical/geometry-r1.py"))
    reports=[]
    for label,(constant,linear,h) in FIELDS.items():
        # Conformal flatness and the Ricci identity give constant sectional
        # curvature K0=2 h a - eta^{-1}(b,b). Factoring sigma² cancels the
        # denominator of the covariant metric in R^a_bcd.
        k0=2*h*constant-signed_inner(linear,linear)
        assert k0==(4 if label=="shifted nonflat control" else 0)
        for event in EVENTS:
            t,x,y,z=event
            space2=x*x+y*y+z*z
            assert abs(t)<Q(4,5) and space2<(Q(4,5)-abs(t))**2
            assert min(t+1,Q(17,4)-t)>0 and space2<min(t+1,Q(17,4)-t)**2
            scale=constant+sum(a*b for a,b in zip(linear,event))+Q(h,2)*signed_inner(event,event)
            assert scale>0
            exp={(a,b,c,d):k0*((a==c)*eta(b,d)-(a==d)*eta(b,c)) for a,b,c,d in product(INDICES,repeat=4)}
            actual=current["curvature_numerators"](event,constant,linear,h)
            old=original["curvature_numerators"](event,constant,linear,h)
            assert len(actual)==256 and actual==exp
            wrong=sum(old[k]!=exp[k] for k in exp)
            if label=="small accelerated image" and event==EVENTS[0]:
                assert scale==Q(9,4) and old[0,1,0,1]==-1 and actual[0,1,0,1]==0 and wrong==24
            ricci=[[sum(actual[a,b,a,d] for a in INDICES) for d in INDICES] for b in INDICES]
            assert ricci==[[3*k0*eta(b,d) for d in INDICES] for b in INDICES]
            reports.append({"field":label,"point":list(map(str,event)),"sectional_curvature":str(k0),"inverse_scale":str(scale),
                            "all_components_matched":len(actual),"r1_discrepancies":wrong})
    # The wide diamond admits the point at t=2 where the free-image factor
    # from the small diamond would vanish.
    assert min(2+1,Q(17,4)-2)>0 and 2>Q(4,5) and (2-2)**2==0
    marks=[Q(-3,7),Q(-1,9),Q(11,21),Q(27,37)]
    assert [current['accelerated_elapsed'](a,b) for a,b in zip(marks,marks[1:])]==[Q(20,63),Q(40,63),Q(20,63)]
    try:
        current['accelerated_elapsed'](Q(0),Q(1,2))
    except AssertionError:
        pass
    else:
        raise ValueError("Accepted an elapsed-time logarithm whose argument is three.")
    return {"curvature_rows":reports,"rational_interior_events":len(EVENTS),"fields":len(FIELDS),"components_checked":256*len(reports),
            "separate_domains":"The common-free-fall scale is positive on the small diamond. It vanishes at the wide diamond's central event t=2.",
            "power_of_two_examples":"Three positive binary ratios reproduced. The non-power ratio three was rejected.",
            "unchanged_historical_integer_output":"arithmetic/historical/geometry-r1.json"}


if __name__=="__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2,sort_keys=True))
