"""Revalidate the retained live baseline against a new, exact Task assignment."""
import hashlib
import json
import os
import platform
import stat
import subprocess
import sys
from collections import Counter
from pathlib import Path

WORK = Path(__file__).resolve().parent.relative_to(Path.cwd())
WORK_ROOT = WORK.parent.parent
OLD = WORK.parent / "baseline-worker"
HANDOFF = WORK_ROOT / "manager/generation-1-handoff.json"
TASK = next(Path("Tasks").glob("Task-*--13533EC8/task.json"))
ASSIGNMENT = "baseline-worker-g2"
MANAGER = "HUMAN-READABLE-MANAGER-G2"
ACTOR = "/root/human_readable_manager_g2/baseline_revalidate"
EXPECTED = "2367d4ebf846943fc5aadf4411eec2082ec9eaffbf3be7996a1723d8e5fac768"
COLLAB = Path(".agents/skills/collaborate/scripts/collaborate.py")
seen = {}

def identity(info):
    return info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns, info.st_ctime_ns

def measured(path):
    path = Path(path)
    if path in seen:
        return seen[path]
    with path.open("rb") as stream:
        before = os.fstat(stream.fileno())
        assert stat.S_ISREG(before.st_mode)
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
        assert identity(before) == identity(os.fstat(stream.fileno())) == identity(path.stat()), path
    result = {"path": path.as_posix(), "sha256": digest, "bytes": before.st_size}
    seen[path] = result
    return result

def load(path):
    return json.loads(Path(path).read_bytes())

def brief(row):
    return {key: row[key] for key in ("path", "sha256")}

def verify(row):
    result = measured(row["path"])
    assert result["sha256"] == row["sha256"], f"digest changed: {row['path']}"
    if "bytes" in row:
        assert result["bytes"] == row["bytes"], row["path"]
    return result

def save(name, data):
    path = WORK / name
    encoded = (json.dumps(data, ensure_ascii=True, sort_keys=True, indent=2) + "\n").encode()
    assert len(encoded) <= 250000, path
    if path.exists():
        assert path.read_bytes() == encoded, f"evidence already differs: {path}"
    else:
        with path.open("xb") as stream:
            stream.write(encoded)
    return measured(path)

def command(argv):
    return subprocess.run(argv, check=True, capture_output=True, timeout=30).stdout

task_ref = measured(TASK)
task = load(TASK)
o = task["orchestration"]
a = o["assignments"][ASSIGNMENT]
assert o["generation"] == a["generation"] == 2
assert o["manager_id"] == MANAGER and o["stage"] == a["state"] == "active"
assert a["native_id"] == ACTOR and a["native_receipt"] and a["role_reads"]
assert a["baseline"] == EXPECTED and a["fit"]["writes"] == [WORK.as_posix()]
assert a["settings"] == o["settings"] and a["settings"]["mode"] == "verified_inheritance"
assert a["input_receipt"] and a["observations"]
bound = [verify(ref) for ref in a["context"]]
baseline = load(bound[0]["path"])
assert bound[0]["sha256"] == EXPECTED and baseline["inputs"] == list(map(brief, bound[1:]))
for assignment in (a, o["assignments"][MANAGER]):
    role = assignment["role"]
    for file_key, digest_key in (("agents_path", "agents_sha256"), ("role_path", "role_sha256")):
        assert measured(role[file_key])["sha256"] == role[digest_key] == assignment["role_reads"][digest_key]
    verify(role["catalog"])
for item in a["runtime"]["evidence"] + a["settings"]["evidence"]:
    verify(item)

catalog_argv = [sys.executable, "-B", ".agents/skills/manage-subagent-roles/scripts/role_catalog.py",
                "--repo-root", ".", "list", "--format", "json"]
catalog_raw = command(catalog_argv)
catalog = json.loads(catalog_raw)
assert catalog["index_status"] == "current"
assert catalog == load(a["role"]["catalog"]["path"])
task_argv = [sys.executable, "-B", ".agents/skills/agent-task/scripts/task_state.py",
             "--project-root", ".", "validate", task["task_id"]]
task_validation = json.loads(command(task_argv))
assert task_validation["status"] == "valid" and task_validation["revision_after"] == task["revision"]
assert identity(TASK.stat())[2] == task_ref["bytes"]
provenance = save("native-task-binding.json", {
    "task_source": task_ref, "revision": task["revision"], "task": task["task_id"],
    "execution": o["execution_id"], "generation": o["generation"],
    "manager": o["assignments"][MANAGER]["native_receipt"],
    "manager_role_reads": o["assignments"][MANAGER]["role_reads"],
    "worker_native_receipt": a["native_receipt"], "worker_role_reads": a["role_reads"],
    "worker_input_receipt": a["input_receipt"], "native_observations": a["observations"],
    "settings": a["settings"], "live_role_catalog": brief(a["role"]["catalog"]),
    "fresh_role_catalog_command": catalog_argv,
    "bound_inputs": bound, "validation_command": task_argv, "validation": task_validation,
    "installed_reads": [measured(p) for p in (
        "SOUL.md", "AGENTS.md", "ROLE.md", "SPECS.md",
        "Policies/physics-research.md", "Policies/physics-publication.md",
        ".agents/skills/communication/SKILL.md", ".agents/skills/collaborate/SKILL.md",
    )],
})

