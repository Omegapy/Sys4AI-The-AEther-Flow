# Delegated owner decisions

Read the [goal state contract](goal-contract.md). Apply the [Compact English policy](../../../../Policies/agent-markdown.md) before editing this guidance.

Before preparing, approving or recovering a delegated TRD call, read the
current [TRD owner contract](../../to-trd/references/trd-contract.md).
Read its authority, relevant body rules and lifecycle requirements. Read
its file-safety and recovery rules before choosing a repair.

Before a delegated plan call, read the current
[plan owner contract](../../to-implementation-plan/references/plan-contract.md)
for authority, the selected record and evidence requirements. For status,
evidence or recovery also read the applicable
[lifecycle and recovery rules](../../to-implementation-plan/references/lifecycle-and-recovery.md).

Give each assigned document author or independent assessor the exact current
owner references and digests for its decision. Require those reads before
drafting or deciding. A protected delegated call uses the admitted goal
mandate. Ordinary skill entry retains its explicit user trigger.

## Bind the call

The goal manager uses `goal_authority.reserve_decision(store, goal_id, expected_revision, expected_sha256, actor=..., call=..., evidence=..., rationale=...)`. It returns a reference with exactly `goal_id`, `operation_id`, and `decision_sha256`. The immutable decision binds the project, mandate reference and revision, current actor and generation, session digest, goal cycle and stage, normalized call, evidence, and rationale. The goal store records the intent before dispatch.

Use `goal_authority.owner_call(owner, operation, target, arguments, paths, destination=None)` to normalize the exact owner request. The result binds:

- Owner and operation literals of the applicable owner route.
- Target `{id, path, revision, sha256}`. Use a project-relative path and exact bytes for an existing file target. For creation give the stable create identity and an absent target path when known. A non-file target can use null path and digest. The owner still resolves and verifies its native identity and version.
- SHA-256 of the canonical JSON argument object. Pass discrete values and exact source hashes. Keep secrets, raw logs and credentials in their owning runtime. Scope `paths` to the exact affected project paths, including any target path. The helper sorts this list and rejects path escapes.
- For a selected Git delivery, the coordinator's resolved `{remote, ref, endpoint_sha256}` destination. Retain the full branch ref and use the exact intended commit as the push target revision. Resolve the endpoint through the coordinator before passing the digest.

Forward the decision reference through the explicit delegated route. Supply an `ActorObservation` from the actual active host or native binding independently of the forwarded reference. Bind the current manager and generation, session ID, observation time and exact local evidence reference. Mere command-line actor fields are insufficient. The helper checks cooperative record joins. The supported host must supply real observation and enforce its own permissions.

## Commit and reconcile

1. Run the usual owner argument, guard, lifecycle, scope, content and evidence checks. Take the owner's normal lock. Obtain actual current target and arguments under that lock.
2. Enter `with goal_authority.authorize_commit(store, reference, actor=..., call=actual_call):` immediately before the irreversible owner mutation or dispatch. The goal lock is acquired second and held through that window. The helper rereads the current mandate, actor, generation, evidence, target and pending intent, then durably moves the intent to `committing`. Exit the context before requesting further goal mutations. Goal operations never acquire another owner's lock while holding the goal lock.
3. Reopen the actual owner state. Use `GoalStore.reconcile_operation(...)` to attach the exact owner, target ID, revision, observation time, receipt and operation ID. A generated ID may differ on `create` or `new` only with an exact `create_readback` reference. The readback record binds `schema_version: 1`, `owner`, `goal_id`, `operation_id`, `decision_sha256`, `create_identity`, generated `target_id` and the same `receipt`. The owner validates the actual create evidence.
4. Hold on uncertain outcome. A `committing` intent cannot re-enter the commit window. A partial result keeps the same operation pending until current recovery confirms the outcome. Retry a confirmed no-effect intent only by passing its exact reconciled result as `retry_receipt` to `reserve_decision`.
5. Retain scientific and independent review, owner readback, and selected delivery checks. An eligible existing standing local-publishing policy keeps its current authority. Goal delegation grants neither standing-policy adoption nor Git delivery by implication. Honor the exact authorized calls for those steps.

Preserve the ordinary user-confirmation route and existing guard adapters. Only an attributable user invocation can create a mandate version. Later decisions belong to the observed manager.
