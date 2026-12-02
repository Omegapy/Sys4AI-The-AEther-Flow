"""Verify the published reader and guard pins from a checkout using generated inputs.

Run with Python 3.12. An isolated fixture exercises the public reader.
Original-path production admission and article receipts have separate provenance.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def read_ref(root, ref):
    path = root / ref["path"]
    data = path.read_bytes()
    assert digest(data) == ref["sha256"], ref["path"]
    return data


def verify_inventory(root):
    scripts = root / ".agents/skills/collaborate/scripts"
    sys.path.insert(0, str(scripts))
    import collaboration_install as install
    import collaboration_task as collab

    entry = json.loads((root / "control_records/collaboration-installation.json").read_bytes())
    live = install.assess_project(root, expected_inventory=entry["package_inventory"])
    assert live["enabled"] and live["owner_profile"] == entry["owner_profile"] == "current-publication-read-v2"
    family, buffers = collab.provider_profile(root)
    assert family == entry["owner_profile"]
    parent = root / "control_records/collaboration-installation-history" / (entry["supersedes_sha256"] + ".json")
    assert digest(parent.read_bytes()) == entry["supersedes_sha256"]
    assert json.loads(parent.read_bytes())["package_inventory"] == entry["previous_inventory"]
    config = json.loads((root / "ontology-advanced.yaml").read_bytes())
    guard = config["profiles"]["guards"]
    bootstrap = json.loads(read_ref(root, guard["bootstrap"]))
    adapters = json.loads(read_ref(root, guard["adapters"]))["families"]
    contract = json.loads(read_ref(root, guard["contract"]))
    assert (guard["enabled"] and bootstrap["status"] == "verified" and bootstrap["adapters"] == guard["adapters"]
            and bootstrap["contract"] == guard["contract"])
    for field in ("setup", "engine", "repair", "verification"):
        read_ref(root, bootstrap[field])
    read_ref(root, contract["shapes"])
    for records in adapters.values():
        for row in records:
            read_ref(root, row)
    return {"provider": family, "provider_assets": len(buffers),
            "package_assets": len(entry["package_inventory"]), "guard_families": len(adapters)}


def exercise(root):
    sys.path.insert(0, str(root / "tools/physics"))
    import source_records as science
    provider = science.task_provider()
    from collaboration_task import task_read_limit
    assert provider.PUBLICATION_READ_VERSION == 2 and provider.MAX_JSON_BYTES == 2_000_000
    tasks = root / "Tasks"
    tasks.mkdir()
    payload = {"name": "Reader fixture", "description": "Verify the bounded reader.",
               "definition_of_done": ["The generated Task has a valid canonical snapshot."]}
    owner = root / ".agents/skills/agent-task/scripts/task_state.py"
    completed = subprocess.run([sys.executable, "-B", str(owner), "--project-root", str(root),
                                "--format", "json", "new"], input=json.dumps(payload),
                               cwd=root, text=True, capture_output=True)
    assert completed.returncode == 0, completed.stdout + completed.stderr
    folder = Path(json.loads(completed.stdout)["task_folder"])
    task_name = (folder / "task.json").relative_to(root).as_posix()
    binding = {"task_path": task_name, "assignment": "fixture", "actor": "/fixture", "execution": "fixture", "generation": 1}
    small = json.loads((root / task_name).read_bytes())
    assert science.task_record(binding) == small
    assert task_read_limit(provider, folder) == 1_000_000
    c6 = root / "Tasks/Task-test-vacuum-chronology-with-marked-clocks-2026-12-01--17166D9E"
    c6.mkdir()
    assert task_read_limit(provider, c6) == 1_250_000
    source = root / "boundary.json"
    source.write_bytes(b"0" + b" " * 1_999_999)
    assert len(science._task_bytes(source, provider.MAX_JSON_BYTES)) == 2_000_000
    with source.open("ab") as stream:
        stream.write(b" ")
    try:
        science._task_bytes(source, provider.MAX_JSON_BYTES)
    except science.RecordError as exc:
        assert str(exc) == "bounded_task_size"
    else:
        raise AssertionError("The 2,000,001-byte file exceeded the publication limit.")
    return {"canonical_fixture": "valid", "ordinary_write_limit": provider._owner.MAX_JSON_BYTES,
            "selected_storage_limit": task_read_limit(provider, c6), "publication_bytes_read": 2_000_000,
            "oversize_rejection": "bounded_task_size"}


def main():
    if sys.argv[1:] == ["--fixture"]:
        root = Path.cwd()
        assert (root / "portable.fixture").is_file()
        print(json.dumps(exercise(root), sort_keys=True))
        return
    root = next(p for p in Path(__file__).resolve().parents if (p / ".agents/skills/collaborate").is_dir())
    inventory = verify_inventory(root)
    with tempfile.TemporaryDirectory(prefix="aether-publication-source-") as directory:
        dest = Path(directory)
        for name in (".agents/skills/agent-task", ".agents/skills/collaborate", ".agents/skills/manage-subagent-roles"):
            shutil.copytree(root / name, dest / name, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        (dest / "tools/physics").mkdir(parents=True)
        shutil.copyfile(root / "tools/physics/source_records.py", dest / "tools/physics/source_records.py")
        for name in ("project.json", "AGENTS.md", "SOUL.md", "ROLE.md"):
            shutil.copyfile(root / name, dest / name)
        (dest / "portable.fixture").touch()
        run = subprocess.run([sys.executable, "-I", "-B", str(Path(__file__).resolve()), "--fixture"],
                             cwd=dest, capture_output=True, text=True)
        if run.returncode:
            raise RuntimeError(run.stderr + run.stdout)
        print(json.dumps({"source_inventory": inventory, "generated_fixture": json.loads(run.stdout)},
                         indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
