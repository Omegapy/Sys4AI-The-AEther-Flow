"""Verify the implemented reader from a remote clone with the pinned host runtime."""

import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import mkdtemp

from coordinate import BASELINE, BOOT, CODE, HERE, ref, store


ROOT = Path.cwd()
READER = Path("Verification/aether-retained-verification/TASK-20261115-6BB3C85A/manager/verify-installed.py")
OBJECTS = HERE / "protected-git-objects.json"
OBJECTS_SHA = "f89e2355985c31394ebe9bcf973f424e546972f1bfc5180312e661232e4fa862"
HOST_PYTHON = Path(".venv/bin/python").resolve()
SLUG = "Omegapy/Sys4AI-The-AEther-Flow"
G6 = Path("Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G6")
RUNTIME = Path(".sys4ai/physics/runtime")
PREREQUISITES = (
    RUNTIME / "lean-4.34.0-darwin_aarch64",
    RUNTIME / "typst-aarch64-apple-darwin",
    RUNTIME / "typst-assets-0.15.1",
    RUNTIME / "downloads/typst-assets-0.15.1.crate",
    Path("aether-flow-ontology/lean/.lake/packages"),
)
BASELINE_PACKETS = (
    G6 / "delivery-reader-edition-common.json",
    G6 / "formal-mechanism-reader-common.json",
    G6 / "retired-tex-source-qualification/formal-reader-r2-common.json",
)


def run(*args, cwd=ROOT, env=None):
    return subprocess.check_output(list(map(str, args)), cwd=cwd, env=env, text=True).strip()


def git(*args, cwd=ROOT):
    return run("git", *args, cwd=cwd)


def tree(commit, cwd):
    output = subprocess.check_output(["git", "ls-tree", "-rz", commit], cwd=cwd)
    return dict((os.fsdecode(path), info.decode())
                for row in output.split(b"\x00") if row
                for info, path in [row.split(b"\t", 1)])


def assert_protected(commit, clone):
    raw = OBJECTS.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == OBJECTS_SHA
    original = json.loads(raw)
    assert len(original) == 672
    base_tree = tree(BASELINE, ROOT)
    clone_tree = tree(commit, clone)
    assert all(base_tree[name] == clone_tree[name] == version for name, version in original.items())
    for name in BASELINE_PACKETS:
        assert base_tree[str(name)] == clone_tree[str(name)]
    changed = set(git("diff", "--name-only", BASELINE, commit).splitlines())
    assert changed and changed <= set(CODE), changed
    return sorted(changed), len(set(original) | {str(path) for path in BASELINE_PACKETS})


def check_lfs(clone, baseline):
    expected = baseline["lfs_exports"]
    assert len(expected) == 5
    actual = run("git", "lfs", "ls-files", "--long", cwd=clone)
    entries = {line.split(" ", 2)[2]: line.split(" ", 2)[:2]
               for line in actual.splitlines()}
    assert set(entries) == set(expected), entries.keys()
    result = {}
    for rel, record in expected.items():
        path = clone / rel
        assert entries[rel] == [record["sha256"], "*"] and path.stat().st_size == record["size"]
        with path.open("rb") as stream:
            assert hashlib.file_digest(stream, "sha256").hexdigest() == record["sha256"]
        pointer = git("show", "HEAD:" + rel, cwd=clone).splitlines()
        assert pointer == ["version https://git-lfs.github.com/spec/v1",
                           "oid sha256:" + record["sha256"], "size " + str(record["size"])]
        result[rel] = record
    return result


def verify(commit):
    baseline = json.loads((BOOT / "clone-baseline.json").read_bytes())
    assert Path(baseline["archive_root_at_recording"]) == ROOT
    pushed = git("ls-remote", "--exit-code", "origin", "refs/heads/main")
    assert pushed.split() == [commit, "refs/heads/main"], pushed
    remote = git("remote", "get-url", "origin")
    assert remote.endswith(SLUG + ".git"), "Unexpected Git origin"
    transport = dict(os.environ, GIT_LFS_SKIP_SMUDGE="1", GIT_TERMINAL_PROMPT="0")
    clone = Path(mkdtemp(prefix=".aether-formal-verify.", dir="/Volumes/P-SSD")) / "fresh checkout"
    subprocess.run(["git", "clone", "--depth", "1", "--single-branch", "--branch",
                    "main", "--no-tags", "--", remote, str(clone)],
                   env=transport, cwd=clone.parent, check=True)
    assert git("rev-parse", "HEAD", cwd=clone) == commit and clone.resolve() != ROOT
    assert not (clone / ".git/objects/info/alternates").exists()
    storage = clone / ".git/lfs"
    git("config", "--local", "lfs.storage", storage, cwd=clone)
    git("lfs", "install", "--local", cwd=clone)
    assert not any((storage / "objects").glob("*/*/*"))
    print("Fetched the exact implementation commit. Materializing five LFS exports.", flush=True)
    subprocess.run(["git", "lfs", "pull", "origin"], cwd=clone,
                   env=dict(os.environ, GIT_TERMINAL_PROMPT="0"), check=True)
    lfs = check_lfs(clone, baseline)
    changed, archive_objects = assert_protected(commit, clone)
    assert not git("status", "--porcelain=v1", cwd=clone)
    for path in PREREQUISITES:
        source = ROOT / path
        target = clone / path
        assert source.exists() and not source.is_symlink() and not target.exists()
        target.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["/bin/cp", "-cR", str(source), str(target)], check=True)
    assert not git("status", "--porcelain=v1", cwd=clone)
    for item in baseline["protected_sources"]:
        assert hashlib.sha256((clone / item["path"]).read_bytes()).hexdigest() == item["sha256"]
        assert ref(item["path"]) == item
    print("Verified archived objects and installed the exact local runtime trees.", flush=True)
    child = subprocess.run([str(HOST_PYTHON), "-I", "-B", str(READER), "formal"],
                           cwd=clone, stdout=subprocess.PIPE, text=True, check=True)
    observed = json.loads(child.stdout)
    formal = observed["result"]
    assert (len(formal["theorem_receipts"]), len(formal["statement_receipts"]), formal["exports"]) == (4, 6, 29)
    assert formal["rejected_unselected_record"] and formal["rejected_changed_runner_archive"]
    assert not git("status", "--porcelain=v1", cwd=clone)
    store(HERE / "fresh-clone-verification.json", {
        "tested_commit": commit, "observed_remote_ref": "refs/heads/main",
        "clone_path": str(clone), "remote_repository": SLUG, "clean_after_checks": True,
        "clone_at_different_root": True, "downloaded_lfs": lfs,
        "copied_pinned_host_inputs": list(map(str, PREREQUISITES)),
        "protected_archive_git_objects": archive_objects,
        "original_inventory": formal["inventory"], "implemented_paths": changed,
        "formal": observed,
    })


if __name__ == "__main__":
    verify(*sys.argv[1:])
