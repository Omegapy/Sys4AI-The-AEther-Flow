"""Current finite apply packet inspection; no installed or native invocation."""
from team import *
from pathlib import Path
import os
import stat
import time

R8 = ROOT / "Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-RUNTIME/four-module-adoption-v1"
R7 = R8.parent / "four-module-runtime-r7"
V5 = R8.parent / "dependency-runtime-v5"
seen = {}
started = time.monotonic()


def verify(item):
    path = Path(item["path"])
    path = path if path.is_absolute() else ROOT / path
    metadata = path.lstat()
    assert path.resolve() == path and stat.S_ISREG(metadata.st_mode) and metadata.st_nlink == 1
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    assert digest == item["sha256"], str(path)
    assert "bytes" not in item or item["bytes"] == metadata.st_size
    seen[str(path)] = dict(path=str(path), sha256=digest, bytes=metadata.st_size)
    return path


def exact(path, expected):
    item = ref(path)
    assert item["sha256"] == expected
    verify(item)
    return json.loads(path.read_bytes())


current = state()
task_ref = ref(TASKDIR / "task.json")
assert current["revision"] == 1230
assert task_ref["sha256"] == "8e9db4bb0a2ed651004e87c0ffe5ba1770596a0ca56e4f7e524abf2a29039777"
assert current["status"] == "open" and current["orchestration"]["stage"] == "active"
assert current["orchestration"]["writer"] == "/root/migration_manager_g5"
assignment = current["orchestration"]["assignments"]["G5-RUNTIME"]
assert assignment["state"] == "active" and assignment["round"] == 8
assert assignment["native_id"] == "/root/migration_manager_g5/runtime_revalidation"
packet = exact(R8 / "apply-preparation-packet.json", "232e42aec6b5a4db5350677bf5c5d1b83ba9f832006c0d9c6aaab32e63074d8e")
manifest = exact(R8 / "adoption-operation-manifest.json", "117978514ba40ac8aab215873fe6baa64559424879d0653daf14463aa7dbe717")
terminal = exact(R8 / "apply-preparation-outer-terminal.json", "9315908c8899f509ed465ee80db5aae8291f32f187f63dacd6a1cfbc56c380ec")
assert terminal["actual_authoring_exit_code"] == 0
assert terminal["authoring_tool_returns"]["terminal"]["chunk_id"] == "bd5b6f"
assert terminal["authoring_tool_returns"]["terminal"]["exit_code"] == 0
assert "session_id" not in terminal["authoring_tool_returns"]["terminal"]
assert terminal["actual_authoring_writer_pid"] == 87073 and terminal["writer_pid"] == 87121
assert terminal["installed_or_native_invocation"] is False
for item in packet.values():
    if isinstance(item, dict) and "path" in item and "sha256" in item:
        verify(item)
for item in manifest["immutable_inputs"]:
    verify(item)
bindings = json.loads(verify(manifest["file_bindings"]).read_bytes())
data = json.loads(verify(manifest["publisher_data"]).read_bytes())
publisher_manifest = json.loads(verify(manifest["publisher_manifest"]).read_bytes())
for item in bindings["pinned_files"] + publisher_manifest["immutable_inputs"]:
    verify(item)
assert len(bindings["pinned_files"]) == 344
assert manifest["binding"] == publisher_manifest["binding"]
assert manifest["task_sha256"] == task_ref["sha256"]
assert bindings["task"] == task_ref and packet["current_task"] == task_ref
assert ref(R8 / "adoption_supervisor.py")["sha256"] == "dc6ca70746e6fa40f0b25af0f20c4c243536c119d943abcecbd4c4b30c1d305e"
old_source = (V5 / "adoption_supervisor.py").read_text()
assert hashlib.sha256(old_source.encode()).hexdigest() == "d19ffcf35e7263024c86833076a4f71385c406f425f10cf2c0a8a6e774cd3ba8"
old = "result.get('cache_additions')==20355 and result.get('record_additions')==63"
new = "result.get('cache_additions')==4410 and result.get('record_additions')==69"
assert old_source.count(old) == 1
assert (R8 / "adoption_supervisor.py").read_text() == old_source.replace(old, new)

