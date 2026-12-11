---
name: agent-task
description: Manage the project-local Task ledger for the authorized Project Director or confirmed Task manager, including creation, exact continuation, governed orchestration, responses, lifecycle, validation, and recovery. Do not use as a general task router or from an ordinary child role.
---

# Agent Task

Ledger of project Tasks, under `Tasks/`.
Explicit-only, like `task`: starts when user names it or `$task`, or confirms Task's continuation.
Host Project Director uses it for bootstrap, inspection and schema-1 Tasks; confirmed manager for its own Task.
Ordinary workers, solvers, reviewers, seniors and implementers return evidence; they do not mutate canonical state, final Task Responses or role indexes.
Teams, reviews and stopping: [Task skill](../task/SKILL.md).

## Command

```text
.venv/bin/python .agents/skills/agent-task/scripts/task_state.py --project-root . --help
```

Before writing, read [Task system contract](references/task-system-contract.md); for Task with manager, also [Canonical Task orchestration](references/orchestration-contract.md).
Never hand-edit `task.json`, `TASK.md`, `Tasks/INDEX.md`, responses, transaction intents or locks.
After each change inspect its receipt and validate Task.

## What helper checks

Selector and paths, expected revision, current writer and generation, lifecycle step, required team, role pair and catalog, native receipts, write overlap, current bytes of every input, and completion evidence; in recovery, exact pre/post-state.
Its error names problem; where it does not name next step:

| Error | Next step |
| --- | --- |
| `REVISION_CONFLICT` | Show Task; use its current revision |
| `ORCH_WRITER` | Give evidence to manager |
| `ORCH_DEPENDENCY`, `_CYCLE`, `_PENDING`, `_CHANGED` | Correct baseline, or verify that subtask first |
| `ORCH_ROLE_CHANGED` on rebind | Reconcile prior owner; make new assignment |
| `ORCH_PRODUCER` | Record producer's receipt and role reads first |
| `ORCH_VERSION`, `SCHEMA_VERSION` | Stop: record needs other helper |
| `CLOCK_ROLLBACK` | Correct clock; retry |
| `REDACTION_TARGET_CHANGED` | Inspect again; get new approval |

## What you judge

- Writer. Bootstrap authority ends when exact native manager is activated; all later mutation routes belong to that manager.
  Exception, with user's authority: once manager and every worker are observed stopped, original host records `manager.replace` and reserves new manager, or reopens ended Task.
  Actor fields are cooperative protocol checks, not OS authentication.
- Final response. Only the confirmed manager records the final Task Response for active execution.
- Content. Keep hidden reasoning, credentials, transcripts, environment variables, browser session data, unnecessary personal data and large raw logs out of durable Task content.
- Partial result. Report committed boundary and follow exact recovery; never blindly replay event or native launch.
  Projections can be rebuilt; missing intent cannot be guessed.
- Upgrade. Schema-1 record changes only when user selects it, through preview, with original bytes, identity and append-only responses kept.

## Collaboration message and owner gates

<!-- sys4ai:collaboration-owner-gates-v1 -->

[Task collaboration ownership](../task/SKILL.md#task-collaboration-ownership).
