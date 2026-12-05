"""Rebuild the two boundary-control modules using the project's prepared Lean profile."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile


def checked_file(path, digest):
    if sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(f"Digest differs for {path.name}")
    return path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", required=True, type=Path)
    root = parser.parse_args().project_root.resolve()
    sources = Path(__file__).resolve().parent
    profile_path = "control_records/physics/native-profiles/independent-review-B4465D05-v1.json"
    profile_hash = "6ddb0f97b27f1037abcdeb8e8ce985a6abbd1fb94e974cefe392805fac947f0a"
    profile = json.loads(checked_file(root / profile_path, profile_hash).read_bytes())

    def reference(record):
        return checked_file(root / record["path"], record["sha256"])

    selection = json.loads(reference(profile["selection"]).read_bytes())
    reference(profile["source_records"])
    runner = reference(profile["runner"])
    sys.path.insert(0, str(runner.parent))
    from run_confined import native_inventory, native_profile
    native = native_profile({"path":profile_path, "sha256":profile_hash})
    inventory = native_inventory(native)
    compiler, checker = (reference(selection["lean"][k]) for k in ("binary", "rechecker"))
    libraries = [root / path for path in profile["lean_paths"]]
    modules = {"AffineVacuumControl":"no_metric_component_limit", "AffineVacuumSlice":"no_spatialComponent_limit"}
    observed = {}
    expected_axioms = {"Classical.choice", "Quot.sound", "propext"}
    with tempfile.TemporaryDirectory(prefix="affine-vacuum-formal-") as folder:
        work = Path(folder).resolve()
        env = {"PATH":str(compiler.parent), "LANG":"en_US.UTF-8", "TMPDIR":str(work),
               "LEAN_SYSROOT":str(compiler.parents[1]), "XDG_CACHE_HOME":str(work),
               "XDG_DATA_HOME":str(work), "LEAN_PATH":os.pathsep.join(map(str,[work,*libraries]))}

        def run(args):
            result = subprocess.run(args, cwd=work, env=env, check=True, capture_output=True,
                                    text=True, timeout=profile["limits"]["total_seconds"])
            if "sorryAx" in result.stdout or "warning:" in result.stdout or result.stderr.strip():
                raise ValueError(result.stdout + result.stderr)
            return result.stdout

        for module, theorem in modules.items():
            source = work / (module + ".lean")
            source.write_bytes((sources / source.name).read_bytes())
            run([compiler, "-R", work, "-o", source.with_suffix(".olean"), source])
            observed[module] = {"declaration":"AffineVacuumControl." + theorem,
                                "source_sha256":sha256(source.read_bytes()).hexdigest()}
        run([checker, "--fresh", "AffineVacuumSlice"])
        audit = work / "Audit.lean"
        audit.write_text("import AffineVacuumSlice\n" + "".join(
            "#print axioms " + row["declaration"] + "\n" for row in observed.values()))
        report = run([compiler,audit])
        for row in observed.values():
            match = re.search("'" + re.escape(row["declaration"]) + r"' depends on axioms:\s*\[([^]]*)\]", report)
            if not match or {x.strip() for x in match[1].split(",")} != expected_axioms:
                raise ValueError("Unexpected axiom report: " + report)
    print(json.dumps({"profile":{"path":profile_path,"sha256":profile_hash},
                      "verified_runtime_roots":len(inventory),"package_libraries":len(libraries),
                      "lean_version":selection["lean"]["version"],"lean_commit":selection["lean"]["commit"],
                      "mathlib_revision":selection["mathlib"]["revision"],"fresh_kernel":"pass",
                      "declarations":observed,"axioms":sorted(expected_axioms),
                      "scope":"Finite-limit obstruction on the positive isotropic slice. The affine variational derivation and physical solution limit require separate evidence."},indent=2))


if __name__ == "__main__":
    main()
