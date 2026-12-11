# Canonical Task orchestration

This contract extends the existing `task_state.py` and response transaction.
Native spawning and
messaging remain agent operations; no helper starts an agent or installs a
dependency.

Task rules on manager, teams, assignments, review, synthesis, implementation and stopping:
[Task skill](../../task/SKILL.md). Who may write and how: [Agent Task skill](../SKILL.md).

## Storage and identities

New workflow Tasks use `orchestration_enabled: true` to select schema 2: the
schema-1 fields plus `orchestration`. Omitting the flag retains schema 1 for
legacy API compatibility; future execution workflow instructions always enable it. Historical
schema-1 records remain strictly readable with their historical semantics.

The orchestration object contains a version, execution ID, generation, stage,
bootstrap actor, designated manager assignment, current writer, inspected source
references, subtasks, assignments, artifact versions, candidates, reviews,
conflicts, syntheses, acceptances, implementation results, blockers and concise
events. A new unassigned record contains no invented native identity. Internal
subtasks and assignments are not additional top-level Tasks.

Bounded regular evidence files live in the selected Task's `artifacts/orchestration/`.

## Implemented CLI and exact payloads

Run the installed helper with its owning project root. Source tests also run
directly from `SKILLS-depo/agent-task/tests`. All event keys below are required;
nullable fields must be explicit `null`. Unknown keys fail validation. IDs are
stable bounded strings matching `[A-Za-z][A-Za-z0-9_-]{0,95}`. Native IDs are
separate canonical tool paths, such as `/root/task_manager/solver_a`.

```sh
python .agents/skills/agent-task/scripts/task_state.py --help
python .agents/skills/agent-task/scripts/task_state.py --project-root /absolute/project new --payload-file new.json
python .agents/skills/agent-task/scripts/task_state.py --project-root /absolute/project orchestrate TASK_ID --expected-revision 1 --payload-file reserve.json
python .agents/skills/agent-task/scripts/task_state.py --project-root /absolute/project upgrade-preview TASK_ID
python .agents/skills/agent-task/scripts/task_state.py --project-root /absolute/project upgrade-orchestration TASK_ID --expected-revision REVISION --payload-file upgrade.json
```

The exact new-record payload can be:

```json
{"name":"Bounded delivery","description":"Deliver the authorized fixture.","definition_of_done":["Output inspected."],"orchestration_enabled":true}
```

Every `orchestrate` payload is `{ "event": EVENT, "response": RESPONSE }`.
`EVENT` has exactly `event_id`, `actor`, `execution_id`, `generation`, `kind`,
and `data`. The reservation chooses the first execution ID and generation 1.
Subsequent calls retain that binding and read the latest canonical revision.
`RESPONSE` uses the existing eight required response fields; it does not carry
an independent actor or secretly change lifecycle state. Ordinary schema-2
response/lifecycle commands add `actor`, `execution_id`, and `generation` to
the normal response payload. They receive the same writer and completion gates.
A `status_after` field cannot bypass them.

| Event kind | Exact `data` fields |
| --- | --- |
| `manager.reserve` | `assignment_id`, `role`, `fit`, `runtime`, `settings`, `context`, `source_refs`, `authority`, `bootstrap_receipt` |
| `manager.receipt` | `assignment_id`, `receipt` |
| `manager.activate` | `assignment_id`, `role_reads` |
| `manager.reconnect` | `assignment_id`, `receipt` |
| `subtask.define` | `subtask_id`, `baseline` |
| `subtask.revise` | `subtask_id`, `baseline`, `reason` |
| `assignment.reserve` | `assignment_id`, `subtask_id`, `slot`, `role`, `fit`, `runtime`, `settings`, `context` |
| `assignment.receipt` | `assignment_id`, `receipt` |
| `assignment.reads` | `assignment_id`, `role_reads` |
| `assignment.inputs` | `assignment_id`, `role`, `fit`, `runtime`, `context`, `receipt`, `reason` |
| `assignment.observe` | `assignment_id`, `receipt`, `changes` |
| `assignment.uncertain` | `assignment_id`, `reason` |
| `assignment.revoke` | `assignment_id`, `reason` |
| `assignment.resume` | `assignment_id`, `runtime`, `reason` |
| `artifact.register` | `artifact_id`, `assignment_id`, `source_path` |
| `candidate.record` | `candidate_id`, `assignment_id`, `artifact_id`, `baseline`, `round`, `supersedes`, `findings`, `revalidation` |
| `review.record` | `review_id`, `assignment_id`, `candidate_id`, `baseline`, `round`, `outcome`, `findings` |
| `conflict.record` | `conflict_id`, `assignment_id`, `candidate_ids`, `baseline`, `round`, `explanation`, `progress` |
| `conflict.deliver` | `conflict_id`, `solver_slot`, `receipt` |
| `synthesis.record` | `synthesis_id`, `assignment_id`, `candidate_ids`, `review_ids`, `baseline`, `round`, `artifact_id`, `dispositions`, `resolved_conflicts` |
| `acceptance.record` | `acceptance_id`, `synthesis_id`, `inspection` |
| `result.record` | `result_id`, `assignment_id`, `acceptance_id`, `baseline`, `round`, `artifact_ids`, `changes`, `checks`, `limitations` |
| `subtask.verify` | `subtask_id`, `baseline`, `round`, `result_id`, `acceptance_id`, `artifacts`, `criteria`, `inspection` |
| `stop.request` | `reason`, `action` |
| `stop.finish` | `reason` |
| `execution.resume` | `settings`, `reason` |
| `manager.replace` | `reason`, `user_authorized`, `observations` |
| `execution.finish` | `outcome`, `criteria`, `inspection` |
| `block` | `reason`, `next_step` |

