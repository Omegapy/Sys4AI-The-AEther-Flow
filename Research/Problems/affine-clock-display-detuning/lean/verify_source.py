"""Rebuild the checked five energy, force and readout identities and run the pinned fresh kernel.

Run from a checkout with the prepared native Lean runtime and eight Mathlib
package trees. Supply --source to check a separate byte-identical release copy.
The official project evidence record is verified separately.
"""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile


MODULE = "AEtherFlow.GRBenchmark.AffineClockDisplay"
THEOREM = MODULE + ".detuned_energy_forces_and_readout"
PROOF_HASH = "db8fd05ba63f8116bfe646686f5b229e90dcbc360b22b9ccc2f4de748174dcde"
PROFILE_PATH = "control_records/physics/native-profiles/independent-review-B4465D05-v1.json"
PROFILE_HASH = "6ddb0f97b27f1037abcdeb8e8ce985a6abbd1fb94e974cefe392805fac947f0a"
AXIOMS = {"Classical.choice", "Quot.sound", "propext"}


def verified(path, digest):
    with path.open("rb") as source:
        hasher = sha256()
        for block in iter(lambda: source.read(1024 * 1024), b""):
            hasher.update(block)
    if hasher.hexdigest() != digest:
        raise ValueError("Changed input: " + str(path))
    return path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", type=Path, default=Path.cwd())
    parser.add_argument("--source", type=Path)
    args = parser.parse_args()
    root = args.project_root.resolve()
    source = (args.source or Path(__file__).with_name("AffineClockDisplay.lean")).resolve()
    verified(source, PROOF_HASH)
    profile = json.loads(verified(root/PROFILE_PATH, PROFILE_HASH).read_bytes())
    def from_project(reference):
        return verified(root/reference["path"], reference["sha256"])
    selection = json.loads(from_project(profile["selection"]).read_bytes())
    lean = selection["lean"]
    # The project authenticates all prepared files, including the eight Mathlib
    # package trees. Only the exact installed host and runtime qualify this run.
    from_project(profile["source_records"])
    runner = from_project(profile["runner"])
    sys.path.insert(0, str(runner.parent))
    from run_confined import native_inventory, native_profile
    pinned = native_profile({"path": PROFILE_PATH, "sha256": PROFILE_HASH})
    inventory = native_inventory(pinned)
    compiler = from_project(lean["binary"])
    checker = from_project(lean["rechecker"])
    libraries = [root/p for p in profile["lean_paths"]]
    if len(libraries) != 8 or any(not p.is_dir() for p in libraries):
        raise ValueError("The eight prepared package library directories are required.")
    with tempfile.TemporaryDirectory(prefix="detuned-clock-proof-") as area:
        scratch = Path(area).resolve()
        rel = Path(*MODULE.split("."))
        fresh_source = scratch/"source"/rel.with_suffix(".lean")
        fresh_object = scratch/"objects"/rel.with_suffix(".olean")
        fresh_source.parent.mkdir(parents=True)
        fresh_object.parent.mkdir(parents=True)
        fresh_source.write_bytes(source.read_bytes())
        env = {"LANG":"en_US.UTF-8", "PATH":str(compiler.parent),
               "TMPDIR":str(scratch),"LEAN_SYSROOT":str(compiler.parents[1]),
               "XDG_CACHE_HOME":str(scratch),"XDG_DATA_HOME":str(scratch),
               "LEAN_PATH":os.pathsep.join(map(str, [scratch/"objects", *libraries]))}
        def run(command):
            output = subprocess.run(command, cwd=scratch, env=env, check=True,
                                    capture_output=True, text=True, timeout=profile["limits"]["total_seconds"])
            return output.stdout
        run([compiler, "-R", scratch/"source", "-o", fresh_object, fresh_source])
        if not fresh_object.is_file() or not fresh_object.stat().st_size:
            raise ValueError("No fresh proof object was produced.")
        run([checker, "--fresh", MODULE])
        audit = scratch/"Audit.lean"
        audit.write_text("import " + MODULE + "\n#print axioms " + THEOREM + "\n")
        reported = run([compiler, audit])
        match = re.search(r"'" + re.escape(THEOREM) + r"' depends on axioms:\s*\[([^\]]*)\]", reported)
        if not match or {name.strip() for name in match[1].split(",")} != AXIOMS:
            raise ValueError("Unexpected axiom inventory: " + reported)
        print(json.dumps({"declaration":THEOREM,"fresh_kernel":"passed",
                          "source_sha256":PROOF_HASH,"axioms":sorted(AXIOMS),
                          "package_library_directories":len(libraries), "verified_runtime_roots":len(inventory),
                          "lean_version":lean["version"], "lean_commit":lean["commit"],
                          "mathlib_revision":selection["mathlib"]["revision"],
                          "module":MODULE},sort_keys=True))
if __name__ == "__main__":
    main()
