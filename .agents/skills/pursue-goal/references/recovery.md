# Existing owner calls and recovery

Read the [Compact English policy](../../../../Policies/agent-markdown.md), [delegated decisions](owner-integration.md) and the selected owner's contract before work. Keep native observation, owner authority and goal state current at each operation.

## Bound owner calls

The protected host uses `goal_owner_bridge.delegated(store, reference, observe=..., verify=...)` around the existing owner call. `observe(store, reference, call)` supplies an actual current `ActorObservation`. `verify(store, reference, call, checks, details)` returns true after it reopens each named prerequisite through its owner. Use actual verified native receipts, exact applicable scientific and independent verdicts, and current owner readback. A caller-supplied string or shaped file is insufficient. The bridge has no CLI actor enrollment.

Call `create_call(owner, operation, arguments, catalog)` for creation. The owner assigns the native ID. Use `existing_call(owner, operation, target_id, path, revision, sha256, arguments, paths=...)` otherwise. Each owner independently resolves the same arguments and current target while holding its lock. Reserve with goal authority before dispatch. Reconcile the actual canonical result after the call.

| Owner and operation | Arguments | Current target and additional paths |
| --- | --- | --- |
| `trd/create` | Exact `title` and `body` object | Create identity under `TRDs` |
| `trd/update` | Exact title or body patch | TRD document and `TRDs/INDEX.md` |
| `trd/set-status` | `status`, `reason` | TRD document and `TRDs/INDEX.md` |
| `plan/create` | Exact plan input object | Create identity under the selected plan catalog |
| `plan/set-status` | `status`, `reason` | Canonical plan, its directory and catalog `INDEX.md` |
| `plan/update` | Exact owner input | Same plan target and paths |
| `plan/update-phase` | `phase_id`, `input` | Same plan target and paths |
| `plan/update-task` | `task_id`, `input` | Same plan target and paths |
| `plan/record-evidence` | `target_id`, `input` | Same plan target and paths |
| `task/new` | Exact Task input | Create identity under `Tasks` |
| `task/manager-reserve`, `task/manager-receipt`, `task/manager-activate` | Exact `event` and `response` object | `task.json`, its directory and `Tasks/INDEX.md` |

Plan creation, readiness and execution reopen the exact current approved TRD. Every delegated plan write verifies the current steward. Completion also verifies current Task completion, scientific review, an independent plan assessment and all applicable local publication and selected remote delivery receipts. A receipt for one gate cannot satisfy another. Use the [delegated Task entry](../../task/references/goal-entry.md) for bootstrap. Retain ordinary Task manager authority after activation.

## Recover the original effect

1. Reopen canonical owner state, actual native status, current lock metadata and durable transaction evidence. Select an observed disposition. Stop dependent writes while the effect or writer remains uncertain. Keep the old owner receipts and the original goal operation pending.
2. Build the current recovery call under the exact mandate grant. If the same owner must repair an admitted or partial original, use `goal_recovery.reserve_recovery` with the original decision, current goal revision and digest, actual actor, exact call and current evidence. Enter the owner with `delegated(..., recovering=True)`. A repair links to the original operation and can open its own commit window once.
3. Reopen the repair and attach its exact owner receipt through `reconcile_recovery`. Reopen and reconcile the original effect separately. Unknown or partial outcomes keep the current lineage and hold dependent work.

| Owner route | Required evidence | Effect |
| --- | --- | --- |
| TRD `Store.reindex(recovery=...)` with `lock_proof` | `goal_recovery.inspect_lock` using `Store.goal_lock_transaction` | Release the exact catalog lock and retain its owner bytes |
| Plan `reconcile` with `remove_abandoned_lock`, `scope`, `token`, `lock_proof` | `goal_recovery.inspect_lock` using the plan owner's `goal_lock_transaction` | Release the exact catalog or selected plan lock and retain its owner bytes |
| Task `reconcile` with `remove-lock`, `lock_name`, `expected_owner`, `lock_proof` and current actor binding where applicable | `goal_recovery.inspect_lock` using the Task owner's `goal_lock_transaction` | Release the exact lock and preserve the existing Task transaction or receipt |
| Task `reconcile` with `transaction`, `operation_id`, `intent_sha256` and current actor binding | Exact current schema-2 intent, delegated acquisition record, Task and writer evidence | Reconcile through the original owner transaction |
| TRD `Store.reindex(recovery=...)` with `original`, `document_id`, `document_sha256`, `index_sha256` | Exact canonical document and index preimage | Repair only `TRDs/INDEX.md` |
| Plan `rebuild-projections` or `reindex` with `--goal-repair-input` | Exact `original`, `plan_id`, `revision`, `sha256`, `scope` and generated `preimages` path-to-hash map | Repair the selected plan projections or catalog index |

Use `recover-lock`, `recover-transaction` and `recover-projections` respectively. A lock call targets its exact `owner.json` digest and containing lock directory. Use the lock identity `trd-catalog-lock`, `plan-catalog-lock`, the selected plan ID or Task lock name. For projection repair, include null preimages for missing generated files. The owner keeps canonical state intact.

Acquire and release locks under the owner's serialized filesystem gate on supported Linux and Darwin hosts. A recoverable lock has exact owner bytes, the same directory identity, an acquisition record with actual boot and process-start data, a currently absent PID and reviewed transaction disposition. Changed, live, foreign, unknown or legacy owners stay held. The owner's atomic release retains exact metadata when final sync is uncertain. Keep separate ordinary procedures for unsupported temporary and released residues. Leave Git index and delivery recovery with the commit coordinator.
