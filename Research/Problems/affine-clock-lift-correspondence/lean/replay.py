"""Compile the exact portable module and kernel-replay it with this checkout's pinned Lean."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile


MODULE = "AEtherFlow.Finite.ClockLiftCorrespondence"
SOURCE = Path("AEtherFlow/Finite/ClockLiftCorrespondence.lean")
APPROVED = "2e2a712cd8b1704f9eab7cf4788eee6f346768c7230eaf5700419df11a472f50"
OBJECT = "c655ce60aab4363bb2c8f120ee781623a59a6a4f857721c2f24912f7bd1e6e7a"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def replay(project, scratch=None):
    root = project.resolve()
    lean_tree = root / "aether-flow-ontology/lean"
    selection = json.loads((root / "control_records/physics/runtime-selection-four-module-r7.json").read_bytes())
    tools = []
    for key in ("binary", "rechecker"):
        description = selection["lean"][key]
        executable = root / description["path"]
        if digest(executable) != description["sha256"]:
            raise ValueError("The selected Lean executable differs from the pinned runtime.")
        tools.append(executable)
    portable = Path(__file__).resolve().parent / SOURCE
    central = lean_tree / SOURCE
    if digest(portable) != APPROVED or portable.read_bytes() != central.read_bytes():
        raise ValueError("The article and central proof must equal the approved source.")
    libraries = sorted((lean_tree / ".lake/packages").glob("*/.lake/build/lib/lean"))
    logs = []
    with tempfile.TemporaryDirectory(dir=scratch) as directory:
        work = Path(directory)
        target = work / SOURCE
        target.parent.mkdir(parents=True)
        target.write_bytes(portable.read_bytes())
        obj = SOURCE.with_suffix(".olean")
        (work / "Consumer.lean").write_text(
            f"import {MODULE}\nexample : {MODULE}.weightedClebschStatement := "
            f"{MODULE}.weighted_clebsch_singular_at_zero\n#print axioms {MODULE}.weighted_clebsch_singular_at_zero\n"
        )
        env = dict(os.environ, LEAN_PATH=os.pathsep.join(map(str, [work, *libraries])))
        env["PATH"] = str(tools[0].parent) + os.pathsep + env["PATH"]
        for argv in ([tools[0], "-o", obj, SOURCE], [tools[0], "Consumer.lean"], [tools[1], "--fresh", MODULE]):
            process = subprocess.run(argv, env=env, cwd=work, capture_output=True, text=True, timeout=180, check=True)
            logs.append({"argv": [Path(argv[0]).name, *map(str, argv[1:])], "exit": process.returncode,
                         "stdout": process.stdout.strip(), "stderr": process.stderr.strip()})
        actual = digest(work / obj)
        if actual != OBJECT or any(name not in logs[1]["stdout"] for name in ("propext", "Classical.choice", "Quot.sound")):
            raise ValueError("The recompiled object or reported foundations differ from the qualified result.")
    return {"module": MODULE, "source_sha256": APPROVED, "object_sha256": actual,
            "toolchain": selection["lean"]["version"], "mathlib_revision": selection["mathlib"]["revision"],
            "operations": logs, "scope": "Finite real-coordinate product-rule determinant at a zero."}


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("project", type=Path, help="root of the prepared Æther-Flow checkout")
    cli.add_argument("--scratch", type=Path, help="existing directory for temporary compiler output")
    args = cli.parse_args()
    print(json.dumps(replay(args.project, args.scratch), indent=2))
