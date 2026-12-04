"""Compile, import and kernel-check the supplied finite theorem with Lean 4.34.0."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

MODULE = "AEtherFlow.Finite.ThreeBoosts"
THEOREM = MODULE + ".three_boost_metric_line"


def run(argv, cwd, env):
    result = subprocess.run(argv, cwd=cwd, env=env, capture_output=True, text=True,
                            timeout=180, check=False)
    if result.returncode != 0:
        raise SystemExit(result.stderr or result.stdout or f"Exit {result.returncode}: {argv[0]}")
    return (result.stdout + result.stderr).strip()


def replay(lean, source, module):
    binary = Path(lean).expanduser().resolve()
    checker = binary.with_name("leanchecker")
    if not binary.is_file() or not checker.is_file():
        raise SystemExit("The Lean 4.34.0 compiler and its sibling leanchecker are required.")
    with tempfile.TemporaryDirectory(prefix="three-boosts-") as temp:
        root = Path(temp)
        env = {k:v for k,v in os.environ.items() if not k.startswith(("LEAN_", "ELAN_"))}
        env["PATH"] = os.pathsep.join([str(binary.parent), os.defpath])
        env["LEAN_PATH"] = str(root)
        version = run([str(binary), "--version"], root, env)
        if "version 4.34.0," not in version:
            raise SystemExit(f"This edition used Lean 4.34.0. Found {version}")
        relative = Path(*module.split(".")).with_suffix(".lean")
        local = root / relative
        local.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, local)
        run([str(binary), "-o", str(relative.with_suffix(".olean")), str(relative)], root, env)
        (root/"Check.lean").write_text(f"import {module}\n#check {THEOREM}\n#print axioms {THEOREM}\n", encoding="utf-8")
        audit = run([str(binary), "Check.lean"], root, env)
        if THEOREM not in audit or "does not depend on any axioms" not in audit:
            raise SystemExit(f"Expected the named theorem and an empty axiom list. Observed {audit}")
        run([str(checker), "--fresh", module], root, env)
        print(version)
        print(f"Imported {module} and checked {THEOREM}")
        print("Used axioms: []")
        print("Fresh kernel replay passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lean", default=shutil.which("lean"), help="Path to the Lean 4.34.0 executable")
    options = parser.parse_args()
    if not options.lean:
        raise SystemExit("Provide --lean /absolute/path/to/lean or put Lean 4.34.0 on PATH.")
    source = Path(__file__).resolve().parent / "AEtherFlow/Finite/ThreeBoosts.lean"
    replay(options.lean, source, MODULE)


if __name__ == "__main__":
    main()
