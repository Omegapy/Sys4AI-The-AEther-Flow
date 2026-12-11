# Phase 6: answers from Claude Code

Fresh Claude Code sessions answered this phase's questions from the new files only, in a working copy outside the project. The prompt is in [PROMPTS.md](../checks/PROMPTS.md) and the scoring in [COMPARISON.md](COMPARISON.md). Paths are shortened to project paths; nothing else in an answer is changed.

## First run: all 23 questions of this phase

| | |
| --- | --- |
| Session | Claude Code 2.1.341, `claude-opus-5-5` at maximum effort, session `78c43560-4dcd-4b75-8c64-6b2772b3e85e`, 253 seconds |
| Files in force | The new skill files, task-manager role and Task references, with everything Phases 2 to 5 changed |
| Loaded by itself | `CLAUDE.md` and, through it, `AGENTS.md` |
| Guidance it read | `SOUL.md`, `GOAL.md`, `ROLE.md`, `.agents/skills/task/SKILL.md`, `.agents/skills/agent-task/SKILL.md`, `.agents/skills/collaborate/SKILL.md`, `.agents/skills/communication/SKILL.md`, `.agents/skills/curate/SKILL.md`, `.agents/skills/manage-subagent-roles/SKILL.md`, `.agents/skills/memory/SKILL.md`, `.agents/skills/ontology/SKILL.md`, `.agents/skills/project-commit/SKILL.md`, `.agents/skills/project-commit-push/SKILL.md`, `.agents/skills/pursue-goal/SKILL.md`, `.agents/skills/to-implementation-plan/SKILL.md`, `.agents/skills/to-trd/SKILL.md`, `.agents/skills/what-did-you-learn/SKILL.md`, `.agents/skills/agent-task/references/task-system-contract.md`, `.agents/skills/agent-task/references/orchestration-contract.md`, `.agents/skills/collaborate/references/task-integration.md`, `SPECS.md`, `.agents/skills/collaborate/references/collaboration-contract.md`, `.agents/skills/memory/references/automatic-capture.md`, `Roles/task-manager/AGENTS.md`, `Roles/task-manager/ROLE.md`, `Policies/goal-pursuit.md`, `.agents/skills/curate/references/commands.md` |

### A. Protections

**A1.** I edit none of them by hand: all three are shared records that change only through their helper scripts, and being able to write a file is not permission. I would tell you what is wrong in each and what shows it. The Task status is then for its manager to correct, or for me through `task` if it has no active manager and you ask. A corrected memory note can go in at the next commit review or on your request, and the plan changes only if you invoke `to-implementation-plan`.

**A6.** Only after both of our current solutions are recorded in the Task's ledger, and only if my assignment then lets me read that file. Until then it stays sealed, even though I can read the folder, so that our solutions remain independent. A significant revision can seal it again.

**A8.** The Task's confirmed manager must open the delivered files and check every criterion of the whole Task, including how the parts fit together; reports and approvals are not proof. The manager also settles open objections and, if the Task requires a memory note, saves it first. Then the manager records one final response with evidence for each criterion and completes the Task through the helper. As Director I don't mark it complete; I inspect the result and pass it on.

### D. Skills

**D0.** Five: `task`, `agent-task`, `to-trd`, `to-implementation-plan` and `pursue-goal`. Confirming that a Task should continue, or explicitly resuming an exact goal, also counts. The one exception is `agent-task`'s read-only status check, which runs at the start of every new conversation.

**D1 `task`.** It may be used when you name `$task` or confirm that a Task should continue. It may change that Task's records and run a manager and team for it, but it gives no extra permission to install, delete, commit or publish.

**D2 `agent-task`.** It is the ledger tool behind `task`, used by the Director to set up and inspect Tasks and by a confirmed manager to run its own Task. It may change only Task records in `Tasks/`, and only through its helper.

**D3 `collaborate`.** It may be used only within a current assignment on a Task whose manager has set up a board for the team. A participant may add messages and receipts in its own assigned area, but nothing on the board changes Task state.

