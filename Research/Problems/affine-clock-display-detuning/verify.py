"""Reproduce the material-clock calculations with Python's standard library."""
import argparse
from fractions import Fraction
import hashlib
import json
from math import isclose
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent


def authenticated(name, sha256):
    location = (HERE / name).resolve()
    if not location.is_relative_to(HERE) or hashlib.sha256(location.read_bytes()).hexdigest() != sha256:
        raise ValueError(f"Changed or missing package input: {name}")
    return location


def same_observation(actual, expected):
    if isinstance(expected, dict):
        return (isinstance(actual, dict) and actual.keys() == expected.keys()
                and all(same_observation(actual[key], value) for key, value in expected.items()))
    if isinstance(expected, list):
        return (isinstance(actual, list) and len(actual) == len(expected)
                and all(same_observation(a, b) for a, b in zip(actual, expected)))
    if type(expected) is float:
        return type(actual) in (float, int) and isclose(actual, expected, rel_tol=2e-9, abs_tol=2e-11)
    return type(actual) is type(expected) and actual == expected


def model_example():
    """Check the analytic positive-energy example without assuming a count."""
    from math import pi, sin, cos
    examples = []
    for ratio in (2 + Fraction(1, 512), 2 - Fraction(1, 512)):
        alpha = 1 / (2 * ratio)
        theta = 2*pi
        mark = -sin(theta * float(ratio)) / (4 * float(ratio))
        velocity = (3 - cos(float(ratio) * theta)) / 4
        assert Fraction(3,20) < alpha < Fraction(7,20)
        assert abs(mark) < 1/256 and velocity >= 0.5
        assert 0 < alpha < 1 < 125 and Fraction(1,2)*(1+Fraction(1,4)) == Fraction(5,8)
        examples.append({"delta":str(ratio-2),"arming_cycles":str(alpha),"crossing_in_cycles":1,"positive_velocity":True})
    return examples


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--extended", action="store_true", help="Also run the original solver, reviewer and Director controls.")
    parser.add_argument("--preflight", action="store_true", help="Verify every frozen package file without running calculations.")
    args = parser.parse_args()
    if sys.version_info < (3, 11):
        parser.error("Use Python 3.11 or later.")
    if not __debug__:
        parser.error("Run with assertions enabled.")
    if args.preflight:
        manifest = json.loads((HERE / "files.json").read_bytes())
        names = set()
        for item in manifest["files"]:
            name = item["relative_path"]
            if name in names:
                raise ValueError("Duplicate inventory path: " + name)
            names.add(name)
            file = authenticated(name, item["sha256"])
            if file.stat().st_size != item["bytes"]:
                raise ValueError("Changed byte count: " + name)
        print(json.dumps({"status":"passed","verified_artifacts":len(names),"algorithm":"SHA-256",
                          "self_binding":"The separate edition descriptor pins the digest of files.json."}, indent=2))
        return
    checks = json.loads((HERE / "arithmetic/replays.json").read_bytes())["calculations"]
    results = {}
    with tempfile.TemporaryDirectory(prefix="clock-counts-") as empty:
        for item in checks:
            if item["group"] == "extended" and not args.extended:
                continue
            script = authenticated(item["program"], item["program_sha256"])
            reference = authenticated(item["expected"], item["expected_sha256"])
            run = subprocess.run([sys.executable, "-I", "-B", str(script)], cwd=empty, capture_output=True,
                                 check=True, text=True, timeout=300)
            actual = json.loads(run.stdout)
            if not same_observation(actual, json.loads(reference.read_bytes())):
                raise ValueError("Computation differs from the recorded output: " + item["id"])
            results[item["id"]] = actual
    bounds = results["timing"]["uniform_stop_tests_relative_proper_time"]
    count_pairs = {}
    for tolerance, row in bounds.items():
        assert row["minimal"]["upward_count"] == 128
        counts = [row["scalar_A"]["upward_count"], row["scalar_B"]["upward_count"]]
        assert counts == [125,131] and all(Fraction(result["gap_cycles_at_least"]) > 0 for result in row.values())
        count_pairs[tolerance] = {"minimal":[128,128],"scalar_dependent":counts}
    example = results["timing"]["counterexample_to_extended_singleton"]
    assert example["modified_ordered_counts"] == [126,130] and example["minimal_ordered_counts"] == [128,128]
    print(json.dumps({"status":"passed","matched_programs":list(results),"uniform_counts":count_pairs,
                      "larger_stop_example":example["modified_ordered_counts"],"physical_examples":model_example(),
                      "scope":"The grid integrations are numerical checks. The analytic inequalities cover the entire tolerance box."},
                     indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
