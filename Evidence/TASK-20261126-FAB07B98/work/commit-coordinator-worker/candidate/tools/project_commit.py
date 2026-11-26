"""Run the project commit workflow using its installed, project-local skill."""
from pathlib import Path
import sys


def main():
    root = Path(__file__).resolve().parents[1]
    scripts = root / ".agents/skills/project-commit/scripts"
    components = (scripts, *scripts.parents)
    modules = tuple(scripts / (name + ".py") for name in
                    ("project_commit_flow", "project_commit_git", "project_commit_owners", "project_commit_proof"))
    if any(path.is_symlink() for path in (*components, *modules)) or not all(p.is_file() for p in modules):
        print('{"status":"pending","code":"commit_skill_unavailable"}')
        return 1
    sys.path.insert(0, str(scripts))
    from project_commit_flow import main as run
    return run()


if __name__ == "__main__":
    raise SystemExit(main())
