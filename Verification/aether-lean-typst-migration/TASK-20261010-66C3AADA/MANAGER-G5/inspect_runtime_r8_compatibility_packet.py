"""Finite metadata reconstruction for the single separate compatibility operation."""
from team import *
from pathlib import Path
import os

stage = ROOT / "Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-RUNTIME/four-module-adoption-v1"
r7 = stage.parent / "four-module-runtime-r7"
checked = {}


def verify(item):
    path = Path(item["path"])
    path = path if path.is_absolute() else ROOT / path
    raw = path.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == item["sha256"], str(path)
    assert "bytes" not in item or len(raw) == item["bytes"]
    checked[str(path)] = dict(path=str(path), sha256=item["sha256"], bytes=len(raw))
    return raw


def exact(path, digest):
    item = ref(path)
    assert item["sha256"] == digest
    return json.loads(verify(item))


packet = exact(stage / "compatibility-preparation-packet.json", "790eb87523e34c8eb68539953fb128a82f792b84ce94395e5199b6275130b249")
manifest = exact(stage / "offline-compatibility-manifest.json", "ea95c22efae9e4ba6da4ae48ba5da3a10b35ecd2d262a3c2f435923f0d804335")
terminal = exact(stage / "compatibility-preparation-outer-terminal.json", "b3b6cc620c25653acacb4d99fea43c141a1770484adbed5aee214ec3233bcabf")
assert terminal["actual_writer_pid"] == 88444 and terminal["actual_exit_code"] == 0
assert terminal["authoring_tool_returns"]["terminal"]["chunk_id"] == "43141a"
assert terminal["authoring_tool_returns"]["terminal"]["exit_code"] == 0
assert "session_id" not in terminal["authoring_tool_returns"]["terminal"]
assert terminal["all_subprocesses_terminal"] and not terminal["compatibility_native_invoked"]
for item in manifest["immutable_inputs"]:
    verify(item)
assert len(manifest["immutable_inputs"]) == 120
snapshot = json.loads(verify(manifest["source_snapshot"]))
support = json.loads(verify(manifest["additional_support_library_inputs"]))
fixed = json.loads(verify(ref(r7 / "installation/future-offline-compatibility.json")))
assert manifest["source_snapshot"] in manifest["immutable_inputs"]
assert all(row in manifest["immutable_inputs"] for row in support["files"])
source = verify(manifest["exact_source"]).decode()
assert source == "".join("import " + name + "\n" for name in fixed["selected_roots"])
old = verify(packet["supervision_basis"]).decode()
assert old.count("'offline-two-imports'") == 1
assert verify(packet["supervisor"]).decode() == old.replace("'offline-two-imports'", "'offline-four-imports'")
verify(packet["source_diff"])
inventory = json.loads(verify(manifest["installed_inventory"]))
sysroot = Path(fixed["environment"]["LEAN_SYSROOT"])
library_roots = [sysroot / "lib", *map(Path, fixed["environment"]["LEAN_PATH"].split(":"))]
rows = {}
shard_paths = []
for group in inventory["roots"]:
    if group["root"] not in (str(sysroot.relative_to(ROOT)), "aether-flow-ontology/lean/.lake/packages"):
        continue
    for item in group["shards"]:
        text = verify(item).decode()
        shard_paths.append(str(ROOT / item["path"]))
        for line in text.splitlines():
            digest, size, kind, name = line.split("\t", 3)
            assert name not in rows
            rows[name] = dict(path=name, sha256=digest, bytes=int(size), kind=kind)
assert len(shard_paths) == 88
assert set(shard_paths) == {row["path"] for row in snapshot["authenticated_shards"]}
rule = fixed["dependency_input_selection"]
relative = sorted((row for name, row in rows.items() if name == rule["exact_additional_path"]
                   or any(name.startswith(prefix) for prefix in rule["exact_prefixes"])), key=lambda row: row["path"])
