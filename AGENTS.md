# AGENTS.md

Root project guidance for agents working in a project created from the Sys4AI
template.

## Required first reads

1. Read `./SOUL.md` before performing any work. It defines the required
   reasoning, engineering, and communication behavior for the agent.
2. Read `./ROLE.md` before performing any work. It defines the agent's active
   role.
3. Read [SPECS.md](./SPECS.md) before performing project work.
4. Read [GOAL.md](./GOAL.md) before performing project work to understand the
   project's long-term objectives.

## Project identity

Read the project README and local requirements before assuming the product,
domain, repository state, runtime, or publication target. This template supplies
agent governance and workflow components; it does not supply a product identity.

## Writing and review

Before drafting or revising agent-facing guidance, apply the [Compact English policy](./Policies/agent-markdown.md) from the first draft.

Use the [communication skill](./.agents/skills/communication/SKILL.md) for
replies, progress updates, project prose and reports that a person will read.
For scientific manuscripts, follow the writing and review sequence in the
[publication policy](./Policies/physics-publication.md).

## Requirements and implementation workflow

For non-trivial changes, extract explicit requirements from user intent, create
a traceable implementation plan, implement the complete authorized scope, and
verify every requirement against current evidence. Keep requirements, plans,
Task state, TRD state, and native goal state distinct.

## Project Director workflow

The host is the Project Director defined in `./ROLE.md`. Explicit Task execution
uses a distinct native manager with a bounded bootstrap handoff. Before selecting,
creating, or spawning any role-based agent, the responsible Director must use the
[manage-subagent-roles skill](./.agents/skills/manage-subagent-roles/SKILL.md)
to obtain and assess the current role catalog.

Every role-based sub-agent must inherit the Project Director's exact model and
reasoning effort. Do not use a spawn argument, sub-agent default, or
custom-agent configuration that replaces either value.

Explicit `$pursue-goal` invocation or exact authorized resume may activate the
Project Director's `goal-manager` host mode under the
[goal policy](./Policies/goal-pursuit.md). Use the role owner's explicit host
selector, read both current role files, and verify current goal authority before
acting. Each study's Task retains its distinct native manager and normal gates.

## Task-system workflow

- On the first assistant turn of a new project thread, run the Agent Task
  read-only status check. An empty thread cannot run this check before the user
  sends its first message.
- Do not interrupt unrelated work. With no nonterminal tasks, add no Task
  notice. With one, answer the user's prompt and then give a concise,
  non-blocking resume offer with its ID, name, and description. With multiple,
  give the count and the `$task list` route without selecting one.
- Enter ordinary Task creation or selection only after explicit `$task`
  activation or an explicit user continuation decision. A continuation
  request triggers a candidate check. Confirm the exact Task identity
  before selection.
- For an active, explicitly admitted goal, use the
  [delegated Task entry](./.agents/skills/task/references/goal-entry.md)
  with the exact current mandate and executing plan.
- Before a Task state operation, read and follow the project-local
  [Task skill](./.agents/skills/task/SKILL.md) and
  [Agent Task skill](./.agents/skills/agent-task/SKILL.md). Use the Agent Task
  helper for every mutation; status, list, startup awareness, and unrelated
  prompts remain read-only.
- Bootstrap reserves one manager before launch and records its actual native
  receipt before activation. Activation transfers the sole canonical writer to
  that exact manager and ends bootstrap writes. The host relays user steering.
- The confirmed manager owns Task state, definition-of-done verification,
  integration and final Task Responses. Ordinary workers, solvers, reviewers,
  seniors and implementers return evidence without ledger or role-index writes.
- Each executable subtask is generic, complex or extra-complex. Follow the
  installed Task skill for required distinct agents, current-version review,
  senior return, conditional implementation and native stopping/recovery.
- Active role pairs are in `Roles/`; `Roles/INDEX.md` is generated navigation.
  Fresh paired-file validity and function-specific fit govern each assignment.
  Reading root guidance does not promote an ordinary child to manager.
- Keep Task state separate from conversation threads, Codex memory, managed
  TRDs, and native goal state. Report any mismatch and do not silently merge or
  overwrite these sources.

## TRD workflow boundary

The installed `to-trd` skill remains explicit-only. It captures requirements
when the user invokes it; it does not authorize implementation or create Task
state.

