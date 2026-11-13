"""Compare the existing guard suites under a real macOS temporary root."""

from datetime import datetime, timezone
from pathlib import Path
import json
import os
import shutil
import subprocess
import sys
import tempfile


HERE = Path(__file__).resolve().parent
EVIDENCE = Path(os.environ.get("AETHER_GUARD_REGRESSION_STAGE", str(HERE))).resolve()
assert EVIDENCE.parent == HERE.parent
sys.path.insert(0, str(HERE.parent / "guard-capacity-forecast-r2044"))
from measure import ENGINE, GUARD_SHA, ROOT, encoded, exact, ref


def run():
    before = ref(ENGINE)
    assert before["sha256"] == GUARD_SHA
    manifest = json.loads((EVIDENCE / "candidate-manifest.json").read_bytes())
    tests = ("test_guard_engine", "test_guard_deadline")
    with tempfile.TemporaryDirectory(prefix=".guard-unit-source-", dir=ROOT) as directory:
        root = Path(directory)
        scratch = root / "temporary"
        scratch.mkdir()
        skip = shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store")
        for skill in ("ontology", "memory", "agent-task", "to-trd", "to-implementation-plan",
                      "manage-subagent-roles", "init-new-project"):
            name = Path(".agents/skills") / skill
            shutil.copytree(ROOT / name, root / name, symlinks=True, ignore=skip)
        contracts = Path("reference-assets/ONTOLOGY-depo")
        shutil.copytree(ROOT / contracts, root / contracts, symlinks=True, ignore=skip)
        (root / "tools").mkdir()
        shutil.copy2(ROOT / "tools/template_update.py", root / "tools/template_update.py")
        test_root = root / ".agents/skills/ontology/tests"
        env = {**os.environ, "TMPDIR": str(scratch), "PYTHONPATH": str(test_root),
               "SYS4AI_STANDARDS_PYTHON": str(ROOT / ".venv-ontology-standards/bin/python")}
        results = {}
        for edition, source in (("current", before), ("candidate", manifest["candidate"])):
            (root / ENGINE).write_bytes(exact(source))
            rows = []
            for module in tests:
                command = [sys.executable, "-B", "-m", "unittest", "-v", module]
                result = subprocess.run(command, cwd=root, env=env, capture_output=True, text=True, timeout=55)
                statuses = [line for line in result.stderr.splitlines()
                            if line.startswith(("test_", "FAIL:", "ERROR:", "Ran ", "OK", "FAILED"))]
                rows.append({"module": module, "exit": result.returncode, "statuses": statuses,
                             "output": (result.stdout + result.stderr)[-7000:]})
                print(edition, module, result.returncode, *statuses, sep="\n", flush=True)
            results[edition] = rows
    assert ref(ENGINE) == before and not root.exists()
    record = {"at": datetime.now(timezone.utc).isoformat(), "driver": ref(Path(__file__)),
              "installed": before, "candidate": manifest["candidate"], "results": results,
              "real_temporary_ancestor": True, "live_writes": 0, "fixtures_removed": True}
    path = EVIDENCE / "guard-unit-regression.json"
    with path.open("xb") as stream:
        stream.write(encoded(record))
    print(json.dumps({"evidence": ref(path)}), flush=True)


if __name__ == "__main__":
    run()
