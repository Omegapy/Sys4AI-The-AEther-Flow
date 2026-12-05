"""Recompile and independently kernel-recheck the displayed real-algebra certificate."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

PROFILE = {"path": "control_records/physics/native-profiles/independent-review-B4465D05-v1.json",
           "sha256": "6ddb0f97b27f1037abcdeb8e8ce985a6abbd1fb94e974cefe392805fac947f0a"}

def checked(root, ref):
    path = root / ref["path"]
    if sha256(path.read_bytes()).hexdigest() != ref["sha256"]:
        raise ValueError(f"Changed input {path}")
    return path

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", type=Path, required=True)
    root = parser.parse_args().project_root.resolve()
    profile = json.loads(checked(root, PROFILE).read_bytes())
    selection = json.loads(checked(root, profile["selection"]).read_bytes())
    checked(root, profile["source_records"])
    runner = checked(root, profile["runner"])
    sys.path.insert(0, str(runner.parent))
    from run_confined import native_inventory, native_profile
    inventory = native_inventory(native_profile(PROFILE))
    compiler = checked(root, selection["lean"]["binary"])
    rechecker = checked(root, selection["lean"]["rechecker"])
    libs = [root / path for path in profile["lean_paths"]]
    claims = ["MagneticInterpolation.positive_numerator", "MagneticInterpolation.negative_axial_quotient"]
    with tempfile.TemporaryDirectory(prefix="magnetic-certificate-") as temp:
        work = Path(temp).resolve()
        source = work/"MagneticInterpolation.lean"
        shutil.copyfile(Path(__file__).with_name(source.name), source)
        env = {"PATH": str(compiler.parent), "LANG": "en_US.UTF-8", "TMPDIR": str(work),
               "LEAN_SYSROOT": str(compiler.parents[1]), "XDG_CACHE_HOME": str(work),
               "XDG_DATA_HOME": str(work), "LEAN_PATH": os.pathsep.join(map(str,[work,*libs]))}
        def run(args):
            p = subprocess.run(args, cwd=work, env=env, capture_output=True, text=True,
                               timeout=profile["limits"]["total_seconds"])
            if p.returncode or p.stderr.strip() or "warning:" in p.stdout or "sorryAx" in p.stdout:
                raise RuntimeError(p.stdout + p.stderr)
            return p.stdout
        run([compiler, "-o", "MagneticInterpolation.olean", source.name])
        run([rechecker, "--fresh", "MagneticInterpolation"])
        audit = work/"Audit.lean"
        audit.write_text("import MagneticInterpolation\n"+"".join("#print axioms "+name+"\n" for name in claims))
        log = run([compiler, audit.name])
        observed = {}
        for name in claims:
            row = re.search("'" + re.escape(name) + r"' depends on axioms:\s*\[([^]]*)\]", log)
            if not row:
                raise ValueError("Missing axiom report: "+log)
            values = sorted(term.strip() for term in row.group(1).split(","))
            if values != ["Classical.choice", "Quot.sound", "propext"]:
                raise ValueError("Unexpected axioms: "+str(values))
            observed[name] = values
        print(json.dumps({"runtime_profile": PROFILE, "verified_roots": len(inventory), "library_paths": len(libs),
                          "lean": selection["lean"]["version"], "mathlib": selection["mathlib"]["revision"],
                          "source_sha256": sha256(source.read_bytes()).hexdigest(),
                          "fresh_kernel": "pass", "used_axioms": observed,
                          "scope": "Strict positivity of the displayed coefficient for the whole parameter rectangle, and negativity of the quotient with its stated sign hypotheses. The affine reduction, physical perturbation and constraint analysis are separate."}, indent=2))

if __name__ == "__main__":
    main()
