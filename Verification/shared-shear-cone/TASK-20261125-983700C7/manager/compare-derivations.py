"""Compare the independently committed incremental-traction and energy-curvature programs."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from hashlib import sha256
import importlib.util
import json

ROOT = Path(__file__).resolve().parents[4]
WORK = ROOT / "Tasks/Task-implement-the-shared-shear-cone-study-2026-11-25--983700C7/artifacts/orchestration/work"
IDENTITY = tuple(tuple(F(i == j) for j in range(3)) for i in range(3))


def read_module(name, relative_path, expected_hash):
    path = WORK / relative_path
    assert sha256(path.read_bytes()).hexdigest() == expected_hash, path
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def apply(matrix, vector):
    return tuple(sum(a * b for a, b in zip(row, vector)) for row in matrix)


def multiply(left, right):
    return tuple(tuple(sum(a * b for a, b in zip(row, col)) for col in zip(*right))
                 for row in left)


def scale(factor, matrix):
    return tuple(tuple(factor * v for v in row) for row in matrix)


def run():
    stress = read_module("shared_cone_stress", "stress/stress_check.py",
                         "e00e6c9ba16d5080078eb6ab1f3bd58b04a90f960bb0fa83ba5da73dcb500b85")
    energy = read_module("shared_cone_energy", "energy/energy_check.py",
                         "f6d2d80489bd9b9036eeff8c32c4510ef2ef29149ccacf968927641054f7f9af")
    e, h = F(1, 256), F(1, 8192)
    c, s = (1-h*h)/(1+h*h), 2*h/(1+h*h)
    states = {
        "rest": IDENTITY,
        "extension": ((1+e, 0, 0), (0, 1, 0), (0, 0, 1)),
        "compression": ((1-e, 0, 0), (0, 1, 0), (0, 0, 1)),
        "simple shear": ((1, e, 0), (0, 1, 0), (0, 0, 1)),
        "unequal stretches": ((1+e, 0, 0), (0, 1-e, 0), (0, 0, 1)),
        "three-dimensional nonsymmetric": ((1+h, h, -h), (-h, 1, 2*h), (h, -h, 1-h)),
        "proper rotation": ((c, -s, 0), (s, c, 0), (0, 0, 1)),
    }
    directions = [(1,0,0),(0,1,0),(0,0,1),(F(3,5),F(4,5),0),
                  (F(2,3),F(-1,3),F(2,3)),(2,-3,5)]
    parameters = [(F(1),F(1)),(F(1,3),F(1)),(F(3,2),F(2,3))]
    laws = [("add",F(0),F(0)), ("old",F(1),F(0)),
            ("mixture",F(1,1024),F(0)),("add",F(0),F(1))]
    material_count = current_count = projector_count = domain_count = 0
    max_domain_ratio = F(0)
    for (bulk,mu),(name,gradient) in product(parameters,states.items()):
        determinant = energy.det(energy.matrix(gradient))
        a = bulk+mu/3
        delta = min(mu,a)/4
        assert determinant>0 and mu/determinant**2+bulk-2*mu/3 > a/2
        for eta,zeta in [(0,0),(1,0),(0,1)]:
            ratio = stress.domain_residual_squared(gradient,bulk,mu,eta,zeta)/delta**2
            assert ratio<1,(name,bulk,mu,ratio)
            max_domain_ratio = max(max_domain_ratio,ratio)
        domain_count += 1
        transpose = tuple(zip(*gradient))
        for k,(law,eta,zeta) in product(directions,laws):
            qr = energy.acoustic(gradient,k,bulk,mu,law,eta,zeta)
            assert qr == stress.material_symbol(gradient,k,bulk,mu,eta,zeta)
            material_count += 1
            pulled = apply(transpose,k)
            qe = scale(1/determinant,energy.acoustic(gradient,pulled,bulk,mu,law,eta,zeta))
            assert qe == stress.spatial_symbol(gradient,k,bulk,mu,eta,zeta)
            current_count += 1
            if law == "add":
                k_norm_squared = sum(v*v for v in k)
                projection = tuple(tuple(IDENTITY[i][j]-F(k[i]*k[j])/k_norm_squared
                                         for j in range(3)) for i in range(3))
                transverse_stiffness = mu*sum(v*v for v in pulled)/determinant
                assert multiply(qe,projection) == scale(transverse_stiffness,projection)
                projector_count += 1
    return {"states":list(states),"positive_parameter_pairs":[[str(k),str(m)] for k,m in parameters],
            "nonzero_covectors":len(directions),"constitutive_cases":len(laws),
            "admitted_parameter_state_pairs":domain_count,
            "largest_squared_domain_residual_over_threshold":str(max_domain_ratio),
            "material_matrix_comparisons":material_count,"current_matrix_comparisons":current_count,
            "entries_per_matrix":9,"full_projector_checks":projector_count,"result":"passed",
            "extent":"Exact finite rational controls. The arbitrary-normal and open-neighborhood results require the analytic arguments."}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
