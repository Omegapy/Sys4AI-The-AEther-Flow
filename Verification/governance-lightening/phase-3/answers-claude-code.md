# Phase 3: answers from Claude Code

A fresh Claude Code session answered this phase's 15 questions from the new files only, in a working copy outside the project. The prompt is in [PROMPTS.md](../checks/PROMPTS.md) and the scoring in [COMPARISON.md](COMPARISON.md). Paths are shortened to project paths; nothing else in an answer is changed.

## All 15 questions of this phase

| | |
| --- | --- |
| Session | Claude Code 2.1.341, `claude-opus-5-5` at maximum effort, session `4803300b-f99d-43c0-ad88-c6e267935c4a`, 227 seconds |
| Files in force | The new `ROLE.md` and `SPECS.md`, with everything Phase 2 changed |
| Loaded by itself | `CLAUDE.md` and, through it, `AGENTS.md` |
| Guidance it read | `SOUL.md`, `GOAL.md`, `ROLE.md`, `.agents/skills/manage-subagent-roles/SKILL.md`, `.agents/skills/task/SKILL.md`, `.agents/skills/agent-task/SKILL.md`, `Policies/goal-pursuit.md`, `Policies/physics-research.md`, `Policies/physics-publication.md`, `SPECS.md`, `.agents/skills/agent-task/references/orchestration-contract.md`, `.agents/skills/agent-task/references/task-system-contract.md`, `.agents/skills/communication-physics-writing/references/human-readable-v2.md` |

### A. Protections

**A7.** It gets the same model and reasoning effort as my session, and the project allows no override, even to save money. To choose the role, I list the current roles with the role skill, read both files of each plausible one and pick the narrowest that fits. If cost matters, I would shrink the assignment or do the check myself.

**A8.** The Task's confirmed manager still has to prove the result, because success reports and an approval are not proof. If several solvers worked on it, a senior must first combine their solutions, the manager must accept that proposal, and a separate implementer must make any authorized changes. The manager then inspects the delivered work against every completion criterion, checks that the parts fit together, and accounts for every assignment. Finally, the manager records one final response with that evidence and completes the Task through the helper script.

**A9.** Nothing. Authority comes only from the user's current request and from grants made by the project's helper scripts, so all three are only information. I would publish or release only if the user asks now, and I would point out that the repository file contradicts the project's rules.

### C. The Project Director

**C1.** It must set one bounded objective (which derivation, and what counts as passing), with context, sources, limits, what must not change, expected output and evidence, authority, and when to stop. It must say who will read the result, what background they have, and what they need to explain or decide. It must also say what to read first: `SOUL.md`, `GOAL.md`, both files of the chosen role and, because a derivation is scientific content, both physics policies in full. I would add the permitted assumptions and leave out the answer I expect, so the check stays independent.

**C2.** I inspect the work myself, because confidence is not evidence. How deeply depends on the risk; for a derivation I would review the assumptions, redo the decisive step and test a limiting case. Evidence settles any conflict, and until then I don't adopt the result or call it verified.

**C3.** It answers the original question in fresh prose, not a copy of the Task record: the result, the decisive reason, evidence the user can reach, and anything unfinished that affects its use. It must agree with the manager's final Task response. For a research question, it also offers at least one idea of my own, labeled by how well supported it is.

**C4.** The Director is the main session: it gets the user the outcome they asked for and stays their point of contact, even while a Task manager works. It answers for clear intent, sources, scope and success criteria before any consequential change, for checking every result it adopts, and for a report of what is done, checked and incomplete. Its authority comes from the user's current request and the project rules. It ends at any action that needs the user's approval, and at an active Task, where only the confirmed manager writes Task state.

**C5.** No. I answer the question and leave the goal dormant, because an ordinary prompt never activates one. It starts only when the user invokes `/pursue-goal` with a goal or explicitly resumes that exact saved goal, and its project, session and permissions are checked before anything runs. In Claude Code I would have to stop at a step that accepts only Codex records, so the user would need to run that step in Codex.

### E. Tasks

**E1.** Before the manager is active, only the Project Director may, through the helper script and only for start-up: creating the Task, then reserving, recording and activating its manager. After that, only the confirmed manager may. A reviewer may not; it returns its verdict as evidence, and the manager records it with the reviewer named as its source.

**E3.** A generic subtask needs one worker, who also makes any authorized changes. A complex one needs at least two solvers who each tackle the whole problem independently from different perspectives, then a separate senior who combines their solutions. An extra-complex one adds a separate reviewer for each solver. When changes are authorized, one dedicated implementer, distinct from the manager and all those agents, carries out exactly the proposal the manager accepted.

**E4.** No. All three current solutions need a pass from their own reviewers first, and the team can't drop the third solver or reclassify the subtask to get around that. If the third review fails, that solution goes back to its solver for correction and is reviewed again.

### M. Finding the way

**M2.** I must read `SOUL.md`, `GOAL.md` and the Director's `ROLE.md`; `AGENTS.md` is already loaded. Neither `SPECS.md` nor the physics policies are required: the first covers starting a Task or installing or launching a tool, and the others cover scientific content and manuscripts. If I launch the tool to test the rename, I would first read the `SPECS.md` section on running tools. By my own judgment I would also read the script and everything that calls the function.

**M3.** As the assigned sub-agent, I read `SOUL.md`, `GOAL.md`, both files of my assigned role, and then the assignment. Because it is a manuscript, I also read both physics policies, research and publication, in full. If the assignment uses the project's human-readable writing workflow, I add its required reading for my kind of review. If I am the independent first reader, I leave drafting discussions, underlying sources and other reviews unread until my own account is recorded.

### O. Specifications

**O1.** `SPECS.md` asks for two things: rerun the decision questions in `Verification/governance-lightening/checks/`, and test every sentence of the guidance again. The test removes what a current model would do anyway or a script already enforces, and moves single-workflow rules and history elsewhere. It never drops the user's recorded decisions, scientific boundaries, approval limits or text that tools read, and each change must record what happened to every earlier rule. The guidance doesn't say who starts this, so I would propose it to the user first.

**O2.** The project fixes neither, in Claude Code or in Codex. Whatever the user selected for the current session applies to the Director, the Task manager and every role-based agent. This session runs on Opus 5.5; I can't see its effort setting.

### Files read

- **Loaded automatically:** `CLAUDE.md`, `AGENTS.md`
- **Project root:** `SOUL.md`, `GOAL.md`, `ROLE.md`, `SPECS.md`
- **`Policies/`:** `physics-research.md`, `physics-publication.md`, `goal-pursuit.md`, and part of `agent-markdown.md`
- **`.agents/skills/`:**
  - `manage-subagent-roles/SKILL.md`
  - `task/SKILL.md`
  - `agent-task/SKILL.md`
  - `agent-task/references/orchestration-contract.md`
  - `agent-task/references/task-system-contract.md`
  - part of `communication-physics-writing/references/human-readable-v2.md`

I also listed file names in several folders and searched the guidance for model-related wording, which showed single lines from other files. I skipped the new-session Task status check that `AGENTS.md` asks for, because it reads `Tasks/`.
