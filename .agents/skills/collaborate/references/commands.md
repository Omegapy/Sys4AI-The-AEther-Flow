# Commands

Use the selected project's Python 3.12 interpreter and installed helper:

```sh
python .agents/skills/collaborate/scripts/collaborate.py \
  --project-root /absolute/project --task-path Tasks/SELECTED/task.json \
  --assignment ACTUAL_ASSIGNMENT --actor /actual/native/identity \
  --execution CURRENT_EXECUTION --generation 1 \
  --policy-path Tasks/SELECTED/artifacts/orchestration/POLICY.json \
  --policy-sha256 EXACT_SHA256 list --unread --items 20
```

Supply every Task-operation binding option. Paths are project-relative except project-root.
Post identity comes from canonical assignment context. The manager registers
the policy and binds its exact version in participant input/context. Read-only
commands never create, start, repair or acknowledge work. Reopen Context after
any canonical Task change. Stale cached contexts fail reads and writes.

Commands: post/reply; list/read/search/digest; acknowledge/handle/delivery;
pending; linked; validate; rebuild; snapshot; assess; proposal; overview;
overview-rebuild. List/read/search/digest share one bounded filtered view. Options are
`--subtask`, `--thread`, `--participant`, `--type`, `--artifact`, `--phase`,
`--search`, `--unread`, `--offset`, and `--items`. Offset only paginates.
Unread derives from exact receipts. Return remaining coverage. `rebuild` writes
only own views/TASK-BILLBOARD.md.

Mutations take `--payload-file` in the actor's existing read or write scope.
Post keys are exact. Reply uses reply_to and correction supersedes. References
use exact path/sha256 objects. Arbitrary URLs and source commands are excluded.

```json
{"operation_id":"question1","thread_id":"clock_rule","reply_to":null,"supersedes":null,"subtask":"RESEARCH","type":"question","title":"Which time rule is assigned?","body":"The source gives x(n)=nL but no t(n). Is the proposed clock rule an assumption?","phase":"peer-exchange","visibility":"findings","recipients":["manager","solver_a"],"requested_response":"Identify the exact source or mark the clock rule proposed; stop after one evidence reply.","urgency":"routine","targets":[],"evidence":[],"limitations":["Question only; no established physics result."],"material":false}
```

Read phase from the policy/current canonical gates. A predeclared independent
policy opens peer-exchange only when all current candidates resolve, without
an input-changing phase rewrite. Seal unrelated findings/verdicts from each
reviewer until their own first current assessment.

Independent/reviewer-first operational posts require exactly one fixed title
Source unavailable, Tool unavailable, Clarification requested.
Use body `Operational notice; ask the current manager for the permitted clarification.`
and requested_response `Manager: assess the exact frozen source or tool issue at the next active checkpoint.`.
Set operation_id to notice plus 1-8 digits, thread_id to operations, limitations
empty, reply_to/supersedes null and material false. Limit targets/evidence to
pre-existing frozen baseline inputs. Arbitrary authored text belongs to findings.
Finding, challenge and proposal cannot use operational. Reviewer versions use
verdict. Receipt prose and tool results stay sealed from other independent recipients.

Receipt keys are operation_id, mid, state, recipient (optional defaults actor),
evidence (optional), native_receipt (optional), receipt_version (default 1).
States are delivery-attempt, notified, failed, uncertain, acknowledged, handled,
answered and deferred. Version 1 sender-notified needs an actual nonempty return
`{"tool":"collaboration.send_message","native_id":"/actual/recipient","result":ACTUAL_RETURNED_RESULT}`.
Empty `{}` and null equally fail notification proof. Record the actual returned
form as attempted/uncertain evidence. An addressed recipient with the current lease
may record version 2 notified on actual mailbox observation. Bind exact
message ID/hash, explicit observation evidence and native_receipt:null.
This attributes observation without sender API or reading proof. Record
acknowledgement separately after reading that version. Preserve historical
schema 1 empty-notified bytes with derived unconfirmed/retryable state.
Schema 1-only readers need exact helper adoption for version 2. Message and
policy schemas stay 1. Task and native schema versions stay the same.
The helper neither invokes nor authenticates transport. Receipts create no
assignment, wakeup or comprehension proof.

Pending takes `{"recipient":"ASSIGNMENT"}`. Return permitted message ID,
source ref, fixed bounded title summary, actual bound native recipient, urgency, transport
and wake:false. Keep failed/uncertain requests. Linked takes message_id and
reference. Both message and link must be readable. Validation reports only
permitted current messages without hidden counts.