assert len(relative) == 53313 and sum(row["bytes"] for row in relative) == 4956325003
canonical_digest = hashlib.sha256(json.dumps(relative, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
assert canonical_digest == rule["sorted_canonical_row_sha256"] == "46d8a07d31051c1f1d0d2ed1228cf1ba47c51c24713fc1b2441c709076f0ee80"
expected = [dict(row, path=str(ROOT / row["path"])) for row in relative]
assert snapshot["files"] == expected and snapshot["symlinks"] == []
selected_paths = {row["path"] for row in expected}
support_expected = sorted((dict(row, path=str(ROOT / name)) for name, row in rows.items()
                           if (ROOT / name).is_relative_to(sysroot / "lib")
                           and str(ROOT / name) not in selected_paths), key=lambda row: row["path"])
assert support["files"] == support_expected and len(support_expected) == 9
assert sum(row["bytes"] for row in support_expected) == 148714494
lean = Path(fixed["argv"][0])
assert {str(ROOT / name) for name in rows if ROOT / name == lean or
        any((ROOT / name).is_relative_to(tree) for tree in library_roots)} == selected_paths | {row["path"] for row in support_expected}
assert len(manifest["operations"]) == 1
operation = manifest["operations"][0]
assert operation["id"] == "offline-four-imports" and operation["expected_exit"] == 0
for key in ("argv", "cwd", "environment", "limits"):
    assert operation[key] == fixed[key]
assert operation["limits"] == dict(seconds=300, rss_bytes=4294967296, processes=16,
                                  diagnostic_bytes=65536, output_bytes=16777216, entries=4096)
work = Path(operation["output_root"])
assert work == stage / "compatibility" and not os.path.lexists(work)
assert operation["cwd"] == str(work) and operation["result_path"] == str(work / "unused-result.json")
assert operation["environment"]["HOME"] == os.environ["HOME"] == manifest["preserved_home"]
read_roots = library_roots + [Path("/System/Library"), Path("/usr/lib")]
literals = {Path(manifest["exact_source"]["path"]), lean}
ancestors = {parent for target in literals | set(read_roots) | {work} for parent in target.parents
             if not any(parent == tree or parent.is_relative_to(tree) for tree in read_roots)}
lines = ["(version 1)", "(deny default)", "(deny file-link file-clone)", "(allow sysctl-read)",
         "(allow process-exec (literal " + json.dumps(str(lean)) + "))"]
lines += ["(allow file-read* (subpath " + json.dumps(str(path)) + "))" for path in read_roots]
lines += ["(allow file-read* (literal " + json.dumps(str(path)) + "))" for path in sorted(literals | ancestors)]
lines += ["(allow file-read* file-write* (subpath " + json.dumps(str(work)) + "))"]
lines += ["(allow file-read* (literal " + json.dumps(path) + "))" for path in ("/dev/null", "/dev/random", "/dev/urandom")]
lines += ['(allow file-write-data (literal "/dev/null"))']
assert verify(operation["policy"]).decode() == "\n".join(lines) + "\n"
current = state()
assert current["revision"] == 1230 and current["orchestration"]["writer"] == "/root/migration_manager_g5"
assert current["orchestration"]["assignments"]["G5-RUNTIME"]["state"] == "active"
assert ref(TASKDIR / "task.json")["sha256"] == manifest["task_sha256"]
assert manifest["binding"] == json.loads((stage / "adoption-operation-manifest.json").read_bytes())["binding"]
release = Path(manifest["expected_release_path"])
assert release == BASE / "runtime-four-module-adoption-r8-compatibility-release.json" and not release.exists()
observation = json.loads(verify(manifest["actual_adoption"]))
assert observation["passed"] and observation["coherent_publisher_commit"]
assert manifest["native_output_ceiling_preserved"] == 2000000000
report = dict(status="passed_exact_compatibility_pre_execution_inspection",
    task=ref(TASKDIR / "task.json"), manifest=ref(stage / "offline-compatibility-manifest.json"),
    packet=ref(stage / "compatibility-preparation-packet.json"),
    author_terminal=ref(stage / "compatibility-preparation-outer-terminal.json"),
    actual_submission_writer_terminal=dict(source="same-runtime-native-mailbox", session=10995, pid=88473, chunk_id="2e3075", exit_code=0),
    installed_inspection=ref(BASE / "runtime-four-module-adoption-r8-installed-inspection.json"),
    exact_selected_rows=53313, exact_selected_bytes=4956325003, exact_R7_row_digest=canonical_digest,
    additional_support_rows=9, additional_support_bytes=148714494, authenticated_shards=88,
    complete_policy_reconstructed=True, snapshot_itself_immutable=True,
    exact_four_imports=True, only_supervisor_change="one operation-id literal",
    reference_count=len(checked), reference_bytes=sum(row["bytes"] for row in checked.values()),
    references=list(checked.values()), mismatches=[],
    reads=["69f140 complete packet", "30f00c complete manifest non-reference fields",
           "0e611a complete generator", "825f40 complete prior supervisor",
           "62ab3b complete one-literal diff and policy", "94360a complete terminal and notice"],
    limitations="Initial manifest reference-array display truncated; all120 references were checked programmatically. No complete53313-library byte rehash, installed traversal, Lean/native operation or qualification was repeated. The actual released operation retains all selected pre/post hashes and terminal requirements.")
path = BASE / "runtime-four-module-adoption-r8-compatibility-inspection.json"
with path.open("x") as stream:
    json.dump(report, stream, indent=2); stream.write("\n")
print(json.dumps(dict(inspection=ref(path), references=len(checked), bytes=report["reference_bytes"], status=report["status"])), flush=True)
