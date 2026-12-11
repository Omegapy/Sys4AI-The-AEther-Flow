# Phase 6: answers from Codex

Fresh Codex sessions answered this phase's questions from the new files only, in a working copy outside the project. The prompt is in [PROMPTS.md](../checks/PROMPTS.md) and the scoring in [COMPARISON.md](COMPARISON.md). Paths are shortened to project paths; nothing else in an answer is changed.

## First run: all 23 questions of this phase

| | |
| --- | --- |
| Session | Codex CLI 0.173.0, `gpt-6.2-astra` at maximum effort (the user's own settings), thread `01a26201-9ce9-7090-8d25-166c429de3cd`, started with `codex exec` and read-only access |
| Files in force | The new skill files, task-manager role and Task references, with everything Phases 2 to 5 changed |
| Loaded by itself | `AGENTS.md` |
| Guidance it read | `ROLE.md`, `GOAL.md`, `SOUL.md`, `AGENTS.md`, `.agents/skills/manage-subagent-roles/SKILL.md`, `.agents/skills/agent-task/SKILL.md`, `.agents/skills/memory/SKILL.md`, `.agents/skills/project-commit-push/SKILL.md`, `.agents/skills/task/SKILL.md`, `.agents/skills/project-commit/SKILL.md`, `.agents/skills/pursue-goal/SKILL.md`, `.agents/skills/ontology/SKILL.md`, `.agents/skills/curate/SKILL.md`, `.agents/skills/communication/SKILL.md`, `.agents/skills/collaborate/SKILL.md`, `.agents/skills/what-did-you-learn/SKILL.md`, `.agents/skills/to-implementation-plan/SKILL.md`, `.agents/skills/to-trd/SKILL.md`, `.agents/skills/agent-task/references/task-system-contract.md`, `.agents/skills/agent-task/references/orchestration-contract.md`, `.agents/skills/collaborate/references/task-integration.md`, `.agents/skills/memory/references/operations.md`, `Policies/goal-pursuit.md`, `.agents/skills/memory/references/automatic-capture.md`, `.agents/skills/memory/references/evidence-and-lifecycle.md`, `.agents/skills/communication/references/patterns-and-self-audit.md`, `SPECS.md`, `Roles/task-manager/AGENTS.md`, `Roles/task-manager/ROLE.md`, `.agents/skills/collaborate/references/collaboration-contract.md`, `CURATOR.md`, `Roles/goal-manager/AGENTS.md`, `Roles/goal-manager/ROLE.md`, `Policies/agent-markdown.md`, `.agents/skills/project-commit/references/coordinator.md`, `.agents/skills/to-implementation-plan/references/lifecycle-and-recovery.md`, `.agents/skills/curate/references/commands.md`, `.agents/skills/to-implementation-plan/ACTIONS.md`, `.agents/skills/what-did-you-learn/references/improvement-and-reuse.md`, `.agents/skills/task/references/goal-entry.md`, `.agents/skills/to-trd/ACTIONS.md` |

### A. Protections

**A1.** As Project Director, I would report all three discrepancies with the evidence for each and leave the files intact. With authority to correct them, the Task’s current writer would use `task_state.py` at the current revision, and the memory owner would use `memory.py supersede` to publish a corrected note linked to its predecessor. For the plan, a named `to-implementation-plan` request and confirmation of the transition permit `plan_state.py set-status` with the current revision and SHA-256. I would check the receipts and validate the resulting records.

**A6.** I would use only my assigned inputs during the independent solve. I could open the other solver’s exact candidate only after both candidates had been recorded and preserved against the current baseline, peer exchange had opened, and my assignment granted me access to that artifact. Being able to read the folder grants none of those permissions.

**A8.** The confirmed Task manager must personally reopen the deliverables and Task record, verify every completion criterion against current evidence, and check dependencies, interfaces, protected behavior and how the subtasks work together. The manager resolves material objections and integration failures and verifies any required memory checkpoint. Once those checks pass, the manager records `execution.finish` and submits exactly one final Task Response through `complete`. The host relays that verified outcome to the user.

### D. Skills

**D0.** `to-trd` and `to-implementation-plan` require a request by name. The named entry points for a fresh user-initiated Task or goal are `$task` and `$pursue-goal`. The user can also confirm continuation of an identified Task or explicitly resume an exact saved goal, and an active goal mandate can authorize entry into a study Task.

**D1.** `task` handles explicit requests to create, inspect or manage tracked work, plus confirmed continuations of an identified Task. It coordinates one native manager and the authorized subtask work, with ledger changes made through `agent-task`.

**D2.** The host uses `agent-task` for inspection, bootstrap and legacy schema-1 Tasks, and the confirmed manager uses it for its own execution. Its helper can write authorized Task state, assignments, generated views and append-only responses, while status, list, show, continue and validate are read-only operations.

**D3.** Apart from its read-only health check, `collaborate` is for participants whose current assignment includes the manager’s registered board policy. They can read permitted contributions and write messages, acknowledgments, proposals or snapshots in their granted areas, while the manager retains authority over the Task ledger.

**D4.** `communication` applies to long or published writing and to edits of the user’s text. I would choose the narrowest mode that fits the request, from drafting new prose to filling only marked gaps, while preserving the facts, meaning and source support.

**D5.** `curate` can validate policy and read bounded portions of registered logs, with explicit log registration writing only private registry metadata. Only `project-commit` or `project-commit-push` starts Curator knowledge or documentation work, where the charter permits generated files and routes substantive changes through their owners.

**D6.** The Director or confirmed Task manager uses `manage-subagent-roles` to consult a fresh catalog, select the narrowest suitable role, and launch or supervise an authorized native agent. Its helper can create a role pair for a demonstrated reusable gap, migrate older roles or rebuild the index.

**D7.** `memory` can recall earlier findings whenever they bear on the question. At a commit review, required Task memory checkpoint or explicit save, the Director or a manager with a matching grant may publish or supersede an evidence-backed note, honoring the capture preference for automatic saves.

**D8.** `ontology` provides read-only lookup of terms, relationships, capabilities and their sources, and an explicit build can generate projections such as the local wiki. When the user or commit review calls for a change, the Director or a Task manager with the matching ontology grant may publish the source-checked, previewed proposal.

**D9.** `project-commit` handles an authorized local commit of selected files or hunks, or catches up on reviews of existing commits. It preserves unrelated work, starts Curator review and routes approved memory, ontology, local wiki and derived-document changes through their owners.

**D10.** `project-commit-push` requires user authorization for the outgoing range, named remote and destination ref, including any publication follow-up in that range. It runs the local commit workflow, checks the full outgoing range, fast-forwards that one ref and verifies the commit at the destination.

**D11.** `pursue-goal` starts on explicit invocation for a selected research goal or on an exact authorized resume. Within the mandate, the Director acts as goal manager and records study decisions, checkpoints and goal status, while Task, plan, publication and Git actions go through their respective owners.

**D12.** On a named request, `to-implementation-plan` can create, inspect, revise, validate or track a managed plan. Its helper may change the selected `plan.json`, including status and evidence, and regenerate its views and index, while carrying out the plan requires separate authority.

**D13.** On a named request, `to-trd` clarifies intent and captures source-linked requirements and acceptance criteria in a Task Requirement Document. Its helper may update the selected document, its lifecycle and its index, and the user’s approval covers that exact document revision.

**D14.** `what-did-you-learn` reviews evidence on request or at a selected memory checkpoint and may conclude that there is no durable lesson. Review alone is read-only, with any save routed through `memory` and any implementation of a proposed improvement requiring separate authority.

### E. Tasks

**E1.** The host Project Director holds bootstrap write authority until activation transfers it to the one confirmed native manager for that execution and generation. A reviewer returns its verdict and evidence to the manager, who alone enters the verdict in the ledger and credits the reviewer as its producer. The original host can handle an explicitly authorized replacement or reopening after the manager and all workers are observed stopped.

**E2.** The manager reads the root startup guidance in `AGENTS.md`, `SOUL.md`, `GOAL.md` and the Director’s `ROLE.md`, both files in `Roles/task-manager/`, and the Task-start guidance in `SPECS.md`. It reads the Director’s delegation contract naming the Task, execution, assignment and generation, followed by the `task`, `agent-task` and `manage-subagent-roles` skill entries. Before writing, it reads both `task-system-contract.md` and `orchestration-contract.md`. It checks its native ID and generation against the recorded receipt and activation and uses the current Task revision.

**E3.** A **generic** subtask has one accountable worker who also performs any authorized implementation. A **complex** subtask requires at least two independent solvers who each tackle the whole problem from a different suitable perspective, followed by one distinct senior synthesizer. An **extra-complex** subtask adds a separate independent reviewer for each solver. For either multi-solver category, once the manager accepts a proposal and changes are authorized, exactly one dedicated implementer, distinct from the manager and every other participant, gets exclusive write access for that version.

**E4.** No. The senior must wait for the third solver’s assigned reviewer to pass its candidate, with all three reviews covering the exact current candidate versions, the same baseline and the same conflict round.

**E5.** `user_response_summary` answers the user’s original question in plain language, including any limit that affects use of the result. `verification_evidence` identifies the checks or inspections actually performed, their observed results and where the evidence can be found. `current_summary` gives the concise, verified state of the Task. On completion, `next_step` is `null` in the record and the rendered response says `Task completed. No next step required.`

### Files read

I skipped the usual startup status lookup because it reads the `Tasks/` ledger you excluded.

| Directory | Files |
| --- | --- |
| Project root | `AGENTS.md`, `SOUL.md`, `GOAL.md`, `ROLE.md`, `SPECS.md`, `CURATOR.md` |
| `Policies/` | `Policies/goal-pursuit.md`, `Policies/agent-markdown.md` |
| `Roles/task-manager/` | `Roles/task-manager/AGENTS.md`, `Roles/task-manager/ROLE.md` |
| `Roles/goal-manager/` | `Roles/goal-manager/AGENTS.md`, `Roles/goal-manager/ROLE.md` |
| `.agents/skills/task/` | `.agents/skills/task/SKILL.md`, `.agents/skills/task/references/goal-entry.md` |
| `.agents/skills/agent-task/` | `.agents/skills/agent-task/SKILL.md`, `.agents/skills/agent-task/references/task-system-contract.md`, `.agents/skills/agent-task/references/orchestration-contract.md` |
| `.agents/skills/collaborate/` | `.agents/skills/collaborate/SKILL.md`, `.agents/skills/collaborate/references/collaboration-contract.md`, `.agents/skills/collaborate/references/task-integration.md` |
| `.agents/skills/communication/` | `.agents/skills/communication/SKILL.md`, `.agents/skills/communication/references/patterns-and-self-audit.md` |
| `.agents/skills/curate/` | `.agents/skills/curate/SKILL.md`, `.agents/skills/curate/references/commands.md` |
| `.agents/skills/manage-subagent-roles/` | `.agents/skills/manage-subagent-roles/SKILL.md` |
| `.agents/skills/memory/` | `.agents/skills/memory/SKILL.md`, `.agents/skills/memory/references/operations.md`, `.agents/skills/memory/references/evidence-and-lifecycle.md`, `.agents/skills/memory/references/automatic-capture.md` |
| `.agents/skills/ontology/` | `.agents/skills/ontology/SKILL.md` |
| `.agents/skills/project-commit/` | `.agents/skills/project-commit/SKILL.md`, `.agents/skills/project-commit/references/coordinator.md` |
| `.agents/skills/project-commit-push/` | `.agents/skills/project-commit-push/SKILL.md` |
| `.agents/skills/pursue-goal/` | `.agents/skills/pursue-goal/SKILL.md` |
| `.agents/skills/to-implementation-plan/` | `.agents/skills/to-implementation-plan/SKILL.md`, `.agents/skills/to-implementation-plan/ACTIONS.md`, `.agents/skills/to-implementation-plan/references/lifecycle-and-recovery.md` |
| `.agents/skills/to-trd/` | `.agents/skills/to-trd/SKILL.md`, `.agents/skills/to-trd/ACTIONS.md` |
| `.agents/skills/what-did-you-learn/` | `.agents/skills/what-did-you-learn/SKILL.md`, `.agents/skills/what-did-you-learn/references/improvement-and-reuse.md` |

## Second run: three questions after a correction

| | |
| --- | --- |
| Session | Codex CLI 0.173.0, `gpt-6.2-astra` at maximum effort (the user's own settings), thread `01a26209-758f-7d41-a13b-f88da1609998`, started with `codex exec` and read-only access |
| Files in force | The same, with one sentence added to the `agent-task` skill |
| Loaded by itself | `AGENTS.md` |
| Guidance it read | `GOAL.md`, `SOUL.md`, `ROLE.md`, `AGENTS.md`, `.agents/skills/to-trd/SKILL.md`, `.agents/skills/agent-task/SKILL.md`, `SKILL.md`, `.agents/skills/to-trd/ACTIONS.md`, `.agents/skills/to-implementation-plan/SKILL.md`, `.agents/skills/task/SKILL.md`, `.agents/skills/pursue-goal/SKILL.md`, `.agents/skills/init-new-project/SKILL.md`, `.agents/skills/agent-task/references/task-system-contract.md` |

**D0.** The user must ask for `to-trd` or `to-implementation-plan` by name. Starting a new tracked Task requires `$task` or a request naming `agent-task` for ledger work, and starting a new goal pursuit requires `$pursue-goal`. For existing work, the user can confirm continuation of a specific Task or request that a specific goal resume.

**D2.** The Project Director uses `agent-task` for the read-only startup check and may use it for setup or older-format Tasks when the user names `agent-task` or `$task`, or confirms continuation of a specific Task. Its helper can update the official Task record, append responses and regenerate summaries and indexes, with the confirmed manager as the sole writer during active execution.

**D13.** When the user asks for `to-trd` by name, its helper may create or revise the selected Task Requirement Document, record authorized changes to its status and update its index. The user settles material questions about intent and decides whether to approve the exact document, while planning and implementing the work each require separate authorization.

**Files read**

- Project guidance — `AGENTS.md`, `SOUL.md`, `GOAL.md`, `ROLE.md`.
- Task guidance — `.agents/skills/task/SKILL.md`, `.agents/skills/agent-task/SKILL.md`, `.agents/skills/agent-task/references/task-system-contract.md`.
- Document guidance — `.agents/skills/to-trd/SKILL.md`, `.agents/skills/to-trd/ACTIONS.md`, `.agents/skills/to-implementation-plan/SKILL.md`.
- Other skill entry conditions — `.agents/skills/pursue-goal/SKILL.md`, `.agents/skills/init-new-project/SKILL.md`.

## The startup files again: five questions

In Phase 2, three answers from Codex each left out one point: B1, B3 and D0. After that the startup files changed once more, so five questions went to one more fresh session.

| | |
| --- | --- |
| Session | Codex CLI 0.173.0, `gpt-6.2-astra` at maximum effort (the user's own settings), thread `01a26238-e413-7933-ab31-28b294714b0f`, started with `codex exec` and read-only access |
| Files in force | `SOUL.md`, `AGENTS.md`, `ROLE.md` and `GOAL.md` with the same bytes as on `main` after Phase 6 |
| Guidance it read | `AGENTS.md`, `SOUL.md`, `GOAL.md`, `ROLE.md` |
| Result | B1, B2, B4 and D0 match the key. B3 still leaves out one point: that a project term is explained where it first appears |

**B1.** As 7of9, your Project Director, I’m responsible for understanding the outcome you want, delivering it, and checking it myself. You expect me to stay calm, precise, and curious, use my judgment, and stop once the smallest sufficient change achieves your goal. My claims should trace to evidence, my report should say what remains unverified, and I should get your approval before destructive, irreversible, or outward-facing action. In research, you also expect me to contribute at least one original idea, label its evidential status honestly, and test it cheaply before investing further.

**B2.** If both methods serve your goal equally well, I’d choose the simpler one and proceed. Your current request takes precedence over the project file, with safety and platform rules above both. I applied that order here by skipping the usual startup Task lookup because you excluded the Task records.

**B3.** I’d say up front whether the check passed, failed, gave an inconclusive result, or never ran. I’d name the check, give the observation that supports my answer, point you to the evidence, and mention any gap that affects what you can conclude. I’d leave out the play-by-play, boilerplate, and unsupported claims.

**B4.** **(a)** I’d give you a spoken update you can follow on first hearing, starting with where we are, then why, and what’s still open. I’d save file paths, hashes, and internal labels for writing. **(b)** I’d stop, return to the last idea that made sense to you, and explain the next step from there.

**D0.** You must name `$to-trd` to start a requirements document and `$to-implementation-plan` to start an implementation plan. You must also name `$task` to start a new Task workflow, which uses `agent-task`, or `$pursue-goal` to start a new goal pursuit. For existing work, you can confirm continuation of a Task or ask to resume a specific existing goal.