material = json.loads((BASE / "runtime-four-module-adoption-r8-material-inputs.json").read_bytes())
assert assignment["context"] == material["context"]
assert assignment["fit"]["writes"] == material["fit"]["writes"] and len(assignment["fit"]["writes"]) == 482
assert len(data["cache_additions"]) == 4410 and len(data["record_additions"]) == 69
assert len(data["new_directories"]) == 87
writes = set(data["authorized_destinations"])
assert len(writes) == len(data["authorized_destinations"]) == 4569
assert set(bindings["write_destinations"]) == writes
assert all(any(name == scope or name.startswith(scope + "/") for scope in assignment["fit"]["writes"]) for name in writes)
assert data["runtime_inputs"]["destination"] not in {row["path"] for row in bindings["pinned_files"]}
assert ref(ROOT / data["runtime_inputs"]["destination"])["sha256"] == data["runtime_inputs"]["preimage"]["sha256"]
for name in writes - {data["runtime_inputs"]["destination"]}:
    assert not os.path.lexists(ROOT / name), name
for row in data["parents"]:
    metadata = (ROOT / row["path"]).lstat()
    assert stat.S_ISDIR(metadata.st_mode)
    assert (metadata.st_dev, metadata.st_ino, stat.S_IMODE(metadata.st_mode)) == (
        row["device"], row["inode"], row["mode"]), row["path"]

# Reconstruct the complete policy from independently checked exact source sets.
python = Path(manifest["publisher_argv"][0])
framework = python.parents[4]
trees = [ROOT / group["root"] for group in data["inventory_initial"]]
trees += [R7 / "extraction/collection", framework, Path("/System/Library"), Path("/usr/lib")]
assert bindings["read_subtrees"] == [str(path) for path in trees]
files = {ROOT / row["path"] for row in bindings["pinned_files"]}
files |= {TASKDIR / "task.json", Path(manifest["release_path"]), python, framework / "Python", ROOT / ".venv/pyvenv.cfg"}
files |= {ROOT / row["source"] for row in data["record_additions"]}
files |= {ROOT / data["runtime_inputs"]["source"], ROOT / data["runtime_inputs"]["preimage_source"]}
under_tree = lambda path: any(path == tree or path.is_relative_to(tree) for tree in trees)
ancestors = {parent for path in files | {ROOT / name for name in writes} | set(trees)
             for parent in path.parents if not under_tree(parent)}
files = {path for path in files if not under_tree(path)}
assert bindings["read_literal_files"] == [str(path) for path in sorted(files)]
assert bindings["read_literal_ancestors"] == [str(path) for path in sorted(ancestors)]
expected = ["(version 1)", "(deny default)", "(deny file-link file-clone)", "(allow sysctl-read)",
            "(allow process-exec (literal " + json.dumps(str(python)) + "))"]
expected += ["(allow file-read* (subpath " + json.dumps(str(path)) + "))" for path in sorted(trees)]
expected += ["(allow file-read* (literal " + json.dumps(str(path)) + "))" for path in sorted(files | ancestors)]
for package in ("mathlib", "plausible", "LeanSearchClient", "importGraph", "proofwidgets", "aesop", "Qq", "batteries", "Cli"):
    expected.append("(deny file-read-data (subpath " + json.dumps(str(ROOT / "aether-flow-ontology/lean/.lake/packages" / package / ".git")) + "))")
