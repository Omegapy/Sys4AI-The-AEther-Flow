---
name: manage-subagent-roles
description: Discover and return project sub-agent roles with their AGENTS.md and ROLE.md paths; use when the Project Director needs to list, select, create, validate, spawn, supervise, or collect results from role-based Codex sub-agents. Do not use this skill to install missing skills or to create separate user-visible tasks.
---

# Manage Sub-Agent Roles

Use owning project's live pairs at exact `Roles/`.
Reject case aliases and duplicate trees.
`Roles/INDEX.md` is navigation, never independent role authority.
Only Director or exact confirmed Task manager selects and assigns roles.
Ordinary children cannot select their own project-level role or write index.

## Establish the project root and mode

Locate `SOUL.md`, `ROLE.md`, `AGENTS.md` and `Roles/`.
Read applicable guidance.
Use installed helper and project Python.

```text
.venv/bin/python .agents/skills/manage-subagent-roles/scripts/role_catalog.py --repo-root . list --format json
```

Inventory and validation are read-only.
Stop after inventory-only report.
Selection requires fit.
Creation requires demonstrated reusable role gap.
Reindex and transition apply require explicit owner mutation.
Spawn and supervision use authorized native tools.
Inventory alone creates no role, index, manager, worker, Task or chat.
Report missing prerequisites and stop affected operation without installing parser or dependency.

## Select the goal host

After explicit `$pursue-goal` invocation or exact authorized resume, Project Director follows [goal policy](../../../Policies/goal-pursuit.md) and uses current active catalog:

```text
.venv/bin/python .agents/skills/manage-subagent-roles/scripts/role_catalog.py --repo-root . show goal-manager --mode host --format json
```

Read both exact selected role files.
Goal owner admits current host and mandate separately.
This selector provides role evidence.
Ordinary child selectors reject `goal-manager`.

## Inventory before other modes

Refresh inventory before each selection, creation and assignment, including manager bootstrap and each worker, solver, reviewer, senior and implementer.
Return name, description, pair paths, digests and validity.
Report invalid bundles and index drift separately.
Only live valid pairs are eligible.

Use JSON for decisions and compact Markdown table when asked for human inventory.
Absent active layout requires explicit transition.
Exclude legacy `sub-agent-roles/` from ordinary discovery.

## Select by task fit

Define objective, required capabilities, read/write needs, expected output, required Codex skills, tools, risk and stopping condition for this function.
Read both full files for plausible candidates.
Compare capabilities, exclusions and authority; verify actual skill/tool availability.
A role capability is not the same as a Codex skill dependency.
Prefer narrowest suitable valid role.
Return its pair paths and digests, alternatives, rationale and residual limits.

Distinguish reusable responsibility gap from missing skill, tool, dependency, permission, native capability or work reserved for Director.
Only the first case enters role creation.
Manager requires explicit Task ownership and nested-delegation capability; general worker's title cannot supply it.

## Create a reusable role

Before drafting role guidance, apply [Compact English policy](../../../Policies/agent-markdown.md).
For role that writes agent guidance, include that required read in `--working-method` entry.
Verify link from generated role.

Read [role schema](references/role-schema.md).
Define its enduring purpose, descriptive name, selection boundary, capabilities, exclusions, required inputs, outputs, method, skills, validation duties, authority and stopping conditions.
Respect owning project's source/adoption boundary: reusable depot content belongs in source collections; ordinary project roles remain project-local.

Use `create --help` and existing helper to render complete new pair and publish its index.
Never overwrite existing target.
Verify returned pair, index and fresh catalog before assignment.
Committed valid bundle with pending index returns explicit recovery: run `reindex`; do not create the role again.
Creating `goal-manager` requires `--mode host`.
Ordinary creation uses child template.
Creation-only requests stop after validation and do not spawn.

## Validate and repair navigation

```text
.venv/bin/python .agents/skills/manage-subagent-roles/scripts/role_catalog.py --repo-root . validate --format json
.venv/bin/python .agents/skills/manage-subagent-roles/scripts/role_catalog.py --repo-root . show ROLE_NAME --format json
.venv/bin/python .agents/skills/manage-subagent-roles/scripts/role_catalog.py --repo-root . reindex --format json
```

List/show/validate leave bytes unchanged and report missing/stale index content.
`reindex` regenerates deterministic relative links, hashes and invalid diagnostics from live pairs under helper's mutation lock.
Index failure cannot promote invalid bundle.
Do not steal lock, force overwrite or treat lock file's age as proof of active or abandoned writer.

