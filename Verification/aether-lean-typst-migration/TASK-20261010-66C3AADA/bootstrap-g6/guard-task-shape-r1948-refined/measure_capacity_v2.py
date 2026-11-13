"""Measure prospective Task sizes without selecting or installing a capacity."""

from datetime import datetime, timezone
from pathlib import Path
import json
import subprocess
import sys
import tempfile

from measure import (CONFIG, ENGINE, GUARD_SHA, HELPER, POLICY,
                     ROOT, STAGE, TASK, config_bytes, encoded,
                     exact, existing, load, make_larger, owner_request, ref, sha)
from verify_owners import put


def worker(root, size, task_sha):
    assert root.is_relative_to(STAGE) and root.name.startswith("guard-size-fixture-")
    sys.path.insert(0, str((root / ENGINE).parent))
    import ontology_guards as guard

    owner = load(root / HELPER, "isolated_selected_task_size_owner")
    task = root / TASK
    initial = task.read_bytes()
    assert sha(initial) == task_sha
    state = json.loads(initial)
    raw, padding = make_larger(owner, state, task.parent, size)
    task.write_bytes(raw)

    def request(selected_root, label):
        value = owner_request(selected_root, label)
        value["expected_revision"] = state["revision"]
        return value

    existing.owner_request = request
    observed = [existing.measure(root, guard, owner, f"SIZE{size}") for _ in range(2)]
    task.write_bytes(initial)
    return {"state_limit": size, "intent_limit": size + 1_000_000,
            "engine": guard.ENGINE_SOURCE_SHA256, "same_history_padding_rows": padding,
            "guard_outcomes": observed}


def trial_edition(root, size, source, old_config, old_policy, old_helper, old_adapters, old_bootstrap):
    policy = json.loads(old_policy)
    policy["exceptions"][0].update(state_max_bytes=size, intent_max_bytes=size + 1_000_000)
    policy_raw = encoded(policy)
    pin = sha(old_policy).encode()
    assert old_helper.count(pin) == 1
    helper = old_helper.replace(pin, sha(policy_raw).encode())
    adapters = json.loads(old_adapters)
    (task_adapter,) = [row for row in adapters["families"]["task"] if row["path"] == HELPER]
    task_adapter["sha256"] = sha(helper)
    config = json.loads(old_config)
    guard_profile = config["profiles"]["guards"]
    operation = f"ONTGUARD-ISOLATED-AETHER-SHAPE-{size}"
    prefix = f"control_records/ontology/guard-bootstrap/{operation}"
    adapter_raw = encoded(adapters)
    adapter_ref = {"path": prefix + "-adapters.json", "sha256": sha(adapter_raw)}
    bootstrap = json.loads(old_bootstrap)
    bootstrap.update(operation_id=operation, adapters=adapter_ref)
    bootstrap["engine"]["sha256"] = sha(source)
    bootstrap_raw = encoded(bootstrap)
    bootstrap_ref = {"path": prefix + "-bootstrap.json", "sha256": sha(bootstrap_raw)}
    guard_profile.update(adapters=adapter_ref, bootstrap=bootstrap_ref)
    for path, raw in [(POLICY, policy_raw), (HELPER, helper), (ENGINE, source),
                      (adapter_ref["path"], adapter_raw), (bootstrap_ref["path"], bootstrap_raw),
                      (CONFIG, config_bytes(config))]:
        put(root, path, raw)
    return {"policy": sha(policy_raw), "helper": sha(helper),
            "adapters": adapter_ref["sha256"], "bootstrap": bootstrap_ref["sha256"]}


def run():
    live = {path: ref(path) for path in (TASK, POLICY, HELPER, ENGINE, CONFIG)}
    assert live[ENGINE]["sha256"] == GUARD_SHA
    proposed = ref(STAGE / "candidate" / ENGINE)
    old_config = exact(live[CONFIG])
    selection = json.loads(old_config)["profiles"]["guards"]
    old_bootstrap = exact(selection["bootstrap"])
    with tempfile.TemporaryDirectory(dir=STAGE, prefix="guard-size-fixture-") as temporary:
        root = Path(temporary).resolve()
        inventory = existing.copy_fixture(root, {"retained_task": live[TASK]},
                                          {"guard_verification_input": json.loads(old_bootstrap)["verification"]})
        observations = []
        for size in (12_000_000, 14_000_000):
            fingerprints = trial_edition(root, size, exact(proposed), old_config,
                                         exact(live[POLICY]), exact(live[HELPER]),
                                         exact(selection["adapters"]), old_bootstrap)
            command = [sys.executable, "-B", "-u", str(Path(__file__)), str(root), str(size), live[TASK]["sha256"]]
            result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, timeout=40)
            if result.returncode:
                raise RuntimeError(result.stderr[-5000:])
            observation = json.loads(result.stdout)
            assert observation["engine"] == proposed["sha256"]
            assert all(row["canonical_bytes"] == size and row["owner_dispatches"] == 0
                       for row in observation["guard_outcomes"])
            observations.append({**observation, "fixture_policy_and_owner_sha256": fingerprints})
    for path in (POLICY, HELPER, ENGINE, CONFIG):
        assert ref(path) == live[path]
    record = {"at": datetime.now(timezone.utc).isoformat(),
              "kind": "isolated_same_history_size_measurement",
              "driver": ref(Path(__file__)), "source_task": live[TASK],
              "candidate": proposed, "inventory": inventory,
              "observations": observations, "installed_writes": 0, "owner_dispatches": 0}
    report = STAGE / "synthetic-size-timing.json"
    with report.open("xb") as stream:
        stream.write(encoded(record))
    print(json.dumps({"evidence": ref(report), "observations": observations}), flush=True)


if __name__ == "__main__":
    if len(sys.argv) == 1:
        run()
    else:
        print(json.dumps(worker(Path(sys.argv[1]), int(sys.argv[2]), sys.argv[3])), flush=True)
