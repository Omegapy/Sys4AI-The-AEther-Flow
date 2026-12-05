# In-session goal cycle

Read [goal state](goal-contract.md), [delegated decisions](owner-integration.md)
and the [goal policy](../../../../Policies/goal-pursuit.md). Apply
[Compact English](../../../../Policies/agent-markdown.md) when editing this
guidance. Before a study decision read the current
[research](../../../../Policies/physics-research.md) and
[publication](../../../../Policies/physics-publication.md) policies.

## Admit the exact request

For direct skill commands, use the first line of the actual user message.

```text
$pursue-goal start GOAL-ID --project-root '/absolute/checkout'
$pursue-goal start GOAL-ID --project-root '/absolute/checkout' --mandate 'relative/mandate.json@SHA256'
$pursue-goal resume GOAL-ID --project-root '/absolute/checkout'
$pursue-goal pause GOAL-ID
$pursue-goal cancel GOAL-ID
$pursue-goal revoke GOAL-ID
$pursue-goal amend GOAL-ID
$pursue-goal status GOAL-ID
```

For start or amend, give the mandate below the command line or select a
project-relative JSON scope with its SHA-256. Use the JSON scope fields from
the goal state contract. The host checks the selected bytes against the
interpreted mandate. For prose, retain user intent and attribute inferred
defaults separately. Use the turn's checkout when `--project-root` is absent.
An explicit path binds the exact resolved checkout inside the owning
workspace. Select the same exact checkout for resume and controls.
When the start authorizes remote delivery, bind the exact destination and
Git grants in the mandate. Use the [delivery contract](selected-delivery.md)
for each completed Task.

### Start from an active Codex goal

Read the current chat's goal with `get_goal`. Supply the returned `goal`
object to `CodexHost(store, role_reads, codex_goal=goal)`. Use
`host.saved_goal()` for read-only recognition. The adapter matches the
current root chat, its latest native goal notification and the active
readback. It reads an inline directive or the objective file under the
selected Codex profile's attachments. It reports the goal ID, source digest,
and any mandate reference pinned by the native objective itself.

A user-issued `/goal`, `$pursue-goal start GOAL-ID` or `Start GOAL-ID` can
select the saved brief directly. For a file selected in the goal editor,
the adapter matches the attributed editor event and its native notification,
then reopens the file version present at selection. Use its mandate pin when
present. For a prose brief, the Director formulates the project scope from
the selected text and records its generated instructions in the project goal
or study handoff. Preserve the user-selected attachment. Inline objectives
and native file pointers with a pinned project start on the next line retain
their ordinary routes.

Use an existing exact user mandate when the file changed after selection or
the original editor event is unavailable. If the version is still ambiguous,
prepare the local scope and present a single version choice with
`request_user_input_async`. Generate its option with `host.start_option(mandate_ref)`.
It contains the goal ID, project-relative scope path and SHA-256. The Director reads
the actual user selection and calls `cycle.start` with the selected
scope. The adapter joins the live user reply to its original question,
offered option, thread and turn. A question being displayed or
preselected supplies no approval. Reopen the same active goal and
verified mandate for later owner calls. A changed research brief or mandate
holds scientific dispatch. Keep the human selection and the agent's work prompts separately
attributable. A valid selection needs no further copy-and-paste step.

### Continue a goal-triggered turn

Read the active native goal with `get_goal`. Use the same checkout, select
the current host role and obtain an unfiltered `collaboration.list_agents`
observation. Open `CodexHost(store, role_reads, codex_goal=goal)` and call
`host.bound(store.show(goal_id))`. Continue from the saved checkpoint with
its current owners. Reopen any pending operation before new dispatch.

The host joins the original human selection to the desktop's consecutive
goal-triggered turns in the same chat, app process and boot. It checks the
active native goal, original brief, scope, role and settings. Each observation
retains its actual turn and the original execution generation. A fresh start,
pause, changed selection, intervening human turn or interrupted session uses
its applicable existing entry or recovery route.

For a separate editor append selecting project-commit-push after Task completion,
the host reopens the previous brief, the new attachment, the native user
edit, its revision notification and the original human mandate selection.
It retains the original scientific grant and records the delivery instruction
with its own provenance. The Director reopens the terminal Task and accepted
sources, then runs the project-commit-push workflow. Record its observed
destination and commit before reporting delivery. Give the plan steward any
receipt required for closeout. On retry, reopen the actual
outgoing range and verify completion for every study it contains. A later
study still in progress keeps that range pending until its own completion.
Reopen the supplemental
delivery receipts at the final `all_required_delivery_readbacks` check.
Preserve a held delivery alongside the research checkpoint and continue
independent science while the Git owner reconciles it. Other scope changes
use the amendment route.