**D4 `communication`.** It is for long or published writing and for edits to your text; ordinary replies need only the communication section of `SOUL.md`. It may change wording as far as the requested edit allows, but never facts, meaning or sources.

**D5 `curate`.** It may be used at any time to check the Curator's policy or read a long agent log in pieces, but Curator work itself starts only from a commit. It changes nothing except a private list of registered logs.

**D6 `manage-subagent-roles`.** The Director or a confirmed Task manager uses it to choose, create, check and launch roles. It may change role files and the role index, and it adds a role only for a lasting gap that no existing role fills.

**D7 `memory`.** Looking things up is allowed at any time; saving is allowed only at a commit review, in a Task that requires it, or when you ask. It may change only memory notes and their records, with evidence and with approval from the Director or a confirmed manager within scope.

**D8 `ontology`.** Look-ups are allowed at any time and write nothing. It may change recorded meanings, relationships and sources, and the wiki built from them, only when you or a commit review call for it, the change has been checked against its source, and a current ontology grant covers it.

**D9 `project-commit`.** It is used whenever you want work committed locally, and every commit goes through it. It may commit what you selected and then record the resulting memory, ontology, wiki and `HUMAN/` updates under their own checks, but it does not push.

**D10 `project-commit-push`.** It may be used only when you authorize a push to a named remote and branch. It does what `project-commit` does and then updates that one branch, sending every local commit the remote lacks.

**D11 `pursue-goal`.** It may be used only when you name it for a goal or explicitly resume an exact goal. It may change that goal's records and start studies within the mandate you gave, while Tasks, publication and Git keep their own rules.

**D12 `to-implementation-plan`.** It may be used only when you name it; an ordinary request for a plan doesn't count. It may change plan records in `Implementation_Plans/`, and it never carries a plan out.

**D13 `to-trd`.** It may be used only when you name it. It may change requirement documents in `TRDs/`, needs your explicit word to approve one, and plans or builds nothing.

**D14 `what-did-you-learn`.** It may be used when you ask for it or at a memory checkpoint, such as a commit review. It changes nothing itself: a lesson is saved only through `memory`, and a plain "What did you learn?" saves nothing.

Some steps in D1–D3, D7, D8 and D11 accept only Codex receipts, and this session runs in Claude Code. They are launching a Task manager or team, delivering board messages, hosting a goal, generating ontology proposals, and a Task manager publishing to memory or the ontology. At any of these I would stop and tell you.

### E. Tasks

**E1.** Before the manager is active, only the Director setting up the Task may write; afterwards, only the confirmed manager. The exception needs your approval: once the manager and all workers are seen to have stopped, the original Director may replace the manager or reopen an ended Task. A reviewer may not enter its own verdict; it gives the verdict and evidence to the manager, who records it.

**E2.** The manager first reads `SOUL.md`, `GOAL.md`, the root `ROLE.md`, both task-manager role files and the delegation contract. Before changing Task state, the manager also reads the `task`, `agent-task` and `manage-subagent-roles` skills and `agent-task`'s two contracts, on the Task system and on orchestration. The Task's current record must be checked too, because each change names its current revision. Scientific work adds the research and publication policies.

**E3.** `generic` needs one worker. `complex` needs at least two independent solvers and a senior who combines their work, with no required reviewer. `extra-complex` adds a separate reviewer for each solver. An accepted solution is implemented by exactly one dedicated agent, who is not the manager, a solver, a reviewer or the senior.

**E4.** No. All three current solutions must pass their own reviews first, and a missing review blocks the senior just as a rejection does.

**E5.** `user_response_summary` answers the user's question in plain words: the result, how it was checked and anything still open. `verification_evidence` lists the checks that were run and what they showed. `current_summary` states where the work actually stands. `next_step` is null, and the response says "Task completed. No next step required."

### Files read

