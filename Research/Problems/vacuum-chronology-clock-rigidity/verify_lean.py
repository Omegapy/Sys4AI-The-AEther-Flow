"""Rebuild the accepted finite theorem and optionally check its archived qualified record."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys


HERE = Path(__file__).resolve().parent
MODULE = Path("AEtherFlow/GRBenchmark/VacuumClockRigidity.lean")


def digest(path):
    with path.open("rb") as source:
        return hashlib.file_digest(source, "sha256").hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", type=Path, default=None,
                        help="Checkout containing the prepared pinned Lean and Mathlib tools.")
    parser.add_argument("--records", action="store_true",
                        help="Also open the full qualified evidence graph in the matching project checkout.")
    args = parser.parse_args()
    if args.project_root is None:
        candidate = next((parent for parent in HERE.parents if (parent/"project.json").is_file()), HERE)
        study = candidate / "Research/Problems/vacuum-chronology-clock-rigidity"
        if HERE != study:
            parser.error("This is a detached paper directory. Supply --project-root /path/to/prepared/checkout.")
        root = candidate
    else:
        root = args.project_root.expanduser().resolve()
    profile = root / "control_records/physics/native-profiles/independent-review-B4465D05-v1.json"
    if not profile.is_file():
        parser.error("The selected checkout lacks the Lean profile. Supply --project-root /path/to/prepared/checkout.")
    provenance = json.loads((HERE / "lean/evidence.json").read_bytes())
    proof = HERE / "lean" / MODULE
    driver = HERE / "lean/verify_source.py"
    if digest(proof) != provenance["source_sha256"] or digest(driver) != provenance["portable_driver_sha256"]:
        raise ValueError("The local proof or its fixed replay driver differs from its recorded version.")
    run = subprocess.run([sys.executable, "-I", "-B", str(driver), "--project-root", str(root),
                          "--source", str(proof)], check=True, capture_output=True, text=True, timeout=300)
    result = json.loads(run.stdout)
    if result["source_sha256"] != provenance["source_sha256"] or result["fresh_kernel"] != "passed":
        raise ValueError("The replay did not return the expected proof")
    if args.records:
        sys.path.insert(0, str(root / "tools/physics"))
        import formal_check
        import records_v2
        reference = provenance["formal_record"]
        locator_ref = provenance["locator"]
        if digest(root / locator_ref["path"]) != locator_ref["sha256"]:
            raise ValueError("The declaration locator changed.")
        statement = json.loads((root / locator_ref["path"]).read_bytes())
        audited = formal_check.validate_record(reference)
        registered = records_v2.formal(reference, statement=statement)
        for item in (audited, registered):
            if item["status"] != "current" or item["record"] != reference or item["axioms"] != result["axioms"]:
                raise ValueError("Different qualified record, axiom set or status")
        result["archived_formal_record"] = reference
        result["declaration_and_formal_validators"] = "current"
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
