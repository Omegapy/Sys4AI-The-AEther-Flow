"""Replay the paper's calculations from any working directory."""
import argparse
from decimal import Decimal
from fractions import Fraction as F
import hashlib
import json
from math import isclose
from pathlib import Path
import subprocess
import sys
import tempfile


HERE = Path(__file__).resolve().parent
CHECKS = HERE / "arithmetic/replays.json"


def checked_path(name, expected_hash):
    path = (HERE / name).resolve()
    if not path.is_relative_to(HERE) or hashlib.sha256(path.read_bytes()).hexdigest() != expected_hash:
        raise ValueError(f"Calculation dependency differs from the recorded file: {name}")
    return path


def agree(actual, expected, binary_rk=False):
    if isinstance(expected, dict):
        return (isinstance(actual, dict) and actual.keys() == expected.keys()
                and all(agree(actual[k], v, binary_rk or k == "proper_time_rk4_examples")
                        for k, v in expected.items()))
    if isinstance(expected, list):
        return (isinstance(actual, list) and len(actual) == len(expected)
                and all(agree(a, b, binary_rk) for a, b in zip(actual, expected)))
    if binary_rk and isinstance(expected, float):
        # Subtraction and division amplify binary64 noise in the reported residuals.
        return isinstance(actual, (int, float)) and isclose(actual, expected, rel_tol=5e-8, abs_tol=2e-9)
    return type(actual) == type(expected) and actual == expected


def physical_checks():
    """Check curl, divergence, matrix and energy independently of the release outputs."""
    def dot(x, y):
        return sum(a*b for a,b in zip(x,y))
    def cross(x, y):
        return tuple(x[(i+1)%3]*y[(i+2)%3]-x[(i+2)%3]*y[(i+1)%3] for i in range(3))
    def determinant(w, p, q, alpha):
        return (w*w-p*p-q*q)*((w*w-q*q)*(alpha*w*w-p*p)-(p*q)**2)
    alpha = F(31,15)
    k, e, b = (31,0,44), (44,0,-15), (0,49,0)
    displacement = (e[0],e[1],alpha*e[2])
    def satisfies(w, dielectric):
        d = (e[0],e[1],dielectric*e[2])
        return (cross(k,e) == tuple(w*x for x in b)
                and cross(k,b) == tuple(-w*x for x in d)
                and dot(k,b) == dot(k,d) == 0)
    assert satisfies(49,alpha) and not satisfies(48,alpha) and not satisfies(49,1)
    assert determinant(49,k[0],k[2],alpha) == 0 and dot(k,k) == 2897
    energy = (dot(e,displacement)+dot(b,b))/2
    off_shell = [determinant(2,1,3,alpha),determinant(2,2,1,alpha)]
    assert energy == 2401 and off_shell == [272,-F(44,5)]
    return {"oblique_energy":int(energy),"off_shell":list(map(str,off_shell)),
            "incorrect_frequency_rejected":True,"incorrect_material_rejected":True}


def finite_checks(outputs):
    bounds = outputs["reviewed-bound"]["independent_bound"]
    low, high = map(F, outputs["affine-arrivals"]["D1"])
    assert F(-21,50) < low <= high < F(-39,100)
    error = F(bounds["exact_upper_error_factor"])
    assert error < 14
    gap = F(1,100)
    assert F(1,4) < -high-14*gap and -low+14*gap < F(14,25)
    delay = tuple(map(Decimal,outputs["volume-time"]["emission_from_scalar_offset"]["1/100"]["Delta"]))
    assert (Decimal("0.433531624623971144892"),Decimal("0.433531624623971144895")) == delay
    return {"interval":"0 < epsilon <= 1/100","analytic_error_factor":str(error),
            "deficit_per_gap":["1/4","14/25"],"endpoint":list(map(str,delay))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--symbolic",action="store_true",help="Include the eight SymPy 1.14.0 programs.")
    args = parser.parse_args()
    if args.symbolic:
        import sympy
        if sympy.__version__ != "1.14.0":
            parser.error("The symbolic replay requires SymPy 1.14.0.")
    outputs = {}
    with tempfile.TemporaryDirectory(prefix="polarized-front-arithmetic-") as working:
        for row in json.loads(CHECKS.read_bytes())["calculations"]:
            if row["environment"]=="sympy" and not args.symbolic:
                continue
            name=row["id"]
            program=checked_path(row["program"],row["program_sha256"])
            expected=json.loads(checked_path(row["expected"],row["expected_sha256"]).read_bytes())
            run=subprocess.run([sys.executable,"-I","-B",str(program)],cwd=working,
                               capture_output=True,text=True,timeout=300,check=True)
            actual=json.loads(run.stdout)
            if not agree(actual,expected):
                raise ValueError(f"Replayed calculation differs from the recorded result: {name}")
            outputs[name]=actual
    assert not agree({"value":[1,2]},{"value":[1,3]})
    assert not agree({"proper_time_rk4_examples":[0.45]},{"proper_time_rk4_examples":[0.44]})
    print(json.dumps({"status":"passed","matched":list(outputs),
                      "physical":physical_checks(),"finite":finite_checks(outputs)},indent=2))


if __name__ == "__main__":
    main()