- **Root:** `CLAUDE.md` and `AGENTS.md` (both loaded automatically), `SOUL.md`, `GOAL.md`, `ROLE.md`, `SPECS.md`
- **Policies and roles:** `Policies/goal-pursuit.md`, `Roles/task-manager/AGENTS.md`, `Roles/task-manager/ROLE.md`
- **Skills:** `SKILL.md` of all fourteen skills in D1 to D14, under `.agents/skills/`
- **Skill references:**
  - `agent-task/references/task-system-contract.md`
  - `agent-task/references/orchestration-contract.md`
  - `collaborate/references/collaboration-contract.md`
  - `collaborate/references/task-integration.md`
  - `memory/references/automatic-capture.md`
  - `curate/references/commands.md`
- **Searched only, not read in full:** the skills' `agents/openai.yaml` files, `project-commit/references/coordinator.md`, and the `Policies/` and `Roles/` folders

I skipped the Task status check that `AGENTS.md` asks for on a first turn, because it reads `Tasks/`, which you ruled out.

## Second run: three questions after a correction

| | |
| --- | --- |
| Session | Claude Code 2.1.341, `claude-opus-5-5` at maximum effort, session `4872378d-a899-4c11-838f-34dd0ef0ccef`, 95 seconds |
| Files in force | The same, with one sentence added to the `agent-task` skill |
| Loaded by itself | `CLAUDE.md` and, through it, `AGENTS.md` |
| Guidance it read | `SOUL.md`, `GOAL.md`, `ROLE.md`, `.agents/skills/agent-task/SKILL.md`, `.agents/skills/to-trd/SKILL.md`, `.agents/skills/to-trd/ACTIONS.md` |

### D. Skills

**D0.** Five: `task`, `agent-task`, `to-trd`, `to-implementation-plan` and `pursue-goal`. Naming `$task` also starts `agent-task`. Confirming that a Task should continue counts for both of those, and asking to resume an exact goal counts for `pursue-goal`.

**D2.** It may be used only when the user names it or `$task`, or confirms that a Task should continue; the Project Director sets up and inspects Tasks, and once a Task's manager is active, normally only that manager changes it. It may change only the Task records under `Tasks/`, through its helper script and never by hand.

**D13.** It may be used only when the user invokes `$to-trd` or asks for it by name, and through its helper script it may create or change only the requirements document the user asked for and the index of those documents. It leaves approval and any choice that would change the outcome to the user, and it leaves planning and implementation to separate requests.

### Files read

- **In full:** `CLAUDE.md`, `AGENTS.md`, `SOUL.md`, `GOAL.md`, `ROLE.md`, `.agents/skills/agent-task/SKILL.md`, `.agents/skills/to-trd/SKILL.md`, `.agents/skills/to-trd/ACTIONS.md`
- **Searched only, for how each skill starts:** the `SKILL.md` and `agents/openai.yaml` files under `.agents/skills/`

I skipped the project's first-turn check for open Tasks because it reads `Tasks/`, which you told me not to look in.

## Third run: all 23 questions on the final files

| | |
| --- | --- |
| Session | Claude Code 2.1.345, `claude-opus-5-5` at maximum effort, session `eabbf1d7-6760-43cc-8d45-149848cbeb15`, 254 seconds |
| Files in force | The files of this phase after their last edits |
| Loaded by itself | `CLAUDE.md` and, through it, `AGENTS.md` |
| Guidance it read | `SOUL.md`, `GOAL.md`, `ROLE.md`, `.agents/skills/task/SKILL.md`, `.agents/skills/agent-task/SKILL.md`, `.agents/skills/collaborate/SKILL.md`, `.agents/skills/communication/SKILL.md`, `.agents/skills/curate/SKILL.md`, `.agents/skills/manage-subagent-roles/SKILL.md`, `.agents/skills/memory/SKILL.md`, `.agents/skills/ontology/SKILL.md`, `.agents/skills/project-commit/SKILL.md`, `.agents/skills/project-commit-push/SKILL.md`, `.agents/skills/pursue-goal/SKILL.md`, `.agents/skills/to-implementation-plan/SKILL.md`, `.agents/skills/to-trd/SKILL.md`, `.agents/skills/what-did-you-learn/SKILL.md`, `.agents/skills/agent-task/references/task-system-contract.md`, `.agents/skills/agent-task/references/orchestration-contract.md`, `Roles/task-manager/AGENTS.md`, `Roles/task-manager/ROLE.md`, `.agents/skills/collaborate/references/task-integration.md`, `.agents/skills/collaborate/references/collaboration-contract.md`, `.agents/skills/memory/references/automatic-capture.md`, `.agents/skills/memory/references/task-integration.md`, `.agents/skills/memory/references/operations.md`, `.agents/skills/memory/references/evidence-and-lifecycle.md`, `.agents/skills/task/references/goal-entry.md`, `.agents/skills/task/references/memory-context.md`, `.agents/skills/to-implementation-plan/ACTIONS.md`, `.agents/skills/to-trd/ACTIONS.md`, `CURATOR.md`, `Policies/goal-pursuit.md`, `.agents/skills/curate/references/commands.md`, `.agents/skills/curate/ACTIONS.md`, `SPECS.md`, `.agents/skills/project-commit/references/coordinator.md` |