## Project memory

The [memory skill](./.agents/skills/memory/SKILL.md) provides project-owned
Markdown recall and evidence retrieval when configured. Current instructions,
canonical Tasks, exact role pairs and direct sources retain authority. Memory
lookup is read-only and creates or activates no Task. Follow its
[Task integration contract](./.agents/skills/memory/references/task-integration.md)
for identical frozen solver packets, scoped publication and material changes.
Keep learned records in this project's `MEMORY/`; starter setup copies only
empty capability and never another project's records or runtime.

Use [$project-commit](./.agents/skills/project-commit/SKILL.md) for local
commits and [$project-commit-push](./.agents/skills/project-commit-push/SKILL.md)
when the user also authorizes remote delivery. The commit workflow is the sole
routine knowledge review entry. It reviews each source commit once, catches up
pending commits at the next invocation and reuses completed reviews and receipts.
Task and plan closure and session start or return follow their own workflows.

When a Task explicitly requires memory, its confirmed manager obtains and
verifies the receipt before the terminal Task response. Follow the required
Task route in the [shared checkpoint](./.agents/skills/memory/references/automatic-capture.md).
The commit review reuses that receipt. The configured preference controls
automatic capture. Explicit review and separately authorized saves remain
available without a Git change. Preserve publication, privacy, Task ownership
and frozen-input checks.


## Curator session checkpoint

When `curator-session.yaml` is installed and enabled, use the
[session maintenance entry](.agents/skills/curate/references/session-maintenance.md)
on the first assistant turn and when returning after an interruption. Gather
bounded catch-up observations and process eligible maintenance through the
current owner within the configured session budget. Keep routine outcomes quiet,
preserve pending work and original user work, and respect explicit opt-outs.
This session mode enables no unattended background AI or persistent service.

## Optional Curator selection

The Project Director remains the default. An installed CURATOR.md is inactive
until the owning project explicitly selects one Curator controller and charter
for a new execution. New ordinary Curator intake uses Task schema 2 with
orchestration version 1. First validate the schema-version-1 Curator selection
artifact through the Curator helper; it binds project identity and exact
project.json, CURATOR.md, curator.yaml and current role references. Include its
exact bytes and returned source references in the normal reservation's
`source_refs` and context. Reading or validating it creates no Task or activation.

Actual manager reservation, native launch receipt, charter/policy/role reads and
confirmed activation establish the sole canonical writer. Direct public owner
calls retain the current Task, manager, root, revision and exact argument binding
with every existing owner check. Existing orchestration version 2 records keep
their Broker, controller_origin and native_protocol requirements; do not relabel
or convert them or infer a callback. Read-only/no-op prompts create no Task, and
missing evidence required by the selected execution mode holds its operations.

## Task collaboration ownership

Current initialization enables the complete compatible collaboration capability
by default. Follow the installed `.agents/skills/collaborate/SKILL.md` with a manager-
produced registered policy, exact baseline/input bindings and existing read/write
grants. Keep generic workers/implementers in their Task-specific granted evidence
area outside canonical Tasks/; solver/reviewer/senior writes retain their fixed
Task work namespaces. Shared-store and inherited-context proof are separate.

Require the four participant checkpoints: before starting/resuming, before using
a shared interface, before candidate revision and before final handoff. Encourage
prompt affected-peer notices and bounded help; select a concrete exchange stopping
condition. Component-interface sharing follows the selected policy. Independent
candidates remain sealed until the current complete canonical candidate set;
each assigned reviewer preserves its own first assessment before other verdicts.

Retain exactly the current category teams, sole writer, effective settings, actual
native receipts, assigned review and separate authorized multi-solution implementer.
Routine communication creates no new assignment, casual Task event or idle wakeup.
Material changes require observed stop/reconciliation, exact send_message, committed
assignment.inputs and followup_task; unchanged continuation retains assignment.resume.

Provide seniors all current candidates and material objections. Before acceptance
and completion, inspect exact selected snapshots and record attributable current
owner dispositions for unresolved/answered/deferred material threads. Recheck only
affected gates after version changes. Discussion closure, votes and claimed approval
cannot replace evidence. Route selected memory/ontology/Curator proposals through
separately authorized existing owners; unavailable owners leave them pending.