A same-turn choice about the separately scoped memory-helper release stays
attributed to its own human event. Reopen the actual offered question and
selected option. Keep the original research control, mandate and generation
for subsequent science. Other intervening human instructions receive their
own handling before dispatch.

If the user resumes and then separately selects `project-commit-push` in
the same turn, complete that Git instruction through its owner. Once the
Director has handled the entire instruction and verified the destination,
call `host.record_handled_push` with the goal ID, original `resume_event_id`,
actual outgoing `source` and exact `push_event_id`. A same-turn request to
push to the remote can refer back to the explicit skill selection. Bind each
fulfilled request to its own user event and include the returned receipts in
the normal resume evidence.

Answer a same-turn status question and keep the original resume event and
timestamp. A status question alone grants no authority. Handle any additional
instruction before continuing.

A user can reactivate the same blocked or paused goal in the desktop editor
while giving the Director a separate instruction in the composer. Reopen the
status-only editor action, its native goal transition, the companion message
and the matching stopped project revision. Decide the companion instruction
under its own scope before using normal resume ownership checks. The ledger
anchors the human message. The native receipt identifies the editor action
that selected resume. Later automatic turns reopen both events.

Use `host.record_capacity_choice` for a separately approved Task capacity
change or project allowance for independently approved research PDFs. Supply
the goal ID, original `resume_event_id` and authority record. The host checks
the offered question, selected answer, frozen Task and manager against the
active goal. For the project allowance, bind `approved_research_pdf_policy`
to the project ID, document type `independently-approved-research-pdf` and
integer `maximum_bytes` of 2,000,000. Later continuations reopen that choice
and retain the original research mandate.

In the same checkout, the user's `Resume` selects the previously admitted
goal when the active Codex chat, goal, brief and mandate still match. Pass
the active `codex_goal` readback to the host. Reconnect existing owners and
reconcile their work before resuming. Subsequent automatic turns use the
actual human resume event and new goal generation.

`Resume from` followed by a Markdown link selects a saved project pause
checkpoint in the same chat. Match its goal ID, chat, paused revision and
digest before resuming. Reopen the same checkpoint bytes on continuation.

Use `time_seconds` for elapsed wall time from the original invocation, including
time away from the app. `cycles` and `owner_operations` apply only when the
mandate selects them. Owner operations count distinct normal decisions and
retries. Reconcile an admitted effect after a bound is reached. Require a newly
attributable mandate when a resource or scope change is needed.

