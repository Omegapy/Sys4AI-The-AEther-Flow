"""Compile the prepared-clock identity, re-import both results, and replay the kernel."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

PROFILE = "control_records/physics/native-profiles/independent-review-B4465D05-v1.json"
PROFILE_SHA = "6ddb0f97b27f1037abcdeb8e8ce985a6abbd1fb94e974cefe392805fac947f0a"
CLAIMS = ("PreparedClock.rotated_area", "PreparedClock.propagated_contact")


def checked(root, ref):
    path = root / ref["path"]
    with path.open("rb") as stream:
        if hashlib.file_digest(stream, "sha256").hexdigest() != ref["sha256"]:
            raise ValueError(f"Changed qualified input: {path}")
    return path


def replay(root):
    profile_path = checked(root, {"path": PROFILE, "sha256": PROFILE_SHA})
    profile = json.loads(profile_path.read_bytes())
    selection = json.loads(checked(root, profile["selection"]).read_bytes())
    lean = checked(root, selection["lean"]["binary"])
    kernel = checked(root, selection["lean"]["rechecker"])
    with tempfile.TemporaryDirectory(prefix="gr-prepared-clock-kernel-") as tmp:
        cwd = Path(tmp).resolve()
        shutil.copyfile(Path(__file__).with_name("PreparedClock.lean"), cwd/"PreparedClock.lean")
        paths = [cwd, *(root/entry for entry in profile["lean_paths"])]
        env = {"PATH": str(lean.parent), "LANG": "en_US.UTF-8", "TMPDIR": str(cwd),
               "LEAN_SYSROOT": str(lean.parents[1]), "LEAN_PATH": os.pathsep.join(map(str, paths)),
               "XDG_CACHE_HOME": str(cwd), "XDG_DATA_HOME": str(cwd)}

        def run(args):
            p = subprocess.run(args, cwd=cwd, env=env, capture_output=True, text=True,
                               timeout=profile["limits"]["total_seconds"])
            if p.returncode or p.stderr.strip() or "warning:" in p.stdout or "sorryAx" in p.stdout:
                raise RuntimeError(p.stdout + p.stderr)
            return p.stdout

        version = run([lean,"--version"]).strip()
        run([lean,"-o","PreparedClock.olean","PreparedClock.lean"])
        run([kernel,"--fresh","PreparedClock"])
        (cwd/"Audit.lean").write_text("import PreparedClock\n"+"".join(
            "#print axioms "+claim+"\n" for claim in CLAIMS), encoding="utf-8")
        audit = run([lean,"Audit.lean"])
        axioms = {}
        for claim in CLAIMS:
            row = re.search("'"+re.escape(claim)+r"' depends on axioms:\s*\[([^]]*)\]",audit)
            if row:
                used = sorted(value.strip() for value in row[1].split(",") if value.strip())
            elif "'"+claim+"' does not depend on any axioms" in audit:
                used = []
            else:
                raise ValueError("The compiler did not report the named theorem: "+claim)
            if not set(used) <= {"Classical.choice","Quot.sound","propext"}:
                raise ValueError("Unexpected assumption in "+claim+": "+str(used))
            axioms[claim] = used
    return {"version":version,"fresh_kernel_check":True,"used_axioms":axioms}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root",type=Path,required=True)
    print(json.dumps(replay(parser.parse_args().project_root.resolve()),indent=2,sort_keys=True))