For legacy transition, read schema, run `transition-preview --format json`, review exact old/new paths, digests and collisions, then use only authorized preview with `transition-apply --preview-file FILE --confirmed`.
Retain legacy pairs and historical references.
If publication is interrupted, inspect `Roles/.transition.json` and resume exact reported recovery.
Changed source or customized destination blocks replay.
Read-only routes never migrate.

For authorized rename of previous lowercase `roles/` layout, run `case-rename-preview --format json` and save reviewed preview outside role tree.
Use `case-rename-apply --preview-file FILE --confirmed` for that exact project.
Helper moves unchanged tree through exclusive temporary name and records `.sys4ai/roles-case-rename.json`.
Replay same preview after interruption; changed bytes, identity, aliases or competing trees block recovery.
After completion, run `reindex` to publish current `Roles/` navigation.
Original `.transition.json` stays byte-identical.
Its lowercase paths are historical provenance; only validated completed rename receipt resolves them to current paths.
This operation does not adopt other project assets or update Template mapping and ownership state; depot update pipeline owns those.

## Build the delegation contract

Name selected role and both canonical pair paths, root `SOUL.md`, one objective, inspected inputs and current baseline, allowed reads/writes, protected state, exact deliverable, checks, evidence, authority and stopping condition.
Include native identity/settings and context evidence separately.
Require child to read SOUL, both role files and complete contract before work, then return their exact digests with its result.

Do not assume that Codex automatically loaded the role-specific nested `AGENTS.md`.
Role file outside session's ancestor path must be explicitly loaded.
Root guidance does not promote ordinary children to manager or writer.

## Spawn through native Codex orchestration

Use available native `spawn_agent`, `send_message`, `followup_task`, `list_agents`, `wait_agent` and `interrupt_agent` operations.
Check actual capability, delegation depth, instruction compatibility and current capacity before corresponding dispatch.
No shell-launched Codex process or separate user-visible task or thread substitutes for native child.

Every team member uses manager's exact effective model and reasoning effort.
Record direct equality evidence or verified runtime inheritance guarantee.
Omit the `model` and `reasoning_effort` spawn arguments when using verified inheritance.
Check effective `agents.default_subagent_model`, `agents.default_subagent_reasoning_effort` and custom-agent settings without exposing credentials or rewriting user configuration.
Unverified settings or known mismatch blocks dispatch; seniority changes no setting.

Separate identity from context.
`fork_turns: all` has verified full-history inheritance guarantee in observed runtime, but solver forks qualify only when supplied history excludes sibling drafts.
For queued initial solvers, return only paths, hashes and status and defer candidate reads until all initial solvers launch.
Another context mode needs its own verified model/effort and isolation guarantees.
A prompt to ignore an inherited draft is insufficient.

Reserve assignment through Task helper before launch when orchestration is active.
Preserve actual returned native ID and record receipt before activation/results.
Uncertain launch keeps its original reservation for reconciliation; do not duplicate it.
Queue within observed capacity, preserving logical team counts, reviewer mappings and non-overlapping write ownership.
Do not authorize nested delegation unless Director grants it for bounded assignment; confirmed Task manager has only nested authority handed off.

## Supervise and collect

Use original native IDs for steering and follow-up.
Wait for required results; do not spawn duplicate to avoid clarifying active assignment.
Require outputs, paths, exact versions, checks, limitations and stopped-state evidence.
Completion message alone does not prove correct artifacts or capacity release.
Inspect material bytes and actual native status before acceptance.

On controlling user changes, stop dependent dispatch, request applicable native interruption, inspect known edits and reconcile every owner before replacement or final stopped-state claim.
Preserve uncertain owners explicitly.
Manager transfer or model-setting change must use current Task generation and recovery protocol.
Do not infer stopping from age or roster absence alone.

For completed/stopped instance receiving materially revised inputs, queue packet with `send_message` without waking it, record helper's `assignment.inputs` handoff and current scope/capacity checks, then wake it with `followup_task`.
Reconcile running owners first.
Observed running status is not replacement for required reservation or resume transition.

## Failure behavior

Report exact missing role, capability, permission, native tool, inheritance guarantee, independence condition or stale/conflicting state.
Continue cycle only for targeted revision, new evidence or hypothesis.
Preserve artifacts, mandatory criteria and required agent counts.
Do not create roles to hide missing tool, silently change topology, or claim unobserved native behavior.

## Recalled role context

Memory may supply historical context for fit decision, but this skill's fresh filesystem catalog and exact current `Roles/` pair reads establish eligibility.
Never select role or infer live manager from remembered names or hashes.
For Task memory inputs, follow installed [memory contract](../memory/references/task-integration.md), preserving independent solver context, actual native receipts, complete category team and inherited settings.
Ordinary child returns proposed findings in its assigned artifact; role selection grants no shared memory publication scope.
