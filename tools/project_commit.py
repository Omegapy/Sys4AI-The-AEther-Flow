"""Run the project commit workflow using its installed, project-local skill."""
import importlib
from pathlib import Path
import sys


def workflow():
    """Resolve the same installed owner for the CLI and protected host."""
    root = Path(__file__).resolve().parents[1]
    scripts = root / ".agents/skills/project-commit/scripts"
    components = (scripts, *scripts.parents)
    modules = tuple(scripts / (name + ".py") for name in
                    ("project_commit_flow", "project_commit_git", "project_commit_lean", "project_commit_owners",
                     "project_commit_proof"))
    if any(path.is_symlink() for path in (*components, *modules)) or not all(p.is_file() for p in modules):
        raise ImportError("The installed project commit owner is unavailable.")
    for module in modules:
        previously_loaded = sys.modules.get(module.stem)
        if previously_loaded is not None and Path(previously_loaded.__file__).resolve() != module:
            raise ImportError("The loaded project commit owner belongs to another installation.")
    if not sys.path or sys.path[0] != str(scripts):
        sys.path.insert(0, str(scripts))
    return importlib.import_module("project_commit_flow")


def main():
    try:
        owner = workflow()
    except ImportError:
        print('{"status":"pending","code":"commit_skill_unavailable"}')
        return 1
    return owner.main()


if __name__ == "__main__":
    raise SystemExit(main())
