"""Compile the portable theorem, replay its kernel proof, and inspect the project-side audit."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile


STUDY = Path(__file__).resolve().parent
PROJECT = STUDY.parents[2]
MODULE = "AEtherFlow.GRBenchmark.VacuumObserverBoost"
THEOREM = MODULE + ".noTimelikeFixedBoost"
PROFILE = "control_records/physics/native-profiles/independent-review-B4465D05-v1.json"
PROFILE_SHA = "6ddb0f97b27f1037abcdeb8e8ce985a6abbd1fb94e974cefe392805fac947f0a"
SOURCE_SHA = "8b9e8c812665c2f99936aed5461bf1ac0133425e53e92c7f6951e6e9b2c7a336"
PROOF_DIR = "Verification/aether-lean-typst-migration/TASK-20261129-6E0E3A36/work/kernel_candidate/"
RECORD = {"path": PROOF_DIR + "native-boost-formal-check-r3b/formal-check.json",
          "sha256": "4ac33adf3e62e6a4a56bedc459faabbb618d126884a682197fe5963ba1a4166f"}
LOCATOR = {"path": PROOF_DIR + "leaves-v3b/declaration-locator.json",
           "sha256": "f4e5cb0bf88cb3682825b547a4dd96c8e2135145baec67b229fc3ecc73c7c93c"}
AXIOMS = {"Classical.choice", "Quot.sound", "propext"}


def checked(path, expected):
    with path.open("rb") as source:
        actual = hashlib.file_digest(source, "sha256").hexdigest()
    if actual != expected:
        raise ValueError(f"Unexpected SHA-256 for {path}")
    return path


def project_file(ref):
    return checked(PROJECT / ref["path"], ref["sha256"])


def replay(scratch):
    profile = json.loads(checked(PROJECT / PROFILE, PROFILE_SHA).read_bytes())
    selection = json.loads(project_file(profile["selection"]).read_bytes())["lean"]
    compiler, checker = project_file(selection["binary"]), project_file(selection["rechecker"])
    search = [scratch, *(PROJECT / relative for relative in profile["lean_paths"])]
    for directory in search:
        if not directory.is_dir():
            raise FileNotFoundError(directory)
    env = {"LANG": "en_US.UTF-8", "PATH": str(compiler.parent), "TMPDIR": str(scratch),
           "LEAN_PATH": os.pathsep.join(map(str, search)), "LEAN_SYSROOT": str(PROJECT / selection["root"])}
    portable_root = STUDY / "lean"
    modpath = Path(*MODULE.split("."))
    source = checked(portable_root / modpath.with_suffix(".lean"), SOURCE_SHA)
    output = scratch / modpath.with_suffix(".olean")
    output.parent.mkdir(parents=True)
    subprocess.run([compiler, "-R", portable_root, "-o", output, source], cwd=scratch, env=env, check=True)
    subprocess.run([checker, "--fresh", MODULE], cwd=scratch, env=env, check=True)
    project_root = PROJECT / "aether-flow-ontology/lean"
    entry = project_root / "AEtherFlow/GRBenchmark/ObserverSelection.lean"
    run = subprocess.run([compiler, "-R", project_root, entry], cwd=scratch, env=env, text=True,
                         capture_output=True, check=True)
    print(run.stdout, end="")
    match = re.search(rf"'{re.escape(THEOREM)}' depends on axioms:\s*\[([^\]]*)\]", run.stdout)
    if match is None or {name.strip() for name in match[1].split(",")} != AXIOMS:
        raise ValueError("The project audit returned a different axiom inventory")
    if THEOREM not in run.stdout.split("depends on axioms")[0]:
        raise ValueError("The project audit did not expose the expected theorem")
    print(f"Fresh kernel replay passed for {MODULE}.")


def reopen_records():
    sys.path.insert(0, str(PROJECT / "tools/physics"))
    from formal_check import validate_record
    from records_v2 import formal

    record = json.loads(project_file(RECORD).read_bytes())
    locator = json.loads(project_file(LOCATOR).read_bytes())
    export = json.loads(project_file(record["exports"][0]).read_bytes())
    if export["source"]["sha256"] != SOURCE_SHA or export["declaration"] != THEOREM:
        raise ValueError("Portable source or declaration differs from the qualified export")
    observations = [validate_record(RECORD), formal(RECORD, statement=locator)]
    for view in observations:
        if view["status"] != "current" or view["record"] != RECORD or set(view["axioms"]) != AXIOMS:
            raise ValueError(f"The formal evidence is outside the accepted state: {view}")
    print(json.dumps({"status": "current", "record": RECORD, "validators": ["structural", "declaration locator"],
                      "declaration": THEOREM, "axioms": sorted(AXIOMS)}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--records", action="store_true",
                        help="Also reopen the two current evidence validators in the full project checkout.")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(prefix="gr-observer-lean-") as area:
        replay(Path(area).resolve())
    if args.records:
        reopen_records()