An evidence reference has exactly `path` (project-relative) and `sha256`
(lowercase 64-digit digest). Ordinary evidence files are regular, bounded to
250,000 bytes, and cannot traverse symlinks. In this project an independently
approved research PDF can occupy up to 2,000,000 bytes. The Task owner checks
the implementing assignment, accepted science, independent reader and technical
referee, native final delivery, exact file and digest. Retained result checks
reopen the approved version. Earlier edition-specific allowances retain their
own bindings. A role is exactly `name`, `agents_path`,
`role_path`, `agents_sha256`, `role_sha256`, and `catalog`; the last is an
evidence reference to the current complete catalog JSON. The live paired role
and current index must agree with that catalog at dispatch. A role-read receipt
has exactly `agents_sha256`, `role_sha256`, and concise `evidence` text.

A fit has exactly `objective`, `capabilities`, `reads`, `writes`, `deliverable`,
`tools`, `skills`, `authority`, `risk`, `stop`, and `rationale`. Capabilities,
paths, tools, and skills are arrays of strings. Settings have exactly `mode`,
`model`, `effort`, and `evidence`: `observed_equal` needs concrete equal strings;
`verified_inheritance` uses explicit null model/effort with current evidence of
the effective inheritance guarantee. Neither mode accepts a prompt's unsupported
identity assertion. Runtime has exactly `tools`, `depth`, `available_slots`, and
`evidence`; the required native names are `spawn_agent`, `list_agents`,
`send_message`, `followup_task`, and `interrupt_agent`. Runtime observations
must justify nesting and a currently available launch slot.

Native receipt normalization preserves the tool and actual returned identity:

```json
{"tool":"collaboration.spawn_agent","result":{"task_name":"/root/task_manager/solver_a"}}
```

```json
{"tool":"collaboration.list_agents","result":{"agents":[{"agent_name":"/root/task_manager/solver_a","agent_status":"completed"}]}}
```

Roster status may also preserve a native `{ "completed": "bounded result" }`
object. Store concise evidence; do not embed transcripts. A same-ID input
handoff has exactly `tool` (`collaboration.send_message` or
`collaboration.followup_task`), `native_id`, `artifact_sha256s`, and `evidence`.
It records the actual sent digest set and recipient, never a fabricated launch.
A `conflict.deliver` receipt instead has exactly `native_id`,
`explanation_sha256`, and `evidence`; its digest binds the identical shared
explanation sent to the originating solver.
Replacement/reopening observations are arrays of `assignment_id`, `receipt`,
and `changes` evidence-reference arrays.

A baseline has exactly `objective`, `requirements`, `inputs`, `dependencies`,
`criteria`, `category`, `rationale`, `reads`, `writes`, `protected`, `authority`,
`implementation_required`, `deliverable`, `stop`, and `slots`. Requirements,
dependencies, criteria, and path lists are string arrays; inputs are evidence
references. A slot has `slot`, `function`, `perspective`, and `solver_slot`;
only a reviewer has a non-null solver slot. Definition/revision publishes the
canonical compact baseline JSON at
`artifacts/orchestration/baseline_<sha256>.json`. Include its exact project-relative
reference in every assigned context. Solver/reviewer/senior writes are confined
to their own `artifacts/orchestration/work/<assignment_id>/`; generic workers
and implementers use only the baseline's authorized project write scope.

Reservation binds assignment baseline, round, slot, and, for implementation,
the exact current acceptance ID. It binds current dependency verification for
every category. Reviewer context includes its assigned current candidate;
senior context includes all current candidates and required passing findings;
implementer context includes the exact accepted proposal. Missing inputs fail
before dispatch. Use `assignment.inputs` after actual same-ID messaging to
rebind compatible existing assignments to a changed baseline or input packet.
Fresh role fit, runtime, unchanged role identity, and every exact current digest
are required. Incompatible function slots require a reconciled new assignment.