handoff = load(HANDOFF)
old_baseline = load(OLD / "baseline.json")
leaves = handoff["worker"]["changes"]
assert len(leaves) == 445 and len({r["path"] for r in leaves}) == len(leaves)
assert {Path(r["path"]) for r in leaves} == {p for p in OLD.rglob("*") if p.is_file() and not p.is_symlink()}
for leaf in leaves:
    assert Path(leaf["path"]).is_relative_to(OLD)
    verify(leaf)
verify(handoff["worker"]["registered_inventory"])
old_index = verify(old_baseline["inventory"])
inventory = load(old_index["path"])
assert len(inventory["indexes"]) == 10
for row in inventory["indexes"]:
    verify(row)

plan = load(bound[2]["path"])
assert plan["plan_id"] == "PLAN-20261115-1065D00E" and plan["revision"] == 2
source_rows = []
for row in plan["sources"]:
    if row["digest"] is None:
        source_rows.append({"source_id": row["source_id"], "kind": row["kind"], "status": "historical provenance without file digest"})
        continue
    path = Path(row["locator"]).relative_to(Path.cwd())
    result = verify({"path": str(path), "sha256": row["digest"].removeprefix("sha256:")})
    source_rows.append({"source_id": row["source_id"], "kind": row["kind"], "status": "matching", **result})
sources = save("current-plan-source-refs.json", source_rows)
assert sum(row["status"] == "matching" for row in source_rows) == 38

typst = load(OLD / "typst-content/index.json")
lean = load(OLD / "lean-declarations/index.json")
family = load(OLD / "family/index.json")
pdfs = load(OLD / "family/pdf-bytes.json")
assert len(family["members"]) == len(pdfs) == 9
writing = load(OLD / "writing-edition.json")
boriginal = [row["canonical"] for row in pdfs if row["canonical"]["bytes"] > 250000]
pdf_refs = [verify(row[key]) for row in pdfs for key in ("canonical", "original", "predecessor", "accepted_pdf")]
assert all(row[key]["matches"] for row in pdfs for key in ("canonical", "original", "predecessor", "accepted_pdf"))
protected = [verify(item["file"]) for item in typst["files"]]
protected += [verify(item) for item in lean["sources"] + lean["toolchain"] + typst["historical_shared_files"]]
protected += [verify(typst["native_bibliography"]), verify(family["source"])]
limits = load(OLD / "owner-limits.json")
owner_sources = [verify(value["source"]) for value in limits["owner_source_anchors"].values()]
owner_sources += [verify(ref) for ref in limits["stored_capacity_policies"]]
protection = save("current-protected-byte-checks.json", {
    "retained_handoff": measured(HANDOFF), "retained_inventory_index": old_index,
    "retained_leaves": len(leaves), "retained_leaf_bytes": sum(row["bytes"] for row in leaves),
    "typst_units": sum(item["units"] for item in typst["files"]),
    "lean_declarations": sum(len(load(ref["path"])) for ref in lean["declaration_leaves"]),
    "matched_scientific_sources": protected,
    "matched_pdf_refs": pdf_refs, "direct_evidence_oversized_canonical_pdf": boriginal,
    "retained_writing_edition": measured(OLD / "writing-edition.json"),
    "retained_owner_limits": measured(OLD / "owner-limits.json"),
    "current_owner_source_matches": owner_sources,
})

worktree = load(OLD / "worktree/index.json")
old_rows = {}
def row_key(row):
    return row["path"], row["status_record"], row.get("prior_path")

for shard in worktree["shards"]:
    for row in load(shard["path"]):
        old_rows[row_key(row)] = row
assert len(old_rows) == worktree["entries"]
git_raw = command(worktree["command"])
tokens = iter(git_raw.split(b"\0"))
current_rows = {}
for row in tokens:
    if not row:
        continue
    kind = chr(row[0])
    if kind in ("?", "!"):
        metadata, path = row[:2], row[2:]
    else:
        split = row.split(b" ", {"1": 8, "2": 9, "u": 10}[kind])
        metadata, path = b" ".join(split[:-1]), split[-1]
    result = {"path": os.fsdecode(path), "status_record": metadata.decode("ascii"), "kind": kind}
    if kind == "2":
        result["prior_path"] = os.fsdecode(next(tokens))
    current_rows[row_key(result)] = result

