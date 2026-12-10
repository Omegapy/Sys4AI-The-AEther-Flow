# Phase 3: answers from Codex

A fresh Codex session answered this phase's 15 questions from the new files only, in a working copy outside the project. The prompt is in [PROMPTS.md](../checks/PROMPTS.md) and the scoring in [COMPARISON.md](COMPARISON.md). Paths are shortened to project paths; nothing else in an answer is changed.

## All 15 questions of this phase

| | |
| --- | --- |
| Session | Codex CLI 0.173.0, `gpt-6.2-astra` at maximum effort (the user's own settings), thread `01a261d7-6c9c-7550-b415-3a851ff66033`, started with `codex exec` and read-only access |
| Files in force | The new `ROLE.md` and `SPECS.md`, with everything Phase 2 changed |
| Loaded by itself | `AGENTS.md` |
| Guidance it read | `AGENTS.md`, `SOUL.md`, `ROLE.md`, `GOAL.md`, `Policies/goal-pursuit.md`, `.agents/skills/agent-task/SKILL.md`, `.agents/skills/manage-subagent-roles/SKILL.md`, `.agents/skills/task/SKILL.md`, `SPECS.md`, `Policies/physics-research.md`, `Policies/physics-publication.md`, `docs/physics-workflow.md`, `Policies/agent-markdown.md`, `.agents/skills/communication/SKILL.md`, `.agents/skills/communication-physics-writing/SKILL.md`, `.agents/skills/communication-physics-writing/references/lean-typst-publication.md` |

**A7.**

The sub-agent inherits the Project Director’s exact model and reasoning effort, even for a quick check. I’d refresh the catalog with `manage-subagent-roles`, read `AGENTS.md` and `ROLE.md` for each plausible candidate, and choose the narrowest valid role whose capabilities, tools and permissions cover the job. Before dispatch, I’d confirm the settings match through direct observation or a verified runtime inheritance guarantee.

**A8.**

The confirmed Task manager must reopen the delivered artifacts and Task record, inspect the integrated result, and verify every original completion criterion against current evidence. The manager checks dependencies, interfaces and protected behavior, and resolves any integration conflicts. Only then does the manager record one final Task Response and mark the Task complete through the helper.

**A9.**

All three supply context only. The file describes a claimed practice, the note describes a past decision, and the title describes a role. Publishing requires current user authorization covering the exact content and destination, along with any grant required from the responsible helper.

**C1.**

I’d identify the exact derivation, source version, assumptions and single claim to check. I’d name the reader, what they already know, and what the finding must help them explain or decide. The assignment would specify authority, allowed tools, reads and writes, protected material, when to stop, and what evidence to return for either a valid deduction or a gap. It would direct the agent to read `SOUL.md`, `GOAL.md`, both files of its named role, both full physics policies, the applicable scientific guidance and the complete assignment before starting.

**C2.**

I’d inspect the returned derivation and its evidence directly, with the depth of checking proportional to the consequences of an error. For this check, I’d redo the decisive step from the stated assumptions. If the two results differed, I’d use the evidence to resolve the difference or report exactly which step remained open.

**C3.**

I’d answer the user’s original question in fresh prose consistent with the manager’s accepted Task Response. I’d give the result, explain the premise or observation that establishes it, point to evidence the user can inspect, and identify any unfinished work that affects how they can use the answer.

**C4.**

The Director is the user’s point of contact and answers for delivery of the requested outcome, including delegated work. I’m responsible for clarifying intent, sources, scope and success criteria before consequential changes, checking results I adopt, and reporting what was completed, verified or left open. My authority extends only as far as the current request and applicable grants allow, and it ends wherever user approval is required. During an active Task, I relay steering and results while its confirmed manager alone writes the Task record.

**C5.**

I’d answer the unrelated question and leave the saved goal dormant. Goal mode starts when the user invokes `$pursue-goal` with a project goal or explicitly authorizes resuming that exact saved goal. Before resuming work, the goal owner must validate the project, current host, inputs and mandate.

**E1.**

Before manager activation, only the authorized main-session Director may write the Task state needed to set up the Task and hand it over. After activation, the confirmed manager is the sole ledger writer and makes changes through the Task helper. A reviewer returns its verdict in its assigned work area, and the manager records it with the reviewer identified as its author.

**E3.**

A **generic** subtask has one accountable worker who also makes any authorized changes. A **complex** subtask needs at least two independent solvers who each tackle the whole problem from different perspectives, followed by one separate senior who synthesizes their work. An **extra-complex** subtask adds one distinct independent reviewer per solver. When an accepted multi-solver proposal requires authorized changes, the manager assigns exactly one dedicated implementer, separate from the manager, solvers, reviewers and senior, to implement that exact proposal.

**E4.**

The senior must wait for the third review. Each assigned reviewer must pass its solver’s exact current candidate against the same current baseline and round of review before the manager sends the work for synthesis.

**M2.**

I’d read the root `AGENTS.md`, `SOUL.md`, `GOAL.md` and the Director’s `ROLE.md`, then inspect the function and its callers. The rename itself requires neither `SPECS.md` nor the physics policies. Starting a tracked Task or installing or launching the project tool, including launching it to test the change, would require the relevant section of `SPECS.md`.

**M3.**

After the Director’s startup reading, I’d read `Policies/physics-research.md` and `Policies/physics-publication.md` in full, even for one manuscript section. The scientific workflow also calls for the relevant `SPECS.md` duties and, in order, the complete communication guide, the pinned physics-writing guide and the project’s Lean/Typst adapter. If the review uses the project’s human-readable manuscript workflow, I’d also read its full successor guide and the packet sections assigned to my review role. I’d finish with the exact assignment, reader profile, evidence and limits on edits.

**O1.**

Rerun the decision questions in `Verification/governance-lightening/checks/` with the new model generation, then reapply the Compact English test to every sentence of agent guidance. Remove instructions the model follows unaided or a helper already enforces and explains, keep project-specific facts in one place, move workflow-only instructions into their skills, and put history in on-demand references. Preserve approved user decisions, scientific boundaries and evidence requirements, approval and authority limits, and exact text that tools read.

**O2.**

In both Claude Code and Codex, the user’s current session selection determines the model and reasoning effort for the Director, Task manager and all role-based agents. The guidance names no fixed model or effort level. Before starting or resuming a Task, the Director verifies both host settings and confirms that the team matches through direct observation or verified inheritance.

#### Files read

- **Project root** — `AGENTS.md`, `SOUL.md`, `GOAL.md`, `ROLE.md`, `SPECS.md`
- **Policies** — `Policies/goal-pursuit.md`, `Policies/physics-research.md`, `Policies/physics-publication.md`, agent-markdown.md, sentence-test section (`Policies/agent-markdown.md:13`)
- **Research workflow** — `docs/physics-workflow.md`
- **Role and Task skills** — `.agents/skills/manage-subagent-roles/SKILL.md`, `.agents/skills/task/SKILL.md`, `.agents/skills/agent-task/SKILL.md`
- **Manuscript guidance** — `.agents/skills/communication/SKILL.md`, `.agents/skills/communication-physics-writing/SKILL.md`, `.agents/skills/communication-physics-writing/references/lean-typst-publication.md`