For a material same-ID input change, first observe the assignment completed or
stopped. Queue the exact packet with `collaboration.send_message`, which does
not wake an idle agent. Record `assignment.inputs` to validate and bind the
current context, scope, and capacity; only then use `collaboration.followup_task`
to wake it. Stop and reconcile active workers before changing their material
inputs. An unchanged-input continuation uses `assignment.resume` before waking
the same native instance. Observing activity cannot undo revocation or bypass
resume checks, and a still-running stop request remains a stop request.

All planned initial solver receipts must exist before candidate import. For a
revised round, rebind every required solver before importing its candidate.
Conflict obligations survive further material baseline revisions; explain and
deliver every active conflict to all originating solvers, then include those
explanations in their contexts. An unresolved cycle cannot shrink or reclassify
its frozen team. `resolved_conflicts` covers the full active set. Extra-complex
revisions and explicit revalidation receive their assigned current review again.

Synthesis `dispositions` has exactly `retained`, `omitted`, `differences`,
`assumptions`, `interfaces`, `requirements`, `risks`, `verification`, and
`unresolved`. All except differences are string arrays. Differences has exactly
`complementary`, `terminology`, `scope`, `evidence`, and `exclusive`, each with
an explicit disposition. Unresolved commitments prevent acceptance.
Criterion evidence is an array of `{ "criterion": "exact current criterion",
"evidence": "concise direct check" }`, covering each criterion once. Inspection,
changes, and checks are evidence-reference arrays. Artifact IDs refer to immutable
registered versions. Rechecking verification also checks current live changed
files and check receipts; copying an output into an artifact cannot conceal a
later edit to the delivered file. Dependency changes invalidate dependent current
evidence, including generic results.

`execution.finish` records delivered integration only after all subtask gates;
it does not replace the explicit `complete` response and its definition-of-done
evidence. Both recheck current bytes and bindings. Reopening preserves the old
execution and its events; a later reservation archives it in `history` and starts
a new execution. The old manager cannot write into the next generation.

## Unassigned maintenance and committed recovery

An enabled record starts without an execution, writer, or bootstrap. Before
reservation, selected projection/lock/redaction maintenance needs `actor`,
`execution_id: null`, `generation: 0`, and a current native running
`bootstrap_receipt`. It grants no execution ownership. For selected projection
repair the corresponding CLI is:

```sh
python .agents/skills/agent-task/scripts/task_state.py --project-root /absolute/project rebuild-projections TASK_ID --actor /root --generation 0 --bootstrap-receipt bootstrap-roster.json
```

The receipt argument is a project-relative JSON file. After reservation, this
exception ends: only the designated writer with the exact current binding may
repair the selected Task. Blanket repair cannot silently mutate owned records.
Read-only routes perform no repairs. Root-only aging of an unassigned record
uses its separate current intake-host receipt and preserves unset ownership.

Frozen schema-2 transaction intents include exact pre/post canonical digests,
writer/generation/event binding, immutable artifact bytes, and response metadata.
If no publication committed, recovery aborts the orphan intent; otherwise it
finishes the exact existing transaction without replaying the event. Original
handoff actors may finish their own already-frozen publication after ownership
transfers. An unrelated canonical byte edit blocks recovery even at an unchanged
revision. Redaction and lock removal also enforce current ownership; historical
responses remain append-only except the existing explicitly authorized redaction
transaction. Recovery evidence does not authorize arbitrary new work.

Explicit upgrade requires the normal response fields plus `user_authorized`,
`status_reason`, and the preview's `legacy_sha256`. The original schema-1 bytes
are retained under `artifacts/orchestration/legacy-v1-<sha256>.json`. No read,
intake inspection, or catalog rebuild upgrades historical records automatically.

## Explicit Curator version 2

New Task creation can select `orchestration_enabled: true` and
`orchestration_version: 2` together with exact `controller_origin` and
`native_protocol` bindings. Default creation and every historical record retain
their existing versions. The selected Curator origin binds charter, policy and
canonical project identity; the native protocol binds backend, session, runtime,
schema and profile hashes. Unknown fields and incompatible selections fail.

Version 2 records actual App Server IDs and versioned observations. Completed
spawn items must agree with observed child parent/source lineage. A completed
turn means idle, not permanent shutdown. The sole manager reservation, role and
charter acknowledgements, writer transfer, category teams, current reviews,
recovery and exact artifact rules remain mandatory. Version 2 writes require a
current protected broker context; serialized evidence is insufficient. This is
a logical owner check whose security depends on independently proven process
confinement. No migration, Task creation or activation occurs during inspection.
