"""Build the exact bounded candidate and its two postimage controls from the verified mirror."""

from pathlib import Path
import shutil
import subprocess

WORK = Path(__file__).resolve().parent
MIRROR = WORK / "mirror"
STAGE = WORK / "candidate-mirror"
TASK_HELPER = ".agents/skills/agent-task/scripts/task_state.py"
ORCHESTRATION = ".agents/skills/agent-task/scripts/orchestration_state.py"
ARCHIVE = "Verification/aether-human-readable-workflow/TASK-20261115-13533EC8/work/edition-inspection-compatibility-recheck/staged-package"


def main():
    shutil.copytree(MIRROR, STAGE)
    subprocess.run(
        ["/usr/bin/patch", "-s", "-p1", "-i", str(WORK / "inspection-reader.patch")],
        cwd=STAGE,
        check=True,
    )
    with (STAGE / TASK_HELPER).open("a") as stream:
        stream.write("\n# Additional changed operand for this isolated inspection-reader test.\n")
    for name in (TASK_HELPER, ORCHESTRATION):
        for directory, root in (("retained", MIRROR), ("reviewed", STAGE)):
            target = STAGE / ARCHIVE / directory / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(root / name, target)


if __name__ == "__main__":
    main()
