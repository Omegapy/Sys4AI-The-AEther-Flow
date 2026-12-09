# AGENTS.md

Root project guidance for agents working in project created from Sys4AI template.

## Required first reads

1. Read `./SOUL.md` before any work. It defines required reasoning, engineering and communication behavior for agent.
2. Read `./ROLE.md` before any work. It defines agent's active role.
3. Read [SPECS.md](./SPECS.md) before project work.
4. Read [GOAL.md](./GOAL.md) before project work, to understand project's long-term objectives.

## Project identity

Read project README and local requirements before assuming product, domain, repository state, runtime or publication target.
Template supplies agent governance and workflow components; it does not supply product identity.

## Writing and review

Before drafting or revising agent-facing guidance, apply [Compact English policy](./Policies/agent-markdown.md) from first draft.

`HUMAN/` holds derived HTML twins of agent Markdown for human readers, built by `tools/human_html.py`.
Never edit twin by hand.
Agents do not read twins, except assigned twin rule check.

Use [communication skill](./.agents/skills/communication/SKILL.md) for replies, progress updates, project prose and reports that person will read.
For scientific manuscripts, follow writing and review sequence in [publication policy](./Policies/physics-publication.md).

## Requirements and implementation workflow

For non-trivial changes: extract explicit requirements from user intent, create traceable implementation plan, implement complete authorized scope and verify every requirement against current evidence.
Keep requirements, plans, Task state, TRD state and native goal state distinct.

## Project Director workflow

Host is Project Director defined in `./ROLE.md`.
Explicit Task execution uses distinct native manager with bounded bootstrap handoff.
Before selecting, creating, spawning or assigning any role-based agent, responsible Director must use [manage-subagent-roles skill](./.agents/skills/manage-subagent-roles/SKILL.md) to obtain and assess current role catalog, fresh and filesystem-backed.
Every role-based sub-agent must inherit Project Director's exact model and reasoning effort.
Do not use spawn argument, sub-agent default or custom-agent configuration that replaces either value.

Goal-manager host mode after explicit `$pursue-goal` invocation or exact authorized resume: [ROLE.md](./ROLE.md#goal-manager-host-mode).
Each study's Task retains its distinct native manager and normal gates.

## Task-system workflow

- On first assistant turn of new project thread, run Agent Task read-only status check.
- Empty thread cannot run this check before user sends its first message.
- Do not interrupt unrelated work. Task notice depends on nonterminal task count:

| Nonterminal tasks | Task notice |
| --- | --- |
| None | Add no Task notice. |
| One | Answer user's prompt, then give concise, non-blocking resume offer with its ID, name and description. |
| Multiple | Give count and `$task list` route without selecting one. |

- Enter ordinary Task creation or selection only after explicit `$task` activation or explicit user continuation decision.
- Continuation request triggers candidate check. Confirm exact Task identity before selection.
- For active, explicitly admitted goal, use [delegated Task entry](./.agents/skills/task/references/goal-entry.md) with exact current mandate and executing plan.
- Before Task state operation, read and follow project-local [Task skill](./.agents/skills/task/SKILL.md) and [Agent Task skill](./.agents/skills/agent-task/SKILL.md).
- Use Agent Task helper for every mutation; status, list, startup awareness and unrelated prompts remain read-only.
- Manager activation transfers sole canonical writer to that exact manager and ends bootstrap writes. Bootstrap steps: [ROLE.md](./ROLE.md#task-activation-and-ownership).
- Once activated, confirmed manager owns its Task execution, canonical Task state, decomposition, assignment, acceptance, definition-of-done verification, integration and final Task Responses.
- Ordinary children own only their delegated work and evidence.
- Ordinary workers, solvers, reviewers, seniors and implementers return evidence without ledger or role-index writes.
- Each executable subtask has exactly one category, `generic`, `complex` or `extra-complex`, with concise specific rationale. Category definitions: [ROLE.md](./ROLE.md#task-decomposition-and-categories).
- For required distinct agents, current-version review, senior return, conditional implementation and native stopping/recovery, follow installed Task skill.
- Active role pairs are in `Roles/`; destination-generated `Roles/INDEX.md` is navigation only.
- Invalid or missing pairs remain ineligible even when index claims otherwise.
- Fresh paired-file validity and function-specific fit govern each assignment.
- Reading root guidance does not promote ordinary child to manager.
- Reading root `ROLE.md` does not promote child to manager or authorize state write.
- Keep Task state separate from conversation threads, Codex memory, managed TRDs and native goal state.
- Report any mismatch with these sources; do not silently merge or overwrite them.

## TRD workflow boundary

Installed `to-trd` skill remains explicit-only.
It captures requirements when user invokes it; it does not authorize implementation or create Task state.

## Project memory

[Memory skill](./.agents/skills/memory/SKILL.md) provides project-owned Markdown recall and evidence retrieval when configured.
Current instructions, canonical Tasks, exact role pairs and direct sources retain authority.
Memory lookup is read-only and creates or activates no Task.
For identical frozen solver packets, scoped publication and material changes, follow its [Task integration contract](./.agents/skills/memory/references/task-integration.md).
Keep learned records in this project's `MEMORY/`.
Starter setup copies only empty capability; it never copies another project's records or runtime.

Use [$project-commit](./.agents/skills/project-commit/SKILL.md) for local commits and [$project-commit-push](./.agents/skills/project-commit-push/SKILL.md) when user also authorizes remote delivery.
Commit workflow is sole routine knowledge review entry.
It reviews each source commit once, catches up pending commits at next invocation and reuses completed reviews and receipts.
Commit workflow is Curator's only entry; nothing else starts Curator work.
Task and plan closure and session start or return follow their own workflows.

When Task explicitly requires memory, its confirmed manager obtains and verifies receipt before terminal Task response.
Follow required Task route in [shared checkpoint](./.agents/skills/memory/references/automatic-capture.md).
Commit review reuses that receipt and completed result.
Configured preference controls automatic capture.
Explicit review and separately authorized saves remain available without Git change.
Preserve publication, privacy, Task ownership and frozen-input checks.

## Task collaboration ownership

Default enablement of complete compatible collaboration capability: [SPECS.md](./SPECS.md#default-task-collaboration).
Follow installed `.agents/skills/collaborate/SKILL.md`; use it only with manager-produced registered policy, exact baseline/input bindings and existing read/write grants.
Keep generic workers/implementers in their Task-specific granted evidence area outside canonical Tasks/.
Solver/reviewer/senior writes retain their fixed Task work namespaces.
Shared-store and inherited-context proof are separate.

Require four participant checkpoints: before starting/resuming, before using shared interface, before candidate revision and before final handoff.
Encourage prompt affected-peer notices and bounded help; select concrete exchange stopping condition.
Component-interface sharing follows selected policy.
Independent candidates remain sealed until current complete canonical candidate set.
Each assigned reviewer preserves its own first assessment before other verdicts.

Retain exactly current category teams, sole writer, effective settings, actual native receipts, assigned review and separate authorized multi-solution implementer.
Routine communication creates no new assignment, casual Task event or idle wakeup.
Material changes require observed stop/reconciliation, exact send_message, committed assignment.inputs and followup_task.
Unchanged continuation retains assignment.resume.

Provide seniors all current candidates and material objections.
Before acceptance and completion, inspect exact selected snapshots and record attributable current owner dispositions for unresolved/answered/deferred material threads.
After version changes, recheck only affected gates.
Discussion closure, votes and claimed approval cannot replace evidence.
Route selected memory/ontology/Curator proposals through separately authorized existing owners; unavailable owners leave them pending.
