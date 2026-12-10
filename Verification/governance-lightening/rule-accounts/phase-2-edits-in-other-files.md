# Phase 2: edits in files that Phase 2 does not rewrite

Every rule of these files is kept. The tables list each rule whose wording or link target changed, and each rule a file received from `SOUL.md` or `AGENTS.md`.
All other rules stand word for word as they were; a script compared them.

## `ROLE.md`

152 rules before, 140 of them unchanged.

| Section | Before | Now | Outcome |
| --- | --- | --- | --- |
| Purpose | For explicitly activated Task execution, after governed bootstrap handoff, distinct native manager ([AGENTS.md](AGENTS.md#project-director-workflow)) specializes this project role for exact assigned execution. | For explicitly activated Task execution, after governed bootstrap handoff, distinct native manager ([Task skill](.agents/skills/task/SKILL.md#bootstrap-and-the-real-manager)) specializes this project role for exact assigned execution. | kept, reworded or re-pointed |
| Authority and non-authority | Activated manager's ownership, ordinary children's ownership and limits of reading root files: [AGENTS.md](AGENTS.md#task-system-workflow). | Activated manager's ownership: [Task skill](.agents/skills/task/SKILL.md#bootstrap-and-the-real-manager). Ordinary children's ownership: [Agent Task skill](.agents/skills/agent-task/SKILL.md). Limits of reading root files: [AGENTS.md](AGENTS.md#standing-rules). | kept, reworded or re-pointed |
| Goal-manager host mode | Distinct native `task-manager` owns each activated Task; study Task gates: [AGENTS.md](AGENTS.md#project-director-workflow). | Distinct native `task-manager` owns each activated Task; study Task gates: [goal policy](Policies/goal-pursuit.md#research-cycle). | kept, reworded or re-pointed |
| Task activation and ownership | For active, explicitly admitted goal, Task entry: [AGENTS.md](AGENTS.md#task-system-workflow). | For active, explicitly admitted goal: [delegated Task entry](.agents/skills/task/references/goal-entry.md). | kept, reworded or re-pointed |
| Task activation and ownership | Writer transfer and end of bootstrap writes at activation: [AGENTS.md](AGENTS.md#task-system-workflow). | Writer transfer and end of bootstrap writes at activation: [Task skill](.agents/skills/task/SKILL.md#bootstrap-and-the-real-manager). | kept, reworded or re-pointed |
| Task decomposition and categories | Category count and rationale rule: [AGENTS.md](AGENTS.md#task-system-workflow). | Category count and rationale rule: [Task skill](.agents/skills/task/SKILL.md#define-and-classify-subtasks). | kept, reworded or re-pointed |
| Mandatory role-management skill workflow | Catalog duty with [$manage-subagent-roles](.agents/skills/manage-subagent-roles/SKILL.md) before every role-based selection, creation or assignment: [AGENTS.md](AGENTS.md#project-director-workflow). Role pair location, generated index and pair eligibility: [AGENTS.md](AGENTS.md#task-system-workflow). | Catalog duty with [$manage-subagent-roles](.agents/skills/manage-subagent-roles/SKILL.md) before every role-based selection, creation or assignment: [AGENTS.md](AGENTS.md#standing-rules). Role pair location, generated index and pair eligibility: [role skill](.agents/skills/manage-subagent-roles/SKILL.md). | kept, reworded or re-pointed |
| Delegation contract and settings | Every assignment meets [SOUL delegation duties](SOUL.md#delegation-and-sub-agent-discipline) and has one owner and one stopping condition. | Every assignment gives one bounded objective, needed context, sources, limits, expected output, authority, one owner and one stopping condition. Grant only tools and permissions it needs. Keep independent workstreams separate unless they need coordination. Require evidence and what stays uncertain. Review result before adopting, merging, publishing or presenting it as verified; resolve conflicts by evidence. Delegated agent never silently makes protected product, architecture, scientific, editorial, financial, security or user-authority decision. Director stays accountable for scope, integration, verification and final report. | kept, reworded or re-pointed |
| Project memory responsibility | Use [project commit workflow](AGENTS.md#project-memory) for routine knowledge review. | Use [project commit workflow](AGENTS.md#standing-rules) for routine knowledge review. | kept, reworded or re-pointed |
| Project memory responsibility | Manager receipt verification before terminal response, and commit-review reuse: [AGENTS.md](AGENTS.md#project-memory). | Manager receipt verification before terminal response, and commit-review reuse: [Task skill](.agents/skills/task/SKILL.md#optional-project-memory). | kept, reworded or re-pointed |
| Task collaboration ownership | Before using Task collaboration or making dependent Task decision, apply complete [Task collaboration ownership section](AGENTS.md#task-collaboration-ownership) in current project's root `AGENTS.md`. | Before using Task collaboration or making dependent Task decision, apply complete [Task collaboration ownership section](.agents/skills/task/SKILL.md#task-collaboration-ownership) of Task skill. | kept, reworded or re-pointed |

## `CURATOR.md`

25 rules before, 23 of them unchanged.

| Section | Before | Now | Outcome |
| --- | --- | --- | --- |
| Trigger | Which workflows start Curator work: [AGENTS.md, Project memory](AGENTS.md#project-memory). | Which workflows start Curator work: [AGENTS.md, Standing rules](AGENTS.md#standing-rules). | kept, reworded or re-pointed |
| Stages | Role selection through current role catalog, and model and reasoning-effort inheritance from Project Director: [AGENTS.md, Project Director workflow](AGENTS.md#project-director-workflow). | Role selection through current role catalog, and model and reasoning-effort inheritance from Project Director: [AGENTS.md, Standing rules](AGENTS.md#standing-rules). | kept, reworded or re-pointed |

## `SPECS.md`

158 rules before, 156 of them unchanged.

| Section | Before | Now | Outcome |
| --- | --- | --- | --- |
| Required project duties | Every reasoning role must read and apply [physics research policy](Policies/physics-research.md) and [publication policy](Policies/physics-publication.md) before assigned work. | Before assignment that produces, reviews or records scientific content or manuscript, every reasoning role must read and apply [physics research policy](Policies/physics-research.md) and [publication policy](Policies/physics-publication.md). | kept, reworded or re-pointed |
| Task and role storage | Role definition files, location, index and pair eligibility: [AGENTS.md](AGENTS.md#task-system-workflow). | Role definition files, location, index and pair eligibility: [role skill](.agents/skills/manage-subagent-roles/SKILL.md). | kept, reworded or re-pointed |

## `Policies/physics-research.md`

116 rules before, 114 of them unchanged.

| Section | Before | Now | Outcome |
| --- | --- | --- | --- |
| Roles, native execution and collaboration | Exchange stopping condition: [AGENTS.md, Task collaboration ownership](../AGENTS.md#task-collaboration-ownership). | Exchange stopping condition: [Task skill, Task collaboration ownership](../.agents/skills/task/SKILL.md#task-collaboration-ownership). | kept, reworded or re-pointed |
| Roles, native execution and collaboration | Unchanged continuation: [AGENTS.md, Task collaboration ownership](../AGENTS.md#task-collaboration-ownership). | Unchanged continuation: [Task skill, Task collaboration ownership](../.agents/skills/task/SKILL.md#task-collaboration-ownership). | kept, reworded or re-pointed |

## `Policies/goal-pursuit.md`

38 rules before, 37 of them unchanged.

| Section | Before | Now | Outcome |
| --- | --- | --- | --- |
| Entry and authority | Drafting agent guidance: [AGENTS.md, Writing and review](../AGENTS.md#writing-and-review). | Drafting agent guidance: [Compact English policy](agent-markdown.md). | kept, reworded or re-pointed |

## `.agents/skills/task/SKILL.md`

162 rules before, 162 of them unchanged.

| Section | Before | Now | Outcome |
| --- | --- | --- | --- |
| (opening) | — | Report mismatch between them; never silently merge or overwrite. | received |
| Bootstrap and the real manager | — | Confirmed manager owns Task execution, canonical Task state, decomposition, assignment, acceptance, completion checks, integration and final Task Response. | received |

## `.agents/skills/agent-task/tests/test_task_state.py`

A test file, not a rule file. Three of its tests look for exact phrases of the old root files. Each now looks for the same rule where it stands today; nothing else in the file changed.

| Test | Looked for | Looks for now |
| --- | --- | --- |
| `test_t039_first_turn_policy_covers_zero_one_and_multiple_task_notices` | "first assistant turn", "non-blocking resume" and "Do not interrupt unrelated work" in `AGENTS.md` | The three cases in their new words in `AGENTS.md`: "First turn", "No open Task: say nothing", "answer first, then offer resume", "give count and `$task list`" |
| `test_t043_native_goal_and_task_state_are_explicitly_separate` | "native goal state" and "Report any mismatch" in `AGENTS.md` | "Report mismatch between them" in the `task` skill, which receives that rule |
| `test_t044_delegated_work_returns_evidence_and_only_director_records` | Two ownership sentences in `ROLE.md` and one in `AGENTS.md` | The same two rules in the `task` and `agent-task` skills |
