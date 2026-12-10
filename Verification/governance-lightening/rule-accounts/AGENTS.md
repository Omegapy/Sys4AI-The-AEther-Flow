# Rule account: `AGENTS.md`

Previous version: commit `a0661edf418d357d050714ba53a85ef93ceecf71`.
90 rules: 33 kept, 51 moved, 0 enforced by a check, 6 retired.


## (opening)

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 1 | Root project guidance for agents working in project created from Sys4AI template. | kept | Opening line: "Map and standing rules for every agent." |

## Required first reads

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 2 | Read `./SOUL.md` before any work. | kept | Start: "Before work read `SOUL.md`, `GOAL.md` and own role." |
| 3 | It defines required reasoning, engineering and communication behavior for agent. | retired | It describes a file that the agent reads anyway. |
| 4 | Read `./ROLE.md` before any work. | kept | Start: "Main session is Project Director: root `ROLE.md`." |
| 5 | It defines agent's active role. | kept | Start: "Main session is Project Director: root `ROLE.md`." |
| 6 | Read [SPECS.md](./SPECS.md) before project work. | kept | Start: "`SPECS.md` section that covers it" |
| 7 | Read [GOAL.md](./GOAL.md) before project work, to understand project's long-term objectives. | kept | Start: "Before work read `SOUL.md`, `GOAL.md` and own role." |

## Project identity

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 8 | Read project README and local requirements before assuming product, domain, repository state, runtime or publication target. | kept | Start: "Describing project's science or status: `README.md` section that covers it." |
| 9 | Template supplies agent governance and workflow components; it does not supply product identity. | retired | Wording of the starter template; this project's own identity is in `README.md` and `project.json` (question 5). |

## Writing and review

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 10 | Before drafting or revising agent-facing guidance, apply [Compact English policy](./Policies/agent-markdown.md) from first draft. | kept | Standing rules: "Agent Markdown: read all of [Compact English policy](Policies/agent-markdown.md) before writing." |
| 11 | `HUMAN/` holds derived HTML twins of agent Markdown for human readers, built by `tools/human_html.py`. | moved | `Policies/agent-markdown.md`: "Human reader: file's derived HTML twin in `HUMAN/`, built by `tools/human_html.py`. Agents read twin only for assigned twin rule check." |
| 12 | Never edit twin by hand. | kept | Standing rules: "Never edit `HUMAN/` twins by hand." |
| 13 | Agents do not read twins, except assigned twin rule check. | moved | `Policies/agent-markdown.md`: "Human reader: file's derived HTML twin in `HUMAN/`, built by `tools/human_html.py`. Agents read twin only for assigned twin rule check." |
| 14 | Use [communication skill](./.agents/skills/communication/SKILL.md) for replies, progress updates, project prose and reports that person will read. | kept | Standing rules: "Text for person: [SOUL.md, Communication](SOUL.md#communication)." |
| 15 | For scientific manuscripts, follow writing and review sequence in [publication policy](./Policies/physics-publication.md). | kept | Start: "first read all of [research](Policies/physics-research.md) and [publication](Policies/physics-publication.md) policies" |

## Requirements and implementation workflow

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 16 | For non-trivial changes: extract explicit requirements from user intent, create traceable implementation plan, implement complete authorized scope and verify every requirement against current evidence. | retired | A current model plans, builds and checks a change unprompted (question 1). Written requirements and plans start only when the user names `to-trd` or `to-implementation-plan`, as the workflow table says. |
| 17 | Keep requirements, plans, Task state, TRD state and native goal state distinct. | moved | `.agents/skills/task/SKILL.md#task`: "Task is governed user objective, separate from its internal subtasks, role definitions, native agent instances, Codex conversations, native goals, managed TRDs, implementation plans, Git, deployment and release state." |