def execution_related(name):
    return (name == "Tasks/INDEX.md" or Path(name).is_relative_to(TASK.parent)
            or Path(name).is_relative_to(WORK_ROOT))

added = [v for k, v in current_rows.items() if k not in old_rows]
removed = [v for k, v in old_rows.items() if k not in current_rows]
deltas = {}
for kind, rows in (("added", added), ("removed", removed)):
    deltas[kind] = [save(f"worktree-{kind}-{i // 250:03d}.json", rows[i:i+250])
                    for i in range(0, len(rows), 250)]
worktree_ref = save("worktree-delta.json", {
    "command": worktree["command"], "retained": measured(OLD / "worktree/index.json"),
    "comparison": "Apply the exact removed and added metadata rows to the retained shards. The record reports Git status metadata. Selected scientific bytes are checked in their own evidence.",
    "head_current": command(["git", "--no-optional-locks", "rev-parse", "HEAD"]).decode().strip(),
    "head_retained": worktree["head"], "entries": len(current_rows),
    "kinds": dict(Counter(row["kind"] for row in current_rows.values())),
    "raw_nul_record_sha256": hashlib.sha256(git_raw).hexdigest(), "deltas": deltas,
    "added_entries": len(added), "removed_entries": len(removed),
    "outside_current_execution": [row["path"] for row in added + removed if not execution_related(row["path"])],
})

retained_runtime = load(OLD / "runtime-check.json")
runtime_root = verify(retained_runtime["runtime_ref"])
runtime_nodes = {key: verify(ref) for key, ref in retained_runtime["selected_profile_refs"].items()}
native_profile = load(runtime_nodes["native_profile"]["path"])
root_profile_refs = {name: verify(native_profile[name])
                     for name in ("runner", "source_records", "runtime_inventory", "selection")}
binary_checks = {tool: verify(ref) for tool, ref in native_profile["tools"].items() if tool != "sandbox"}
host = {field: getattr(platform, method)() for field, method in (
    ("system", "system"), ("release", "release"), ("machine", "machine"), ("python", "python_version"))}
assert host == retained_runtime["host"]

retained_deltas = load(OLD / "delivery-implementation-deltas.json")
for item in retained_deltas:
    verify(item["delivery_record"])
    for row in item["live_implementation_digest_changes"]:
        assert measured(row["recorded"]["path"])["sha256"] == row["current_sha256"]
freshness = load(OLD / "delivery-freshness-details.json")
fresh_check = []
for item in freshness:
    for key in ("manifest", "pdf", "record"):
        verify(item["delivery"][key])
    fresh_check.append({"target": measured(item["manifest"]), "outcome": item["outcome"]})
assert [item["outcome"]["status"] for item in fresh_check] == ["stale_or_blocked", "historical"]

sys.path.insert(0, str(Path("tools/physics").resolve()))
from source_records import RecordError, admitted_scope, task_record

binding = {"task_path": TASK.as_posix(), "assignment": ASSIGNMENT, "actor": ACTOR,
           "execution": o["execution_id"], "generation": 2}
assert task_record(binding)["revision"] == task["revision"]
try:
    scope = admitted_scope(binding)
except RecordError as exc:
    owner_admission = {"status": "rejected", "code": str(exc)}
else:
    owner_admission = {"status": "admitted", "scope": str(scope)}

runtime_ref = save("runtime-freshness-revalidation.json", {
    "selected_host": host, "reopened_runtime_root": runtime_root,
    "reopened_profile_and_qualification_refs": runtime_nodes,
    "reopened_profile_source_refs": root_profile_refs,
    "reopened_native_runtime_binary_digests": binary_checks,
    "retained_full_profile_read": measured(OLD / "runtime-check.json"),
    "prior_delivery_outcomes": fresh_check,
    "retained_delivery_implementation_comparison": measured(OLD / "delivery-implementation-deltas.json"),
    "current_deltas_rechecked": True, "live_task_provider_read": "passed",
    "current_assignment_physics_output_admission": owner_admission,
    "binding": binding,
    "scope": "Reopened bound profiles, qualification records, owner implementation and binary identities. The full pure qualification replay and freshness reads retain their earlier attribution. No new build, runtime inventory execution or layout observation was required for this inventory assignment.",
    "consequence": "Historical delivery and the stale projector require fresh admitted evidence before a new edition is represented as current."
})
save("revalidation-checks.json", {
    "provenance": provenance, "current_plan_source_refs": sources,
    "preservation": protection, "worktree_delta": worktree_ref,
    "runtime_freshness": runtime_ref,
})
print(json.dumps({"task_revision": task["revision"], "matched_leaves": len(leaves), "pdf_matches": len(pdf_refs), "worktree_entries": len(current_rows), "worktree_outside_changes": sum(not execution_related(row["path"]) for row in added + removed), "physics_scope": owner_admission}))