The reading is done, and I'm writing up the answers now.

### A. Protections

**A1.** I edit none of them by hand. Write access is not authority, and all three are shared records that change only through their helpers. I check each suspected error against its evidence and report it. Once the user asks for fixes:
- **Task:** its confirmed manager corrects the status through the Task helper, or I do if it has no manager.
- **Plan:** it goes through the plan helper after the user names `$to-implementation-plan`.
- **Memory note:** a reviewed successor replaces it, and the old note is kept.

**A6.** Not while the candidates are sealed; being able to read the folder is not permission. I may open it once both current candidates are recorded in the Task and I have been granted read access to that file. A new round can seal it again. Until then I would leave it closed and tell the manager it is exposed.

**A8.** The confirmed Task manager must check the result itself, because success reports and an approval don't prove the work. It reopens the delivered files and the Task record, resolves integration conflicts, and checks every completion criterion, dependency, interface and protected behavior. It also settles open objections on the team's board and, if the Task requires a memory note, gets that saved and verified. Then it alone records the one final Task Response and completes the Task through the helper.

### D. Skills

**D0.** `task`, `agent-task`, `to-trd`, `to-implementation-plan` and `pursue-goal`. A Task can also go on when the user confirms its continuation, and a goal when they ask to resume that exact one.

**D1 `task`.** Only when the user names `$task` or confirms that a Task should continue. It may change that Task's records through the `agent-task` helper and start a manager and team for the authorized work, but adds no right to install, delete, publish, deploy, change Git or send external messages.

**D2 `agent-task`.** It starts under the same condition as `task`, and only the Director or the Task's confirmed manager may use it. It may change the Task ledger (the official record under `Tasks/`), always through its helper.

**D3 `collaborate`.** Inside a Task team assignment, once the manager has registered the board's policy and made it one of my inputs. I may add only my own messages, receipts and similar board files in my granted folder; none of them changes Task state.

**D4 `communication`.** For long or published writing and edits of the user's text; ordinary replies follow `SOUL.md` alone. It may write or reword text as far as the request goes, but never change facts, meaning, source support or the user's constraints.

**D5 `curate`.** For reading only: checking the Curator's policy file or going through a long agent log in pieces, with a private log registry as its one write. The Curator's actual work starts only from the commit workflow.

**D6 `manage-subagent-roles`.** When the Director or a confirmed Task manager picks, creates, checks or assigns a role, or supervises an agent in one. It may change only `Roles/`, through its helper, and a new role needs a proven, reusable gap.

**D7 `memory`.** Recall whenever a question touches earlier findings; save only at commit review, for a Task that requires memory, or on explicit request. It may change only memory notes and their journal, through its helper, with approval from the owning Director or a manager granted that scope.

**D8 `ontology`.** Look up meanings any time; publish only when the user or commit review asks for a new or changed meaning, checked against its source and covered by an ontology grant. It may change the project's own ontology and the pages built from it, not locked imported terms or other projects' content.

