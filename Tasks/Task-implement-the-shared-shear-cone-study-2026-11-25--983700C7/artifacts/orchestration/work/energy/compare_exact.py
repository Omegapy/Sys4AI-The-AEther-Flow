"""Replay the energy assessor's first comparison of the two frozen calculators."""
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import hashlib
import importlib.util
import json
import sys

STRESS_SHA = "e00e6c9ba16d5080078eb6ab1f3bd58b04a90f960bb0fa83ba5da73dcb500b85"
ENERGY_SHA = "f6d2d80489bd9b9036eeff8c32c4510ef2ef29149ccacf968927641054f7f9af"


def exact_module(path, name, expected):
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != expected:
        raise ValueError(f"Unexpected {name} version at {path}")
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def compare(stress_file, energy_file):
    s = exact_module(stress_file, "frozen_nominal", STRESS_SHA)
    e = exact_module(energy_file, "frozen_energy", ENERGY_SHA)
    d = Q(1,256)
    states = (e.I, s.diagonal(1+d,1,1), s.diagonal(1-d,1,1),
              e.plus(e.I,e.scale(d,e.outer(e.E1,e.E2))), s.diagonal(1+d,1-d,1),
              e.plus(e.I,e.scale(d/4,((1,2,-1),(0,1,1),(-1,0,-1)))))
    settings = ((Q(1,12),Q(1)),(Q(2,3),Q(1)),(Q(1),Q(1)),(Q(11),Q(3)))
    laws = (("add",Q(0),Q(0)),("old",Q(1),Q(0)),
            ("mixture",Q(1,1024),Q(0)),("mixture",Q(1,3),Q(0)),
            ("add",Q(0),Q(1)))
    units = [e.outer(p,q) for p in e.I for q in e.I]
    xis = list(e.I) + [tuple(a+b for a,b in zip(x,y)) for x,y in combinations(e.I,2)]
    normals = ((Q(3,5),Q(4,5),0), (Q(2,3),Q(-2,3),Q(1,3)))
    nhess = nsymbol = nspatial = 0
    defects = []
    for bulk,mu in settings:
        delta = min(mu,bulk+mu/3)/4
        for f in states:
            j = e.det(f)
            assert e.volume_derivatives(j,bulk,mu,Q(0))[1] > (bulk+mu/3)/2
            for law,eta,z in laws:
                def energy_curvature(h):
                    return e.curvature(f,h,bulk,mu,law,eta,z)
                energy_hessian = e.polarize(units,energy_curvature)
                stress_hessian = tuple(
                    tuple(e.frobenius(h1,s.nominal_tangent(f,h2,bulk,mu,eta,z))
                          for h2 in units) for h1 in units)
                assert energy_hessian == stress_hessian
                nhess += 1
                # Compare the exact Frobenius certificate using both routes.
                rest = tuple(tuple(mu*e.frobenius(u,v)+(bulk+mu/3)*e.trace(u)*e.trace(v)
                                   for v in units) for u in units)
                adjusted=e.polarize(units,lambda h:e.curvature(f,h,bulk,mu,law,eta,z,
                                                              augmented=True))
                defect=sum((x-y)**2 for a,b in zip(adjusted,rest) for x,y in zip(a,b))
                assert defect==s.domain_residual_squared(f,bulk,mu,eta,z)<delta**2
                if bulk==mu==1 and f in states[:5] and (eta,z) in ((0,0),(1,0),(0,1)):
                    defects.append(defect)
                for xi in xis:
                    assert e.acoustic(f,xi,bulk,mu,law,eta,z)==s.material_symbol(f,xi,bulk,mu,eta,z)
                    nsymbol += 1
                for normal in normals:
                    assert e.dot(normal,normal)==1
                    xi=e.mv(e.transpose(f),normal)
                    qr=e.acoustic(f,xi,bulk,mu,law,eta,z)
                    qe=s.spatial_symbol(f,normal,bulk,mu,eta,z)
                    assert e.scale(1/j,qr)==qe
                    rho=Q(7,3)
                    assert e.scale(j/rho,qe)==e.scale(1/rho,qr)
                    if law=="add":
                        pt=e.plus(e.I,e.scale(-1,e.outer(normal,normal)))
                        qt=mu*e.dot(xi,xi)/j
                        assert e.mul(qe,pt)==e.scale(qt,pt)
                    nspatial += 1
    expected=Q(72352169,38654705664)
    assert len(defects)==15 and max(defects)==expected
    split=[]
    for f in states[1:3]:
        q=e.acoustic(f,e.E2,1,1,"mixture",Q(1,1024))
        split.append(q[0][0]-q[2][2])
    assert tuple(split)==(Q(513,67108864),Q(-511,67108864))
    qa=e.acoustic(states[1],e.E2,1,1)
    qz=e.acoustic(states[1],e.E2,1,1,zeta=1)
    assert e.plus(qz,e.scale(-1,qa))==e.scale(Q(198147,1073741824),e.outer(e.E2,e.E2))
    n=normals[0]
    xi=e.mv(e.transpose(states[3]),n)
    assert e.dot(xi,xi)==Q(1644553,1638400)
    assert e.dot((Q(1,8),Q(-1,7),Q(1,9)),n)==Q(-11,280)
    assert e.volume_derivatives(Q(2),Q(1,3),Q(1),Q(0))[1]==Q(-1,12)
    assert e.acoustic(s.diagonal(Q(1,2),Q(1,2),Q(1,2)),e.E2,1,1,"old")[0][0]==Q(-7,8)
    return {"status":"passed", "full_9_by_9_energy_stress_tangents":nhess,
            "exact_tangent_entries":81*nhess, "material_3_by_3_symbols":nsymbol,
            "current_3_by_3_symbols_and_density_conversions":nspatial,
            "admitted_parameter_state_pairs":len(states)*len(settings),
            "candidate_max_squared_frobenius_defect":str(expected),
            "candidate_extension_and_compression_splits":[str(x) for x in split],
            "candidate_longitudinal_shift":"198147/1073741824"}


if __name__=="__main__":
    if len(sys.argv)==3:
        stress,energy=map(Path,sys.argv[1:])
    else:
        mine=Path(__file__).resolve().parent
        stress,energy=mine.parent/"stress"/"stress_check.py",mine/"energy_check.py"
    print(json.dumps(compare(stress,energy),indent=2,sort_keys=True))
