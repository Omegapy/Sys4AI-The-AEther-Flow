"""Compile both study modules, replay them, and run the project-side Lean audit."""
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
EVIDENCE = Path("Verification/aether-lean-typst-migration/TASK-20261129-EE8ADC61/work/implement")
PROFILE = Path("control_records/physics/native-profiles/independent-review-B4465D05-v1.json")
PROFILE_SHA = "6ddb0f97b27f1037abcdeb8e8ce985a6abbd1fb94e974cefe392805fac947f0a"
AUDIT = Path("aether-flow-ontology/lean/AEtherFlow/Source/RegularFlowConformal.lean")
CHECKS = {
    "generic": {
        "module": "RegularFlowConformal", "theorem": "noConformalNonzeroRows",
        "source": "18758a8cfea7341caf0a0c29311bd437c853e0457cc756411eed30b8eed6a7d6",
        "check": "022ad413233be8637a67d978e0dbc7ec775fe8b9a12a60c6c76166e0a8eb4dd8",
    },
    "real": {
        "module": "RegularFlowRealMatrix", "theorem": "noRealMatrixConformal",
        "source": "d3ebdd124f5016b29b8fd3213d22658539fef5591da5791f5b0a6ea774beaf55",
        "check": "aeba47f1397efb2291e5dac3eccd9c9ce1becd9b35f88ea2bf7ffb6de77f6bbb",
    },
}


def sha256(path):
    with path.open("rb") as source:
        return hashlib.file_digest(source, "sha256").hexdigest()


def checked_file(path, expected):
    if sha256(path) != expected:
        raise ValueError(f"Unexpected file digest for {path}")
    return path


def checked_input(record):
    return checked_file(PROJECT / record["path"], record["sha256"])


def compile_and_replay(scratch):
    profile = json.loads(checked_file(PROJECT / PROFILE, PROFILE_SHA).read_bytes())
    selection = json.loads(checked_input(profile["selection"]).read_bytes())
    compiler = checked_input(selection["lean"]["binary"])
    checker = checked_input(selection["lean"]["rechecker"])
    search = [scratch, *(PROJECT / path for path in profile["lean_paths"])]
    for directory in search:
        if not directory.is_dir():
            raise FileNotFoundError(directory)
    env = {"LANG": "en_US.UTF-8", "PATH": str(compiler.parent), "TMPDIR": str(scratch),
           "LEAN_PATH": os.pathsep.join(map(str, search)), "LEAN_SYSROOT": str(PROJECT / selection["lean"]["root"])}
    source_root = STUDY / "lean"
    for spec in CHECKS.values():
        rel = Path("AEtherFlow/Countermodels") / spec["module"]
        source = checked_file(source_root / rel.with_suffix(".lean"), spec["source"])
        output = scratch / rel.with_suffix(".olean")
        output.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run([compiler, "-R", source_root, "-o", output, source], cwd=scratch, env=env, check=True)
        name = ".".join(rel.parts)
        subprocess.run([checker, "--fresh", name], cwd=scratch, env=env, check=True)
        print(f"Fresh kernel replay passed for {name}", flush=True)
    audit = PROJECT / AUDIT
    verified = subprocess.run([compiler, "-R", PROJECT / "aether-flow-ontology/lean", audit],
                              cwd=scratch, env=env, text=True, capture_output=True, check=True)
    print(verified.stdout, end="", flush=True)
    generic = "AEtherFlow.Countermodels.RegularFlowConformal.noConformalNonzeroRows"
    real = "AEtherFlow.Countermodels.RegularFlowRealMatrix.noRealMatrixConformal"
    lines = verified.stdout.splitlines()
    if not any(generic in line and "does not depend on any axioms" in line for line in lines):
        raise ValueError("The printed generic axiom inventory differs from the accepted result")
    inventory = re.search(rf"'{re.escape(real)}' depends on axioms:\s*\[([^\]]*)\]", verified.stdout)
    if inventory is None:
        raise ValueError("The audit entry did not print the real theorem's axiom inventory")
    names = {s.strip() for s in inventory.group(1).split(",")}
    if names != {"Classical.choice", "Quot.sound", "propext"}:
        raise ValueError(f"The printed real axiom inventory differs: {sorted(names)}")


def reopen_record(name, spec):
    from formal_check import validate_record

    path = EVIDENCE / f"native-flow-{name}-formal-r1/formal-check.json"
    record = {"path": path.as_posix(), "sha256": spec["check"]}
    package = json.loads(checked_input(record).read_bytes())
    export = json.loads(checked_input(package["exports"][0]).read_bytes())
    if export["source"]["sha256"] != spec["source"]:
        raise ValueError(f"The published source differs from the qualified export for {name}")
    status = validate_record(record)
    print(json.dumps({"declaration": export["declaration"], "formal_check": spec["check"],
                      "status": status["status"], "axioms": status["axioms"]}), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--records", action="store_true", help="Also reopen the full project-owned structural and review evidence.")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(prefix="regular-flow-lean-") as directory:
        compile_and_replay(Path(directory))
    if args.records:
        sys.path.insert(0, str(PROJECT / "tools/physics"))
        for name, spec in CHECKS.items():
            reopen_record(name, spec)