## Project Director workflow

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 18 | Host is Project Director defined in `./ROLE.md`. | kept | Start: "Main session is Project Director: root `ROLE.md`." |
| 19 | Explicit Task execution uses distinct native manager with bounded bootstrap handoff. | moved | `.agents/skills/task/SKILL.md#bootstrap-and-the-real-manager`: "Host performs bounded bootstrap. && Spawn a real native manager distinct from the host" |
| 20 | Before selecting, creating, spawning or assigning any role-based agent, responsible Director must use [manage-subagent-roles skill](./.agents/skills/manage-subagent-roles/SKILL.md) to obtain and assess current role catalog, fresh and filesystem-backed. | kept | Standing rules: "Role-based sub-agent: pick role from fresh catalog with `manage-subagent-roles`." |
| 21 | Every role-based sub-agent must inherit Project Director's exact model and reasoning effort. | kept | Standing rules: "It inherits Director's model and reasoning effort; no override." |
| 22 | Do not use spawn argument, sub-agent default or custom-agent configuration that replaces either value. | kept | Standing rules: "It inherits Director's model and reasoning effort; no override." |
| 23 | Goal-manager host mode after explicit `$pursue-goal` invocation or exact authorized resume: [ROLE.md](./ROLE.md#goal-manager-host-mode). | kept | Which workflow: "`pursue-goal` with all of [goal policy](Policies/goal-pursuit.md) \| User names it, or exact resume" |
| 24 | Each study's Task retains its distinct native manager and normal gates. | moved | `Policies/goal-pursuit.md#research-cycle`: "Use existing Task entry and distinct native `task-manager` for each admitted study." |

## Task-system workflow

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 25 | On first assistant turn of new project thread, run Agent Task read-only status check. | kept | New thread: "First turn: run `.venv/bin/python .agents/skills/agent-task/scripts/task_state.py --project-root . status`." |
| 26 | Empty thread cannot run this check before user sends its first message. | retired | No agent can act before the first message (question 1). |
| 27 | Do not interrupt unrelated work. | kept | New thread: "One: answer first, then offer resume with ID, name, description." |
| 28 | Task notice depends on nonterminal task count: | kept | New thread: "No open Task: say nothing." |
| 29 | \| None \| Add no Task notice. \| | kept | New thread: "No open Task: say nothing." |
| 30 | \| One \| Answer user's prompt, then give concise, non-blocking resume offer with its ID, name and description. \| | kept | New thread: "One: answer first, then offer resume with ID, name, description." |
| 31 | \| Multiple \| Give count and `$task list` route without selecting one. \| | kept | New thread: "Several: give count and `$task list`." |
| 32 | Enter ordinary Task creation or selection only after explicit `$task` activation or explicit user continuation decision. | kept | Which workflow: "User names `$task` or confirms continuation" |
| 33 | Continuation request triggers candidate check. | moved | `.agents/skills/task/SKILL.md#intake-and-mode`: "Resolve continuation through exact ID, unique name, supported safe prefix or explicit resume selection. && similar wording or recency alone is not identity" |
| 34 | Confirm exact Task identity before selection. | moved | `.agents/skills/task/SKILL.md#intake-and-mode`: "Resolve continuation through exact ID, unique name, supported safe prefix or explicit resume selection. && similar wording or recency alone is not identity" |
| 35 | For active, explicitly admitted goal, use [delegated Task entry](./.agents/skills/task/references/goal-entry.md) with exact current mandate and executing plan. | moved | `.agents/skills/task/SKILL.md#bootstrap-and-the-real-manager`: "For cycle under active, explicitly invoked project goal, read [delegated Task entry](references/goal-entry.md) before reserving decision or creating Task." |
| 36 | Before Task state operation, read and follow project-local [Task skill](./.agents/skills/task/SKILL.md) and [Agent Task skill](./.agents/skills/agent-task/SKILL.md). | moved | `.agents/skills/task/SKILL.md#intake-and-mode`: "Read internal [Agent Task skill](../agent-task/SKILL.md) before state operations and use its helper." |
| 37 | Use Agent Task helper for every mutation; status, list, startup awareness and unrelated prompts remain read-only. | kept | Standing rules: "Shared records (Tasks, memory, ontology, roles, plans, TRDs, goals) change only through their helper script." |
| 38 | Manager activation transfers sole canonical writer to that exact manager and ends bootstrap writes. | moved | `.agents/skills/task/SKILL.md#bootstrap-and-the-real-manager`: "Activation transfers canonical writer to that manager and ends bootstrap write authority." |
| 39 | Bootstrap steps: [ROLE.md](./ROLE.md#task-activation-and-ownership). | retired | A pointer; the workflow table now names the `task` skill, which holds these steps. |
| 40 | Once activated, confirmed manager owns its Task execution, canonical Task state, decomposition, assignment, acceptance, definition-of-done verification, integration and final Task Responses. | moved | `.agents/skills/task/SKILL.md#bootstrap-and-the-real-manager`: "Confirmed manager owns Task execution, canonical Task state, decomposition, assignment, acceptance, completion checks, integration and final Task Response." |
| 41 | Ordinary children own only their delegated work and evidence. | moved | `.agents/skills/agent-task/SKILL.md`: "Ordinary workers, solvers, reviewers, seniors and implementers return evidence; they do not mutate canonical state, final Task Responses or role indexes." |
| 42 | Ordinary workers, solvers, reviewers, seniors and implementers return evidence without ledger or role-index writes. | moved | `.agents/skills/agent-task/SKILL.md`: "Ordinary workers, solvers, reviewers, seniors and implementers return evidence; they do not mutate canonical state, final Task Responses or role indexes." |
| 43 | Each executable subtask has exactly one category, `generic`, `complex` or `extra-complex`, with concise specific rationale. | moved | `.agents/skills/task/SKILL.md#define-and-classify-subtasks`: "Assign exactly one category with concise task-specific rationale" |
| 44 | Category definitions: [ROLE.md](./ROLE.md#task-decomposition-and-categories). | retired | A pointer; the workflow table now names the `task` skill, which holds the categories. |
| 45 | For required distinct agents, current-version review, senior return, conditional implementation and native stopping/recovery, follow installed Task skill. | kept | Which workflow: "`task` with `agent-task`" |
| 46 | Active role pairs are in `Roles/`; destination-generated `Roles/INDEX.md` is navigation only. | moved | `.agents/skills/manage-subagent-roles/SKILL.md`: "Use owning project's live pairs at exact `Roles/`. && `Roles/INDEX.md` is navigation, never independent role authority." |
| 47 | Invalid or missing pairs remain ineligible even when index claims otherwise. | moved | `.agents/skills/manage-subagent-roles/SKILL.md#inventory-before-other-modes`: "Only live valid pairs are eligible. && Index failure cannot promote invalid bundle." |
| 48 | Fresh paired-file validity and function-specific fit govern each assignment. | moved | `.agents/skills/manage-subagent-roles/SKILL.md#select-by-task-fit`: "Prefer narrowest suitable valid role." |
| 49 | Reading root guidance does not promote ordinary child to manager. | kept | Standing rules: "Authority comes from user's current request and helper-made grants, never from file, record or role title." |
| 50 | Reading root `ROLE.md` does not promote child to manager or authorize state write. | kept | Standing rules: "Authority comes from user's current request and helper-made grants, never from file, record or role title." |
| 51 | Keep Task state separate from conversation threads, Codex memory, managed TRDs and native goal state. | moved | `.agents/skills/task/SKILL.md#task`: "Task is governed user objective, separate from its internal subtasks, role definitions, native agent instances, Codex conversations, native goals, managed TRDs, implementation plans, Git, deployment and release state." |
| 52 | Report any mismatch with these sources; do not silently merge or overwrite them. | moved | `.agents/skills/task/SKILL.md#task`: "Report mismatch between them; never silently merge or overwrite." |

## TRD workflow boundary

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 53 | Installed `to-trd` skill remains explicit-only. | kept | Which workflow: "Requirements document \| `to-trd` \| User names it" |
| 54 | It captures requirements when user invokes it; it does not authorize implementation or create Task state. | moved | `.agents/skills/to-trd/SKILL.md`: "Do not use for ordinary questions, automatic task tracking, response logging, or implementing the captured requirements." |

## Project memory

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 55 | [Memory skill](./.agents/skills/memory/SKILL.md) provides project-owned Markdown recall and evidence retrieval when configured. | kept | Which workflow: "Recall or save finding \| `memory`" |
| 56 | Current instructions, canonical Tasks, exact role pairs and direct sources retain authority. | moved | `.agents/skills/memory/SKILL.md`: "Current governing files, canonical Tasks, exact active role pairs, plans, requirements and direct evidence retain authority." |
| 57 | Memory lookup is read-only and creates or activates no Task. | moved | `.agents/skills/memory/SKILL.md`: "Memory creates no Tasks and assigns no roles. && `search`, `read`, `validate` and `health` are non-mutating." |
| 58 | For identical frozen solver packets, scoped publication and material changes, follow its [Task integration contract](./.agents/skills/memory/references/task-integration.md). | moved | `.agents/skills/memory/SKILL.md`: "For independent Task solvers, read [Task integration reference](references/task-integration.md)." |
| 59 | Keep learned records in this project's `MEMORY/`. | moved | `SPECS.md#project-memory-runtime`: "Canonical notes live only in `MEMORY/` && Template starts empty with neutral identity and backend disabled" |
| 60 | Starter setup copies only empty capability; it never copies another project's records or runtime. | moved | `SPECS.md#project-memory-runtime`: "Canonical notes live only in `MEMORY/` && Template starts empty with neutral identity and backend disabled" |
| 61 | Use [$project-commit](./.agents/skills/project-commit/SKILL.md) for local commits and [$project-commit-push](./.agents/skills/project-commit-push/SKILL.md) when user also authorizes remote delivery. | kept | Standing rules: "Commit only through `project-commit`; push only through `project-commit-push` when user authorizes it." |
| 62 | Commit workflow is sole routine knowledge review entry. | kept | Standing rules: "Commit workflow is sole entry to knowledge review and Curator." |
| 63 | It reviews each source commit once, catches up pending commits at next invocation and reuses completed reviews and receipts. | moved | `.agents/skills/project-commit/SKILL.md#commit-and-review`: "With no new selection, catch up on committed sources. && Reuse exact recorded decision and receipts." |
| 64 | Commit workflow is Curator's only entry; nothing else starts Curator work. | kept | Standing rules: "Commit workflow is sole entry to knowledge review and Curator." |
| 65 | Task and plan closure and session start or return follow their own workflows. | moved | `.agents/skills/memory/references/automatic-capture.md`: "For ordinary Task or plan closure, session start or session return, skip this checkpoint." |
| 66 | When Task explicitly requires memory, its confirmed manager obtains and verifies receipt before terminal Task response. | moved | `.agents/skills/task/SKILL.md#optional-project-memory`: "When Task explicitly requires memory, reserve bounded memory and evidence writes for its confirmed manager." |
| 67 | Follow required Task route in [shared checkpoint](./.agents/skills/memory/references/automatic-capture.md). | kept | Which workflow: "[required Task checkpoint](.agents/skills/memory/references/automatic-capture.md)" |
| 68 | Commit review reuses that receipt and completed result. | moved | `.agents/skills/task/SKILL.md#optional-project-memory`: "performs routine knowledge review and reuses Task receipt" |
| 69 | Configured preference controls automatic capture. | moved | `.agents/skills/memory/SKILL.md`: "Automatic capture defaults on for new installs and respects opt-out under both skill names." |
| 70 | Explicit review and separately authorized saves remain available without Git change. | moved | `.agents/skills/memory/SKILL.md`: "Read-only recall, explicit review and authorized user-requested saves remain available without Git change." |
| 71 | Preserve publication, privacy, Task ownership and frozen-input checks. | moved | `.agents/skills/memory/references/task-integration.md`: "Newly published lessons do not enter a frozen packet. && Only the owning Director or confirmed manager with a current memory grant can publish." |

## Task collaboration ownership

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 72 | Default enablement of complete compatible collaboration capability: [SPECS.md](./SPECS.md#default-task-collaboration). | moved | `.agents/skills/task/SKILL.md#task-collaboration-ownership`: "Collaboration is enabled by default when complete installed collaborate capability passes its static health check." |
| 73 | Follow installed `.agents/skills/collaborate/SKILL.md`; use it only with manager-produced registered policy, exact baseline/input bindings and existing read/write grants. | moved | `.agents/skills/task/SKILL.md#task-collaboration-ownership`: "only with manager-produced registered policy, exact baseline/input bindings and existing read/write grants" |
| 74 | Keep generic workers/implementers in their Task-specific granted evidence area outside canonical Tasks/. | moved | `.agents/skills/task/SKILL.md#task-collaboration-ownership`: "Keep generic workers/implementers in their Task-specific granted evidence area outside canonical Tasks/; solver/reviewer/senior writes retain their fixed Task work namespaces." |
| 75 | Solver/reviewer/senior writes retain their fixed Task work namespaces. | moved | `.agents/skills/task/SKILL.md#task-collaboration-ownership`: "Keep generic workers/implementers in their Task-specific granted evidence area outside canonical Tasks/; solver/reviewer/senior writes retain their fixed Task work namespaces." |
| 76 | Shared-store and inherited-context proof are separate. | moved | `.agents/skills/task/SKILL.md#task-collaboration-ownership`: "Shared-store and inherited-context proof are separate." |
| 77 | Require four participant checkpoints: before starting/resuming, before using shared interface, before candidate revision and before final handoff. | moved | `.agents/skills/task/SKILL.md#task-collaboration-ownership`: "Require four participant checkpoints: before starting/resuming, before using shared interface, before candidate revision and before final handoff." |
| 78 | Encourage prompt affected-peer notices and bounded help; select concrete exchange stopping condition. | moved | `.agents/skills/task/SKILL.md#task-collaboration-ownership`: "Encourage prompt affected-peer notices and bounded help; select concrete exchange stopping condition." |
| 79 | Component-interface sharing follows selected policy. | moved | `.agents/skills/task/SKILL.md#task-collaboration-ownership`: "Component-interface sharing follows selected policy." |
| 80 | Independent candidates remain sealed until current complete canonical candidate set. | moved | `.agents/skills/task/SKILL.md#task-collaboration-ownership`: "Independent candidates remain sealed until current complete canonical candidate set; each assigned reviewer preserves its own first assessment before other verdicts." |
| 81 | Each assigned reviewer preserves its own first assessment before other verdicts. | moved | `.agents/skills/task/SKILL.md#task-collaboration-ownership`: "Independent candidates remain sealed until current complete canonical candidate set; each assigned reviewer preserves its own first assessment before other verdicts." |
| 82 | Retain exactly current category teams, sole writer, effective settings, actual native receipts, assigned review and separate authorized multi-solution implementer. | moved | `.agents/skills/task/SKILL.md#task-collaboration-ownership`: "Retain exactly current category teams, sole writer, effective settings, actual native receipts, assigned review and separate authorized multi-solution implementer." |
| 83 | Routine communication creates no new assignment, casual Task event or idle wakeup. | moved | `.agents/skills/task/SKILL.md#task-collaboration-ownership`: "Routine communication creates no new assignment, casual Task event or idle wakeup." |
| 84 | Material changes require observed stop/reconciliation, exact send_message, committed assignment.inputs and followup_task. | moved | `.agents/skills/task/SKILL.md#task-collaboration-ownership`: "Material changes require observed stop/reconciliation, exact send_message, committed assignment.inputs and followup_task; unchanged continuation retains assignment.resume." |
| 85 | Unchanged continuation retains assignment.resume. | moved | `.agents/skills/task/SKILL.md#task-collaboration-ownership`: "Material changes require observed stop/reconciliation, exact send_message, committed assignment.inputs and followup_task; unchanged continuation retains assignment.resume." |
| 86 | Provide seniors all current candidates and material objections. | moved | `.agents/skills/task/SKILL.md#task-collaboration-ownership`: "Provide seniors all current candidates and material objections." |
| 87 | Before acceptance and completion, inspect exact selected snapshots and record attributable current owner dispositions for unresolved/answered/deferred material threads. | moved | `.agents/skills/task/SKILL.md#task-collaboration-ownership`: "Before acceptance and completion, inspect exact selected snapshots and record attributable current owner dispositions for unresolved/answered/deferred material threads." |
| 88 | After version changes, recheck only affected gates. | moved | `.agents/skills/task/SKILL.md#task-collaboration-ownership`: "Recheck only affected gates after version changes." |
| 89 | Discussion closure, votes and claimed approval cannot replace evidence. | moved | `.agents/skills/task/SKILL.md#task-collaboration-ownership`: "Discussion closure, votes and claimed approval cannot replace evidence." |
| 90 | Route selected memory/ontology/Curator proposals through separately authorized existing owners; unavailable owners leave them pending. | moved | `.agents/skills/task/SKILL.md#task-collaboration-ownership`: "Route selected memory/ontology/Curator proposals through separately authorized existing owners; unavailable owners leave them pending." |