expected += ["(allow file-read* (literal " + json.dumps(path) + "))" for path in ("/dev/null", "/dev/random", "/dev/urandom")]
expected.append('(allow file-write-data (literal "/dev/null"))')
clauses = verify(bindings["write_clauses"]).read_text().splitlines()
assert len(clauses) == 6
policy = verify(manifest["policy"]).read_text()
assert policy == "\n".join(expected + clauses) + "\n"
assert [line for line in policy.splitlines() if "file-write" in line] == [expected[-1]] + clauses
verify(bindings["write_language_proof"])
assert manifest["limits"] == packet["limits"] == {
    "apply_seconds": 600, "sampled_rss_bytes": 4294967296, "observed_processes": 16,
    "diagnostic_bytes": 65536, "new_operation_bytes": 2147483648, "new_entries": 65536,
    "journal_bytes": 134217728, "cleanup_seconds": 5}
assert manifest["environment"]["HOME"] == os.environ["HOME"] == "/Users/alex.omegapy"
assert manifest["native_output_ceiling_preserved"] == 2000000000
output = ROOT / manifest["output_root"]
release_path = Path(manifest["release_path"])
assert not os.path.lexists(output) and not os.path.lexists(release_path)
assert release_path == BASE / "runtime-four-module-adoption-r8-apply-release.json"
assert output == R8 / "apply-attempt1"
for key in ("TMPDIR", "XDG_CACHE_HOME", "XDG_CONFIG_HOME", "XDG_STATE_HOME"):
    assert manifest["environment"][key] == str(output)
assert manifest["publisher_argv"] == [str(python), "-I", "-S", "-B",
    str(ROOT / manifest["publisher"]["path"]), "apply", str(ROOT / manifest["publisher_manifest"]["path"])]
assert packet["budget"]["conservative_bytes"] < manifest["limits"]["new_operation_bytes"]
assert packet["budget"]["conservative_entries"] < manifest["limits"]["new_entries"]
process = subprocess.run(["/bin/ps", "-p", "87073,87121", "-o", "pid=,ppid=,command="], capture_output=True, text=True)
assert process.returncode == 1 and process.stdout == ""
assert ref(TASKDIR / "task.json") == task_ref

report = dict(status="passed_pre_execution_packet_inspection", task=task_ref,
    packet=ref(R8 / "apply-preparation-packet.json"), operation_manifest=ref(R8 / "adoption-operation-manifest.json"),
    authoring_terminal=ref(R8 / "apply-preparation-outer-terminal.json"),
    actual_receipt_writer_terminal=dict(source="same runtime native mailbox", session=18657, pid=87121, chunk_id="a20c66", exit_code=0),
    writer_absence=dict(argv=process.args, returncode=process.returncode, stdout=process.stdout, stderr=process.stderr),
    checks=dict(supervisor_delta="only4410/69 expected counts", complete_composed_policy_exact=True,
                byte_identical_six_R7_write_clauses=True, full_finite_proof_retained=True,
                exact_4569_destinations=True, exact_482_envelopes=True, preexisting_parents=len(data["parents"]),
                all_new_destinations_absent=True, live_pointer_exact_preimage=True,
                pinned_current_files=len(bindings["pinned_files"]), current_task_unchanged=True,
                human_native_ceiling_preserved=2000000000, publisher_unchanged=True),
    references=list(seen.values()), reference_count=len(seen),
    reference_bytes=sum(row["bytes"] for row in seen.values()), mismatches=[],
    source_reads=["ddc171 complete packet", "e187c2 complete exact diff", "ece51e and399b83 complete supervisor",
                  "d99ad9 complete manifest", "bd7fc7 complete outer terminal", "ad2ae1 and721545 complete generator"],
    limits="No installed/native operation, policy compilation, prior fixture or full runtime preservation replay. Actual apply fit, installed result and four-import compatibility remain pending.",
    seconds=time.monotonic()-started)
path = BASE / "runtime-four-module-adoption-r8-apply-inspection.json"
with path.open("x") as stream:
    json.dump(report, stream, indent=2); stream.write("\n")
print(json.dumps(dict(inspection=ref(path), references=len(seen), bytes=report["reference_bytes"], result=report["status"])), flush=True)
