"""Rebuild the checked finite Maxwell determinant theorem and run the pinned fresh kernel.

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
import tempfile


MODULE = "AEtherFlow.GRBenchmark.AffineMagneticOptics"
THEOREM = "AEtherFlow.GRBenchmark.MagneticWaveSymbol.electricSymbol_factorization"
PROOF_HASH = "11e80653d039491687365c4b31d668d7b2f953439297d8fcbdb9183910b035b3"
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
    source = args.source or Path(__file__).resolve().parent / "AEtherFlow/GRBenchmark/AffineMagneticOptics.lean"
    verified(source, PROOF_HASH)
    profile = json.loads(verified(root/PROFILE_PATH, PROFILE_HASH).read_bytes())
    def from_project(reference):
        return verified(root/reference["path"], reference["sha256"])
    lean = json.loads(from_project(profile["selection"]).read_bytes())["lean"]
    compiler = from_project(lean["binary"])
    checker = from_project(lean["rechecker"])
    libraries = [root/p for p in profile["lean_paths"]]
    if len(libraries) != 8 or any(not p.is_dir() for p in libraries):
        raise ValueError("The eight prepared package library directories are required.")
    with tempfile.TemporaryDirectory(prefix="magnetic-optics-proof-") as area:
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
                                    capture_output=True, text=True, timeout=180)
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
        print(json.dumps({"imported_module":MODULE,"declaration":THEOREM,"fresh_kernel":"passed",
                          "source_sha256":PROOF_HASH,"axioms":sorted(AXIOMS),
                          "package_library_directories":len(libraries)},sort_keys=True))
if __name__ == "__main__":
    main()
