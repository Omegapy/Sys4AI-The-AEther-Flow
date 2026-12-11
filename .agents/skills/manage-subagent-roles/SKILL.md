---
name: manage-subagent-roles
description: Discover and return project sub-agent roles with their AGENTS.md and ROLE.md paths; use when the Project Director needs to list, select, create, validate, spawn, supervise, or collect results from role-based Codex sub-agents. Do not use this skill to install missing skills or to create separate user-visible tasks.
---

# Manage Sub-Agent Roles

Pick, create and check project's roles, and run agents in them.
Role is valid pair in exact `Roles/`; `Roles/INDEX.md` is navigation, never independent role authority.
Director or exact confirmed Task manager selects and assigns roles.
Ordinary children select no project role and write no index.

## Command

```text
.venv/bin/python .agents/skills/manage-subagent-roles/scripts/role_catalog.py --repo-root . list --format json
```

`show ROLE_NAME` and `validate` are read-only too.
`create`, `reindex` and moves from earlier role folders write, only when Director or confirmed manager decides so.
[Role schema](references/role-schema.md): fields, previews and recovery.
Read-only routes never migrate.

## What helper checks

Pair's place, headings, phrases, links and digests; index drift; name collisions; lock.
Pair it calls invalid is not eligible.

## What you judge

### Choose role

Refresh catalog before each selection, creation and assignment.
Read both files of plausible candidates; compare capabilities, exclusions, authority, tools and required Codex skills with function at hand.
Prefer narrowest suitable valid role.
A role capability is not the same as a Codex skill dependency, and remembered role name or hash is history.

Reusable responsibility gap, missing skill or tool, missing permission, or Director's own work?
Only the first case enters role creation.
Role that writes agent guidance names [Compact English policy](../../../Policies/agent-markdown.md) in `--working-method`.
`create` fills every new pair from older, longer template: shorten both files by hand (this pair only) under that policy, keep what [role schema](references/role-schema.md) requires, then run `reindex` and `validate`.
Committed valid bundle with pending index needs `reindex`; do not create the role again.
Creation-only requests stop after validation.
Inventory alone creates no role, agent or Task.

### Select the goal host

After `$pursue-goal` or exact authorized resume, host reads both files of:

```text
.venv/bin/python .agents/skills/manage-subagent-roles/scripts/role_catalog.py --repo-root . show goal-manager --mode host --format json
```

Follow [goal policy](../../../Policies/goal-pursuit.md).
[Goal skill](../pursue-goal/SKILL.md) admits host and mandate; selection is only its role evidence.

### Write delegation contract

Contract states what [ROLE.md, Delegation](../../../ROLE.md#delegation) lists, with exact inputs, allowed reads and writes and checks.
Child reads `SOUL.md`, both files and contract first and returns their digests.
Do not assume that Codex automatically loaded role's nested `AGENTS.md`.

### Spawn through native Codex orchestration

Use native `spawn_agent`, `send_message`, `followup_task`, `list_agents`, `wait_agent` and `interrupt_agent`.
No shell-launched Codex process or separate user-visible task replaces native child.

- Check native capability, delegation depth and free capacity before launch.
- Child has manager's exact effective model and reasoning effort: observed equality, or verified runtime inheritance guarantee.
  Omit the `model` and `reasoning_effort` arguments; check effective `agents.default_subagent_model` and `agents.default_subagent_reasoning_effort`.
  Mismatch or doubt blocks launch; never edit user's configuration or expose credentials in it.
- Separate identity from context.
  Solver's history holds no sibling drafts, also while launches are queued: return paths, hashes and status only.
  A prompt to ignore an inherited draft is insufficient.
- With Task orchestration, reserve assignment before launch and record actual native ID and receipt.
  Uncertain launch keeps its original reservation.
- Child launches nobody unless Director grants it.

### Supervise

Follow up with same native ID; launch no duplicate.
Result names outputs, exact versions, checks and limits.
Completion message proves neither result nor free capacity: inspect files and native status.
When user changes course, stop dependent launches, interrupt, look at known edits and account for every child before replacing one.
Do not infer stopping from age or roster absence alone.

Task team follows [Task skill](../task/SKILL.md).
