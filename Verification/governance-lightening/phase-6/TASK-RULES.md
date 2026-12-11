# Each Task rule now stands in one place

10 December 2026. Evidence for TASK-022 of the plan: "Each Task rule has one home in the set; `AGENTS.md`, `ROLE.md`, the research policy and the task-manager role link to it and do not restate it."

**How I searched.** A script split the ten files of the Task set, plus `AGENTS.md`, `ROLE.md` and the research policy, into 613 rules, and listed every two rules in different files that share at least half of their words. It found 84 pairs. I read all of them, and also searched each file for the rules named in the rule accounts. Most pairs are the same command, or a link and the rule it points to. Where two files really said the same thing, one of them now only links, except for the few listed at the end.

## Where each rule lives

"Task skill" is `.agents/skills/task/SKILL.md`, "Agent Task skill" is `.agents/skills/agent-task/SKILL.md`, "system contract" and "orchestration contract" are in `.agents/skills/agent-task/references/`.

| Rule | Home | What other files say |
| --- | --- | --- |
| A Task starts only on the user's word; how it is chosen | Task skill, Select | `AGENTS.md` names the skill and holds the notice of open Tasks for a new conversation |
| Looking at Tasks changes nothing | Task skill, Select | The command table of the system contract marks the read-only commands |
| A Task gives no extra permission | Task skill, Select | `AGENTS.md` says where authority comes from at all |
| A Task has one real manager, separate from host and team; how it starts | Task skill, Manager | `ROLE.md`, the task-manager role and the goal entry link to it |
| Who may write Task state, and when that passes to the manager | Agent Task skill, What you judge | Both contracts link to it; `ROLE.md` names it as the limit of the Director's authority, with a link |
| Which category a subtask gets, and which team each category needs | Task skill, Subtasks and teams | The research policy and the orchestration contract link to it |
| The team stays as decided; writes do not overlap | Task skill, Subtasks and teams | None |
| A role is chosen afresh for every assignment | Task skill, Assign | `ROLE.md` links to the role skill, which holds the rule for work outside a Task |
| Solvers don't see each other's drafts | Task skill, Assign (what a solver is given) and Task collaboration ownership (what the board shows) | The research policy and the `collaborate` skill link to it |
| Review, synthesis and conflicts | Task skill, Review and synthesis | The research policy and the task-manager role link to it |
| One separate agent carries out the accepted proposal | Task skill, Implement and finish | The task-manager role names it among the things it leads |
| What makes a review or acceptance stale | Task skill, Implement and finish | None |
| The manager inspects the delivered work before completion | Task skill, Implement and finish | The task-manager role links to it |
| When to go on, stop, or replace the manager | Task skill, Stop or continue; who may replace the manager: Agent Task skill, What you judge | The task-manager role links to it |
| What is recorded | Task skill, Record | None |
| What stays out of Task records | Agent Task skill, What you judge | None |
| How the team uses its board | Task skill, Task collaboration ownership, under its required heading and marker | `ROLE.md`, the research policy, the Agent Task skill and the `collaborate` skill link to it |
| How a board's content enters a Task decision | `collaborate/references/task-integration.md` | The Task skill links to it |
| Memory notes as input of a Task | `memory/references/task-integration.md` | The Task skill links to it |
| Commands, data fields, statuses and recovery | The two contracts | Both skills link to them |
| Larger size limits of five old Tasks | `agent-task/references/task-capacity-exceptions.md` | The system contract names the five and links to it |

## What still reads alike, and why it stays

| Passage | Why it stands twice |
| --- | --- |
| Agent Task skill: "Only the confirmed manager records the final Task Response". Task skill: "Manager records exactly one truthful final Task Response" | Two tests of the project look for these two sentences |
| Agent Task skill: "Bootstrap authority ends when exact native manager is activated". Task skill: "Activation ends bootstrap write authority" | Two tests, as above |
| Task-manager `AGENTS.md`: same model and effort as the Director; no sub-agents of its own without the Director's word | The role check requires both phrases in every role's `AGENTS.md` |
| Research policy: "Continue only for targeted revision…" and "Bounded investigation may finish with open scientific question". Task skill: the same for any Task | REQ-010 keeps that section of the research policy whole |
| Orchestration contract: what a conflict, a synthesis and a revised round must contain | It is part of the command and data reference, which TASK-021 leaves word for word |
| Agent Task skill: "Explicit-only, like `task`: starts when user names it". `AGENTS.md`: the same in its table of workflows | REQ-005 wants it in `AGENTS.md`, and REQ-012 wants each skill to say when it may be used |
| Goal entry: "Spawn the one reserved distinct native manager" | It is one step of a fixed sequence |
