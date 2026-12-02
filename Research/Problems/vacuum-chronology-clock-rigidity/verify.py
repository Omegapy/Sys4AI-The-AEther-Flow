"""Verify the edition's integrity or reproduce its numerical and symbolic controls."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile


HERE = Path(__file__).resolve().parent


def checked(name, sha):
    path = (HERE / name).resolve()
    if not path.is_relative_to(HERE) or not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != sha:
        raise ValueError(f"Changed or missing package input: {name}")
    return path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--preflight", action="store_true", help="Verify the byte count and digest of every other package file.")
    parser.add_argument("--symbolic", action="store_true", help="Also run the three supplementary SymPy calculations.")
    args = parser.parse_args()
    if sys.version_info < (3, 9) or not __debug__:
        parser.error("Use Python 3.9 or later with assertions enabled.")
    if args.preflight:
        inventory = json.loads((HERE / "files.json").read_bytes())["files"]
        for item in inventory:
            if checked(item["relative_path"],item["sha256"]).stat().st_size != item["bytes"]:
                raise ValueError("Wrong file size: " + item["relative_path"])
        print(json.dumps({"verified_artifacts":len(inventory),"status":"verified"},indent=2))
        return
    replays = json.loads((HERE / "arithmetic/replays.json").read_bytes())
    if args.symbolic:
        try:
            import sympy
        except ImportError:
            parser.error("The optional symbolic calculations require SymPy. The default uses the standard library.")
    observed = {}
    with tempfile.TemporaryDirectory() as scratch:
        for run in replays["calculations"]:
            if run["group"] == "sympy" and not args.symbolic:
                continue
            program = checked(run["program"],run["program_sha256"])
            expected = checked(run["expected"],run["stdout_sha256"])
            actual = subprocess.run([sys.executable,"-I","-B",str(program)],cwd=scratch,check=True,capture_output=True,timeout=120)
            if actual.stdout != expected.read_bytes() or actual.stderr:
                raise ValueError("The program output differs from the retained observation: " + run["id"])
            observed[run["id"]] = json.loads(actual.stdout)
    print(json.dumps({
        "programs_verified":list(observed), "output_comparison":"exact bytes for every executed program",
        "represented_comparison":"Smooth connected time-oriented, four-dimensional Lorentzian spacetimes, both past and future distinguishing, Ricci-flat with zero cosmological constant. A specified whole-domain chronology bijection identifies the full future timelike path and its ordered marks; ideal positive elapsed times use common units.",
        "source_geodesic":observed["geometry"]["accelerated_image"],"two_geodesics":observed["geometry"]["freely_falling_image"],
        "common_free_fall_finite_list_example":observed["finite-list-kasner"]["schedules"]["three_nested_records"],
        "curved_arbitrary_timelike_path":replays["corrected_curved_class"],
        "curved_nested_matches":{k:observed["curved-overlap"][k] for k in ["outer","inner","single_common_unit_point"]},
        "one_minkowski_metric":observed["measurement"]["radar"],
        "changed_synchronization_preparation":observed["geometry"]["synchronization"],
        "flat_accelerated_clock":observed["schedule-curvature"]["flat_accelerated"],
        "kasner":observed["finite-list-kasner"]["model"],"signed_norm":observed["finite-list-kasner"]["branches"]["temporal_sign_control"],
        "rational_component_checks":observed["rational-curvature"]["components_checked"],
        "complete_outputs":"arithmetic/expected and arithmetic/replays.json",
    },ensure_ascii=False,indent=2,sort_keys=True))


if __name__=="__main__":
    main()
