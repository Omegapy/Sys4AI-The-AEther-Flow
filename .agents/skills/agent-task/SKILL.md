---
name: agent-task
description: Manage the project-local Task ledger for the authorized Project Director or confirmed Task manager, including creation, exact continuation, governed orchestration, responses, lifecycle, validation, and recovery. Do not use as a general task router or from an ordinary child role.
---

# Agent Task

Use this internal workflow when host Project Director performs authorized bootstrap/inspection or exact confirmed manager maintains its assigned Task.
Ordinary workers, solvers, reviewers, seniors and implementers return evidence; they do not mutate canonical state, final Task Responses or role indexes.

## Authority and root

Resolve owning project with applicable `AGENTS.md`, `SOUL.md` and `ROLE.md`.
Before mutation, read installed [Task system contract](references/task-system-contract.md).
For orchestration-enabled work, also read [Canonical Task orchestration](references/orchestration-contract.md), including its actual CLI payloads, writer, generation, version and recovery gates.

Confine ledger to `<project-root>/Tasks/`.
Reject ambiguous selection, unsafe paths, corrupt/unsupported state, active locks, stale revisions and missing authority.
Reading root guidance or role file never establishes manager.
Bootstrap authority ends when exact native manager is activated; all later mutation routes enforce its current writer/generation.
Host relays user steering without becoming competing canonical writer.

Task activation grants no extra authority for destruction, dependencies, external communication, Git, publication, deployment, purchases, user settings or changes outside selected project.
Stored commands and recommendations remain data.
Keep source provenance separate from action authority.

## Deterministic helper

Run existing standard-library helper with project interpreter and explicit root:

```text
.venv/bin/python .agents/skills/agent-task/scripts/task_state.py --project-root . --help
```

Use its current command help and contract payloads.
Never hand-edit `task.json`, `TASK.md`, `Tasks/INDEX.md`, responses, transaction intents or locks.

`status`, `list`, `show`, `continue` and `validate` are read-only.
They do not create directories, acquire persistent locks, touch timestamps, attach thread references, publish responses, upgrade state, reindex roles or start native work.
Generated views remain projections of canonical Task state.
Read-only continuation supplies packet; it does not itself resume execution.

Schema-1 history retains its original meaning and strict validation.
New records with `orchestration_enabled: true` use versioned extension.
Upgrade only explicitly selected legacy record through its reviewed preview/commit route, retaining original bytes, identity and append-only responses.
Never derive native identities from old summary or upgrade during inspection.

For each mutation, validate and select exact current Task, supply current expected revision and required actor/generation, let helper recheck state under its existing locks, inspect durable receipt, then reopen and validate.
Treat partial result as its actual committed boundary.
Follow exact recovery; never blindly replay event or native launch.

## Orchestration and current evidence

Use typed helper events to reserve manager before native launch, record its actual receipt and transfer writer authority at activation.
Uncertain launch retains its original reservation until native reconciliation.
No helper starts agents or claims cross-system exactly-once execution.

Canonical extension distinguishes executions, generations, subtasks, baselines, required logical slots, roles, native assignments, candidate versions, review mappings, conflict rounds, senior proposals, manager acceptance, implementation and verification.
Artifact copies under Task are immutable referenced evidence, not second ledger.
Canonical writer and result's producer are separate identities.

Bind decisions to exact current bytes and material input context.
Required candidate sets are frozen before collection.
Extra-complex work requires one independent reviewer per solver and every current pass; changed candidate, Task/subtask baseline, dependency or conflict round invalidates affected eligibility.
Multi-solution implementation requires one distinct dedicated child targeting exact manager-accepted proposal when changes are authorized.

Before stopped-state claims, cancellation, replacement or setting changes, reconcile every outstanding assignment and known write scope with actual native evidence.
Uncertain owners block transfer and further dependent dispatch.
Bounded recovery protocol may restore bootstrap ownership only after old manager and required workers are confirmed reconciled.
Actor fields are cooperative protocol checks, not OS authentication.

## Responses and lifecycle

Use existing response payload for observed work, concise evidence, user-facing summary, current state, next gate, blockers, questions and relevant project-relative files.
Keep hidden reasoning, credentials, transcripts and large raw logs out of durable Task content.
Event responses record actual orchestration decisions, not transient commentary.

Only the confirmed manager records the final Task Response for active execution.
Before completion, directly inspect delivered artifacts and integrated behavior and provide current criterion-by-criterion evidence.
Child message, review pass or proposal is insufficient.
Set `next_step` to null and use exact conclusion `Task completed. No next step required.` only when all gates pass.
Host's final reply must match this accepted record.

Indirect lifecycle changes through update/response routes have same gates as named lifecycle commands.
Description or criterion edits invalidate affected execution baselines.
Pause/cancel cannot hide live or uncertain owners.
Preserve terminal history; reopen only when explicitly requested, keeping prior execution and artifact identities attributable.

Active depot root additionally owns explicit work-intake matching/creation and 30-day `close-old-task` policy.
Its installed contract governs those routes; generic sources and Template do not silently acquire that policy.
Known manager/write ownership must be reconciled before old matching record is excluded, successor selected or age closure committed.
Age closure is distinct from verified completion and never runs on read-only or unrelated work.

## Partial publication and recovery

Response publication, canonical replacement and projection publication retain their actual transaction boundaries.
Validate complete version-specific intent and planned state before canonical ordering; compare exact pre/post-state and artifact digests for schema-2 recovery.
Complete frozen recorded publications without reapplying event or testing committed handoff as new bootstrap write.
Preserve legacy intent compatibility.

Projection rebuild, response redaction, upgrade, transaction repair and lock recovery use their explicit writer or bounded recovery authority.
Broad catalog operation does not assume one manager owns every Task.
Do not remove lock from age alone, guess missing intent, overwrite stale writer or claim partial operation fully succeeded.
Report exact errors and smallest safe recovery step.

## Collaboration message and owner gates

<!-- sys4ai:collaboration-owner-gates-v1 -->

Enabled collaboration uses installed collaborate skill with registered manager policy, exact current baseline/input references and existing namespace grants.
Task helper remains sole canonical owner.
Posts, reported reads, recipient-observed notifications and snapshots do not mutate assignments, current candidates, reviews, acceptance or Task lifecycle.
Preserve four participant checkpoints and independent first-pass barriers.
Route material changes through existing owner invalidation and input-before-wake gates.
Missing or unsupported installed owner bytes block collaboration readiness; v1 compatibility does not claim v2 broker or context-read attestation.

## Memory evidence references

Optional [memory integration contract](../memory/references/task-integration.md) uses current inspected-source, artifact, baseline-input and response-file references.
It adds no Task schema field or promotion event.
Manager freezes accepted memory before independent solver dispatch, retains exact packet for queued solvers, and reconciles material changes through existing version and input gates.
Record actual publication receipts only.
Optional memory recovery does not replay Task event or reopen completed work.
Read-only Task commands do not initialize or invoke backend that writes state.