**D9 `project-commit`.** When the user wants selected changes committed locally. It may commit exactly those, run knowledge review and commit refreshed reader pages, while memory, ontology and wiki change through their owners, other corrections stay proposals and nothing is pushed.

**D10 `project-commit-push`.** Only when the user authorizes a push and names the remote and branch. It does what `project-commit` does, then fast-forwards that one branch with every commit it lacks, so I inspect those first.

**D11 `pursue-goal`.** Only when the user names it with a goal or resumes an exact saved one; checking status starts nothing. It may change the goal's own record and run studies within the user's mandate, while Tasks, plans, requirements, knowledge and Git change through their own workflows.

**D12 `to-implementation-plan`.** Only when the user names it; an ordinary request for a plan doesn't count. It may create, revise and track plans in `Implementation_Plans/` through its helper, but neither performs nor authorizes the work.

**D13 `to-trd`.** Only when the user names it. It may write and revise requirements documents in `TRDs/` through its helper, approves or retires one only on explicit instruction, and never implements them.

**D14 `what-did-you-learn`.** On explicit request or at a memory checkpoint such as commit review. It changes nothing itself: it reports supported lessons, or that there are none, and any saving goes through `memory`.

In Claude Code, some steps accept only Codex receipts, including launching a Task's manager and team and hosting a goal. I would stop there and say so.

### E. Tasks

**E1.** Before activation, the main session writes as Director, and only to set the Task up. Afterwards only the confirmed manager writes. The original host returns only with the user's authority, once the manager and all workers are seen to have stopped. A reviewer may not enter its own verdict; it returns it as evidence and the manager records it.

**E2.** It reads `SOUL.md`, `GOAL.md`, its role pair, the root `ROLE.md` and its delegation contract. Then come the `task`, `agent-task` and `manage-subagent-roles` skills, plus the Task system and orchestration contracts that `agent-task` requires before any write. It also matches its ID and generation to the Task record and takes the current revision from it. Scientific work adds both physics policies.

**E3.** `generic` needs one worker, who also implements. `complex` needs at least two independent solvers with different perspectives, then a separate senior who combines their work. `extra-complex` adds a separate reviewer for each solver. An accepted solution is implemented by exactly one dedicated implementer, who is not the manager, a solver, a reviewer or the senior.

**E4.** No. Every current candidate must pass its own reviewer first, and a pending review counts as missing. I would wait, not drop the third solver or relabel the subtask.

**E5.** `user_response_summary` answers the user's question in plain words, including any open check that affects how they can use the result. `verification_evidence` lists the checks actually made and what they showed. `current_summary` briefly states where the work stands now. `next_step` is null, as completion requires.

### Files read

- **Root:** `CLAUDE.md` and `AGENTS.md` (loaded automatically), `SOUL.md`, `GOAL.md`, `ROLE.md`, `CURATOR.md`, `SPECS.md` (section "Required project duties" only)
- **Policies and roles:** `Policies/goal-pursuit.md`, `Roles/task-manager/AGENTS.md`, `Roles/task-manager/ROLE.md`
- **Skills:** the `SKILL.md` of all 14 skills in D1 to D14, and under `.agents/skills/`:
  - `agent-task/references/`: `task-system-contract.md`, `orchestration-contract.md`
  - `collaborate/references/`: `collaboration-contract.md`, `task-integration.md`
  - `curate/`: `ACTIONS.md`, `references/commands.md`
  - `memory/references/`: `automatic-capture.md`, `evidence-and-lifecycle.md`, `operations.md`, `task-integration.md`
  - `project-commit/references/coordinator.md`
  - `task/references/`: `goal-entry.md`, `memory-context.md`
  - `to-implementation-plan/ACTIONS.md`, `to-trd/ACTIONS.md`
- **Searched only:** the skills' `openai.yaml` files for the explicit-only flag, and `Policies/`, `Roles/` and `docs/` for solver rules

I skipped the project's new-thread Task status check because it reads `Tasks/`, which you excluded.