1. Use the [role owner](../../manage-subagent-roles/SKILL.md#select-the-goal-host)
   to select `goal-manager` in host mode. Read both current files and retain
   their hashes. Obtain an actual unfiltered native `list_agents` result.
2. Import `goal_native_host.CodexHost` and `goal_cycle.GoalCycle` from the
   selected checkout's skill with its project Python. Construct
   `store = GoalStore(exact_root)`, then
   `host = CodexHost(store, role_reads)` for a direct invocation. For a saved
   Codex start, pass the current `codex_goal` readback on each new host in that
   execution. Pass both claimed full-read digests
   as `agents_sha256` and `role_sha256`. Construct
   `cycle = GoalCycle(store, host, verify=reopen_current_owner)`.
3. Call `cycle.start(goal_id, scope)` or the selected exact control. Read-only
   status uses `inspect(store, goal_id)` or the existing
   `goal_state.py --project-root ROOT show GOAL-ID` route.

The app adapter reads the unique Codex session record selected by the current
tool process. It checks the live app ancestor, workspace, actual root turn,
effective settings, user-message item and native call/output joins. The
supported process and session record must be available in the existing
Codex app runtime. A missing or changed interface holds the mutation.
Proof retains identity, versions and digests. Full prompts and tool
transcripts stay in the native session record. These are cooperative local
checks in the live app context. The filesystem remains under its existing
permissions.

## Run or stop the turn

Use `inspect` after each owner result. In this live turn, work the indicated
stage again if it has another justified action. Continue the next eligible
cycle without another user prompt. End the turn on an actual stop or hold.
Use `cycle.control(goal_id, action, reason)` with the actual pause, cancel or
revoke event. Stop new native dispatch. Interrupt applicable assignments
through native tools and return current ownership dispositions. Admitted
effects can still be reconciled. A new owner write needs active authority.

For `cycle.resume(goal_id, reason, ownership_evidence=...)`, reopen the
current mandate, prior actual native turn and process, exact role/settings,
pending owner transaction, locks, checkpoint, applicable research handoffs
and selected Git readback. Inspect live, stopped or uncertain native
assignments separately from the goal host itself. Supply exact owner evidence.
The available observations distinguish terminal turns, stopped processes and
ended boots. Use the next generation only after the old writer and affected
owners are reconciled. An unresolved intent takes precedence over the next
stage. Use [owner recovery](recovery.md) for that original intent.
Use `cycle.amend(goal_id, scope)` only for the user's exact amendment after
stop and reconciliation.

## Route owner operations

- `cycle.reserve(goal_id, call, evidence=..., rationale=...)` records an exact
  intent before the selected owner call. Use `with cycle.delegated(reference):`
  around the actual installed owner route. Reopen its effect and record
  `cycle.reconcile(reference, outcome=..., observation=...)`. The owner
  contract defines exact observed effect fields and create readback.
- For Git calls use the [selected delivery contract](selected-delivery.md).
  `cycle.git_call` derives the current call, `cycle.run_git` enters the
  selected coordinator path and `cycle.observe_git` reopens its original
  binding, commit, policy or push receipt. Register a finding at owner acceptance
  through `register-research`. It can await its source commit. For an
  interrupted exact owner action, use `cycle.reserve_recovery` and
  `cycle.reconcile_recovery` with the existing owner. Reopen the original
  effect separately. An observation of no effect can authorize a bounded
  retry on its exact receipt. A repeated unchanged failure holds.
- For a new goal-level native launch, choose a distinct, unused `task_name`.
  Select the current role in child mode and record both paired read digests. Use
  `spawn_arguments(exact_root, task_name, role=role, assignment_id=assignment_id, reads=reads)`
  from `goal_native_host`. Use `explicit_fork=True` when the actual tool
  arguments will include `fork_turns="all"`. Both forms inherit settings and
  full history. Before admitting either form, verify that the exact role and
  assignment may inherit the available history under the
  [native role and context rules](../../manage-subagent-roles/SKILL.md#spawn-through-native-codex-orchestration).
  Hold if inherited drafts or verdicts would compromise required independence,
  or if the history exposes the expected startup acknowledgement. Give
  `cycle.admit_native` the exact returned arguments, reviewed evidence and
  rationale. Its `native/spawn` grant covers the selected `GOALS/GOAL-ID` path.
- While dispatch remains authorized, issue the one admitted
  `collaboration.spawn_agent` call from the live turn. The child reads the
  selected pair in its first turn, independently hashes the delivered
  launch arguments and returns the structured acknowledgement from
  `startup_ack`. Supply no expected argument digest to the child. After the
  child's first terminal startup acknowledgement, obtain an actual unfiltered
  `list_agents` result in the original launch turn. It must show the matching
  completion and precede any `collaboration.send_message` or
  `collaboration.followup_task` to that child. Reconcile the original launch
  with `cycle.observe_native`. The adapter compares recorded plaintext when
  available. For encrypted delivery it joins the original call, receiver,
  first terminal acknowledgement and original roster. An uncertain launch
  retains the same intent and identity. Absence from a later roster leaves
  the effect uncertain.
- After reconciliation, use `collaboration.followup_task` to wake the same
  child with the exact current work packet. Obtain a fresh actual roster
  before accepting its result. The completion must identify the assignment,
  both read digests and the exact returned artifact digest. The admitted role
  binding and first acknowledgement remain attached to the reconciled launch.
  For an earlier plaintext launch, reopen its exact original call, role and
  read acknowledgement before accepting the current result. An earlier
  intent can still take the original no-effect route with direct owner
  evidence.
  Before a recommendation child selects a study, give it the complete
  [recommendation contract](recommendation-contract.md) at its exact
  digest, the reconciled goal ID, revision, digest and cycle, mandate
  reference, assigned criterion, and permitted submission path. Require
  it to read the contract before drafting. Require the contract digest
  and exact submission reference in the native completion. Hold if it
  cannot obtain the assigned version or the goal changes before selection.

## Advance selected stages

Use `cycle.advance(goal_id, links=..., evidence=..., handoffs=...)` for the
applicable stage below. Use exact `{path, sha256}` references and owner links
from the goal state contract. Replace mutable canonical links with their
current versions as owners advance. Supply handoffs only at research intake,
as records with `handoff` and `receipts`. Review targets stay bound to the
same registration and immutable Git source.

| Stage | Required owner observation |
| --- | --- |
| Recommendation | Use the [recommendation contract](recommendation-contract.md). The distinct `recommendations-formulator` returns the exact goal ID, revision, SHA-256, cycle, assignment ID, recommendation ID, proposal and predecessor reference or null. Use `cycle.recommendation` with its actual native completion and record the supported disposition. Select one accepted study for the cycle. |
| TRD and plan | Reopen the exact approved schema-2 TRD. The plan owner applies separate approval and execution decisions for the linked current plan. Retain the current plan steward. |
| Task and science | Follow the [delegated Task entry](../../task/references/goal-entry.md). Native launch, exact role reads and activation precede Task work. Retain each category, current evidence and assigned review. Freeze the question, source versions, assumptions, model, target, scope, approximation and methods. Preserve the distinct physical source, adopted GR benchmark and software ontology. Reopen the actual manager's scientific acceptance, substantive independent checks and material objection dispositions. |
| Research intake and source commit | Use the research owner's exact standalone scientific acceptance or scientific and final article acceptance. Reuse each registration and its verified committed source. Use a local commit only when an unfinished Task needs it for a current owner gate. |
| Review and publication | Reopen applicable ordinary source review and the independent review for each selected `review_id`. Preserve each finding disposition. Use existing standing publication and check the selected current ontology and wiki outputs. Apply separate policy-adoption and local Git authority when applicable. Give the confirmed Task manager the applicable local receipts for closure. |
| Delivery | Reopen the linked Task's canonical `completed` record from its manager. For the mandate's authorized destination, run [project commit and push](selected-delivery.md) on the checked outgoing range and reopen the endpoint/ref. Preserve unrelated Git work. A missing acknowledgement keeps the selected delivery pending. |
| Owner closeout | Keep the Task completion, local publication and selected delivery evidence distinct. Give the plan steward the applicable receipts and reopen the completed plan. Recheck the exact terminal Task record. |
| Evaluation | Use `cycle.evaluate` with original criterion statuses and exact evidence, plus a scoped scientific `claim` with `outcome`, `summary` and `evidence`. Distinguish verified derivation, counterexample, scoped obstruction and unresolved search. Review exact limits and any negative-outcome fit to the original criterion. Supply exact `next_basis` evidence if further work is justified. |
| Closeout and assessment | If the mandate requires final closeout, deliver one selected commit referencing the evidence commits. Reopen its acknowledgement locally. Obtain a distinct independent native final assessment using the exact current goal revision and digest. |

Use `cycle.failed_science` for a failed study with the actual review evidence.
Retain useful negative evidence. An affected check can remain pending while
the Task owner performs a targeted correction. A successor study needs a
materially justified basis. Resource exhaustion or an unchanged failure
keeps unmet criteria visible.

For `cycle.complete`, the distinct assessor supplies the exact
`goal_id`, `goal_revision`, `goal_sha256`, `assignment_id`,
`verdict: pass` and current `criteria` result map. Check the actual native
completion and independence from the relevant study owners. Reopen all
required delivery evidence, including any prior selected-cycle evidence
commits in the delivered range. The goal owner records completion and stops
dispatch.

## Inspect each actual prerequisite

`reopen_current_owner(name, snapshot, observations)` is part of the live
host's selected action. Return true only after checking the named current
owner and exact supplied references. Reopen the selected owner data using
the current project contracts and retain its observation. The cycle checks
stage order, goal authority, exact linked documents, pending intents and
applicable coordinator readback.

The installer and existing owner bridge supply their required check names.
Cycle-specific checks use `stage_*` names for the table above. The remaining
checks cover native dispatch readiness, recommendation scope, original
criteria and scientific claim scope, independent final assessment, all
required deliveries, amendment, retry and exact recovery. For resume check
old native and owner effects, locks and the saved research and delivery
state. If a readback requires actual owner judgement, inspect the real
verdict and applicable scientific or Git evidence before accepting it.
A shaped callback response or copied status is insufficient.