Snapshot takes operation_id, selected_ids and optional assessments. Select exact
immutable message references/targets and omitted visible coverage within 200
total references and 250000 bytes. Copy no conversation. Only manager/senior
snapshot in scope. Register the returned path/hash through an existing Task
artifact/input event at a meaningful boundary.

Assess takes subtask and assessments. Each row requires message_id, target,
disposition (addressed/rejected/obsolete/deferred), owner (current actor's assignment),
decision_kind (synthesis/acceptance/review/verification), decision_id, evidence and
reason. Require exact current canonical decision bytes. Invented or stale IDs
fail. A senior may cite its own synthesis. A manager may cite its current
canonical decision, assigned-review or verification evidence. Deferred remains blocking. Formal owners
inspect meaning and criteria. A label proves no result.

Proposal takes operation_id, owner_kind, thread_id, selected_ids, evidence,
suggested_change, validation and limitations. Return a pending owner handoff.
See knowledge-and-maintenance.md. Invoke no knowledge or maintenance owner.

Errors expose constant codes without rejected content or private filenames.
Report unsupported topology/lease/binding. Never repair canonical state or
silently upgrade historical schemas. Version 1 has no delete command.

## Project overview

`overview --items 20 --offset 0` reads the current bound board.
`overview-rebuild` writes only the active caller's derived project view.
Both accept `--search`. Apply filters after current visibility gates.
To select additional Tasks use an in-scope payload file with exactly `boards`:

```json
{"boards":[{"task_path":"Tasks/OTHER/task.json","assignment":"CURRENT_ASSIGNMENT","execution":"CURRENT_EXECUTION","generation":1,"policy":{"path":"Tasks/OTHER/artifacts/orchestration/POLICY.json","sha256":"EXACT_SHA256"}}]}
```

Bind the same actual caller in each Task with its own registered policy and grants.
Role names confer no union privilege. Different managers need separate views.
The overview links exact sources, resolves completion from canonical Tasks and
reports bounded remaining coverage. See [the overview contract](project-overview.md).

## Installation and recovery

`python .agents/skills/collaborate/scripts/collaborate.py --project-root
/absolute/project health` is a read-only static check without Task bindings.
The helper compares every package file with the completed setup module inventory or
`control_records/collaboration-installation.json` root adoption inventory.
It checks exact reviewed owner pins and Task/Agent Task default markers. An explicit
complete path-to-sha256 JSON map can be passed with --inventory-file. Missing
reviewed inventory reports COLLAB_REVIEWED_INVENTORY_REQUIRED. Static readiness
does not prove running native execution.

The current profile requires exact reviewed installed Task, orchestration,
native-observation and role-helper bytes and supports orchestration 1 and 2.
Reviewed depot-v1 requires its own exact Task/orchestration/role-helper bytes,
supports 1 only and preserves root Task policy. It supplies no version 2
broker or current-input role acknowledgement. Profiles are indivisible. Reject partial matches.
Absent, unknown, customized or changed target owners give COLLAB_OWNER_UNSUPPORTED
before unknown code runs. A source neighbor cannot substitute for the selected owner.
The initializer automatically adopts the complete neutral Template capability
on create and prepare, including the selected destination of an earlier completed
receipt, through existing module adoption. Infer no bulk adoption.

Select the complete package, exact owner/helper dependencies, local role/guidance
links and explicit source/destination manifest. Before copying, review digests,
preservation and overwrite boundaries. Absent or byte-identical selected targets may be adopted. Stop for
a customized one. Preserve unrelated guidance/content, historical Task/setup
receipts, grants and runtime choices. Select exact role pairs, preserve pair and
helper bytes, then generate local Roles/INDEX.md through the installed role
helper. A larger Template index is stale for a minimal inventory. Use the
established Template pipeline for distribution. Preserve the base setup contract
edition when adding collaboration through the existing module receipt. Setup starts no service, installs
no dependency and creates no native actor or Task.

Generic workers use an existing Task-owned Evidence grant for their physical
namespace when canonical Tasks writes are prohibited. Solver/reviewer/senior
retain exact canonical work namespaces. Every assignment resolves the same
common store. These cooperative checks confer no OS isolation.

During recovery inspect actual native state and exact current inputs.
Failed/uncertain delivery stays durable. Separate non-waking notice, mailbox
observation, reading acknowledgement and write-authorized continuation.
Pending_init proves neither running turn nor revoked worker. Supported
continuation requires the existing current Task input/resume gate and actual
same-ID running observation. Never normalize state or infer capacity from an
empty return. Reopen current Context before rebuilding views. Preserve message,
receipt, decision and historical input bytes.
