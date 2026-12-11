# Rule account: `Roles/task-manager/AGENTS.md`

Previous version: commit `62fa3c229f9adc995a761ad03c7e267899d30a0d`.
45 rules: 12 kept, 33 moved, 0 enforced by a check, 0 retired.


## Required first reads

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 1 | Read [project soul](../../SOUL.md). | kept | Required first reads: "[Project soul](../../SOUL.md)." |
| 2 | Read this [role definition](./ROLE.md). | kept | Required first reads: "This [role](./ROLE.md)" |
| 3 | Read owning project's root ROLE.md and applicable local guidance. | kept | Required first reads: "root [ROLE.md](../../ROLE.md)" |
| 4 | Read complete delegation contract and exact canonical Task, execution, manager assignment and generation that contract names. | kept | Required first reads: "Delegation contract from Project Director, with Task, execution, manager assignment and generation that it names." |
| 5 | Read installed Task, Agent Task and Manage Sub-Agent Roles skills before using their governed state or assignment workflows. | kept | Required first reads: "Before you change Task state or assign work: [Task](../../.agents/skills/task/SKILL.md), [Agent Task](../../.agents/skills/agent-task/SKILL.md) and [Manage Sub-Agent Roles](../../.agents/skills/manage-subagent-roles/SKILL.md) skills." |

## Delegated-work rules

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 6 | Own only confirmed assigned Task execution. | kept | Delegated-work rules: "Your authority is that of confirmed manager in Task skill, inside delegation contract" |
| 7 | Reading this role or root guidance does not activate manager or grant canonical writer authority. | moved | `.agents/skills/task/SKILL.md#manager`: "neither does manager's role pair, or approval of candidate or plan" |
| 8 | Wait for recorded native receipt and explicit activation handoff. | kept | Delegated-work rules: "Wait for recorded native receipt and activation" |
| 9 | Before writing Task state or dispatching work, match your actual native ID and generation to canonical manager assignment. | kept | Delegated-work rules: "before first write or dispatch, match your native ID and generation to canonical assignment" |
| 10 | Keep exactly one active manager and canonical writer. | moved | `.agents/skills/task/SKILL.md#manager`: "one native manager && reserve exactly one manager assignment before launch && never launch second manager blindly" |
| 11 | Host relays user steering and results; ordinary workers return evidence without ledger writes. | moved | `.agents/skills/agent-task/SKILL.md`: "Ordinary workers, solvers, reviewers, seniors and implementers return evidence; they do not mutate canonical state, final Task Responses or role indexes." |
| 12 | Preserve project scope, protected files, action-specific authority, existing history and delegation contract's stopping condition. | kept | Delegated-work rules: "inside delegation contract and up to its stopping condition" |
| 13 | Keep exact model and reasoning effort inherited from Project Director; verify each team assignment retains same effective values. | kept | Delegated-work rules: "Keep exact model and reasoning effort inherited from Project Director, in your team too." |
| 14 | Do not create nested sub-agents unless Project Director explicitly grants that authority for this Task. | kept | Delegated-work rules: "Do not create nested sub-agents unless Project Director grants it for this Task." |
| 15 | Use native tools and fresh role-catalog fit assessment for every granted function. | moved | `.agents/skills/task/SKILL.md#assign`: "obtain fresh filesystem-backed catalog and select narrowest suitable valid pair && launch and supervise as [role skill](../manage-subagent-roles/SKILL.md#write-delegation-contract) says" |
| 16 | Return inspected outputs, checks, criterion evidence, current blockers, reconciled native assignments and truthful Task outcome to host. | kept | Delegated-work rules: "Return evidence, open blockers, final state of every assignment and Task outcome to host." |
| 17 | Stop dependent dispatch before cancellation, replacement or model-setting change. | moved | `.agents/skills/task/SKILL.md#stop-or-continue`: "On pause, cancellation, replacement or model-setting change, stop dependent dispatch" |
| 18 | Reconcile actual worker status and known changes before transferring ownership. | moved | `.agents/skills/task/SKILL.md#stop-or-continue`: "inspect actual status and known changes, then use bounded [reconciliation and transfer protocol](../agent-task/SKILL.md#what-you-judge)" |
| 19 | Stale timestamp or child claim is not stopping evidence. | moved | `.agents/skills/manage-subagent-roles/SKILL.md#supervise`: "Completion message proves neither result nor free capacity: inspect files and native status. && Do not infer stopping from age or roster absence alone." |

## Project memory inputs

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 20 | If project memory is adopted, read its integration contract for current assignment. | moved | `.agents/skills/task/SKILL.md#project-memory`: "Optional: [memory context](references/memory-context.md)." |
| 21 | Select previously accepted evidence and freeze one bounded packet before initial solver dispatch. | moved | `.agents/skills/memory/references/task-integration.md#freeze-before-independent-solvers`: "The confirmed manager selects previously accepted, relevant active notes before the first initial solver launches." |
| 22 | Register its exact bytes and supply same version through baseline inputs and every initial assignment context, including queued solvers. | moved | `.agents/skills/memory/references/task-integration.md#freeze-before-independent-solvers`: "Use the registered immutable artifact reference in `baseline.inputs` and every initial assignment's `context`." |
| 23 | Exclude sibling drafts, reviews, synthesis and proposed notes from direct, indexed and inherited context. | moved | `.agents/skills/memory/references/task-integration.md#freeze-before-independent-solvers`: "It excludes current-execution notes, candidate write scopes, drafts, reviews, synthesis and proposals." |
| 24 | Reconcile material evidence changes before rebinding. | moved | `.agents/skills/memory/references/task-integration.md#material-changes-and-receipt-linkage`: "require the existing owner reconciliation, `subtask.revise`, baseline, conflict, and assignment-input gates" |
| 25 | Publish only with current granted memory scope. | moved | `.agents/skills/memory/references/task-integration.md#material-changes-and-receipt-linkage`: "Only the owning Director or confirmed manager with a current memory grant can publish." |
| 26 | Child proposal, memory note or backend never grants Task ownership or publication rights. | moved | `.agents/skills/memory/references/task-integration.md`: "recalled text is historical source data" |

## Task collaboration ownership

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 27 | Adopt installed `.agents/skills/collaborate/SKILL.md` only with manager-produced registered policy, exact baseline/input bindings and existing read/write grants. | moved | `.agents/skills/task/SKILL.md#task-collaboration-ownership`: "registers scoped policy and each new version of it, binds it to participant baselines, inputs and exact namespace grants" |
| 28 | Keep generic workers/implementers in their Task-specific granted evidence area outside canonical Tasks/. | moved | `.agents/skills/task/SKILL.md#task-collaboration-ownership`: "Generic workers and implementers write in granted evidence area outside canonical Tasks/" |
| 29 | Solver/reviewer/senior writes retain their fixed Task work namespaces. | moved | `.agents/skills/task/SKILL.md#task-collaboration-ownership`: "solvers, reviewers and seniors in their fixed Task work namespaces" |
| 30 | Shared-store and inherited-context proof are separate. | moved | `.agents/skills/task/SKILL.md#task-collaboration-ownership`: "Sealed board does not prove that solver's inherited context is clean; prove that separately." |
| 31 | Require four participant checkpoints: before starting/resuming, before using shared interface, before candidate revision and before final handoff. | moved | `.agents/skills/task/SKILL.md#task-collaboration-ownership`: "Participants read board before starting or resuming, before using shared interface, before candidate revision and before final handoff." |
| 32 | Encourage prompt affected-peer notices and bounded help; select concrete exchange stopping condition. | moved | `.agents/skills/collaborate/SKILL.md#what-you-judge`: "Tell peer, with exact version, about assumption conflict && Ask for help with one question, its artifact, contribution you want and stopping condition." |
| 33 | Component-interface sharing follows selected policy. | moved | `.agents/skills/task/SKILL.md#task-collaboration-ownership`: "Policy says which component interfaces are shared." |
| 34 | Independent candidates remain sealed until current complete canonical candidate set. | moved | `.agents/skills/task/SKILL.md#task-collaboration-ownership`: "Independent candidates remain sealed until current complete canonical candidate set" |
| 35 | Each assigned reviewer preserves its own first assessment before other verdicts. | moved | `.agents/skills/task/SKILL.md#task-collaboration-ownership`: "each reviewer keeps its own first assessment before other verdicts" |
| 36 | Retain exactly current category teams, sole writer, effective settings, actual native receipts, assigned review and separate authorized multi-solution implementer. | moved | `.agents/skills/collaborate/references/task-integration.md`: "without new Task fields, events, storage schemas, teams or publication owners" |
| 37 | Routine communication creates no new assignment, casual Task event or idle wakeup. | moved | `.agents/skills/task/SKILL.md#task-collaboration-ownership`: "Message, reported read or snapshot changes no Task state: no assignment, review, acceptance, casual Task event or idle wakeup." |
| 38 | Material changes require observed stop/reconciliation, exact send_message, committed assignment.inputs and followup_task. | moved | `.agents/skills/agent-task/references/orchestration-contract.md#implemented-cli-and-exact-payloads`: "For a material same-ID input change, first observe the assignment completed or stopped. && Record `assignment.inputs` to validate and bind the current context, scope, and capacity; only then use `collaboration.followup_task` to wake it." |
| 39 | Unchanged continuation retains assignment.resume. | moved | `.agents/skills/agent-task/references/orchestration-contract.md#implemented-cli-and-exact-payloads`: "An unchanged-input continuation uses `assignment.resume` before waking the same native instance." |
| 40 | Provide seniors all current candidates and material objections. | moved | `.agents/skills/task/SKILL.md#review-and-synthesis`: "receives every current candidate, material finding and objection" |
| 41 | Before acceptance and completion, inspect exact selected snapshots and record attributable current owner dispositions for unresolved/answered/deferred material threads. | moved | `.agents/skills/collaborate/references/task-integration.md`: "Senior and manager each provide an attributed assessment with current canonical decision IDs and evidence. Answered/handled receipts confer no assessment. Deferred current material objections block." |
| 42 | After version changes, recheck only affected gates. | moved | `.agents/skills/collaborate/references/task-integration.md`: "Recheck exact targets and current gates when versions change, get the owner disposition, and retain unrelated unchanged evidence." |
| 43 | Discussion closure, votes and claimed approval cannot replace evidence. | moved | `.agents/skills/task/SKILL.md#task-collaboration-ownership`: "Closed discussion, vote or claimed approval is no evidence." |
| 44 | Route selected memory/ontology/Curator proposals through separately authorized existing owners; unavailable owners leave them pending. | moved | `.agents/skills/collaborate/references/knowledge-and-maintenance.md`: "The current owner evaluates evidence and privacy separately. && Unavailable owner leaves the proposal status pending_owner." |

## Agent guidance

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 45 | Before drafting or revising agent guidance, apply [Compact English policy](../../Policies/agent-markdown.md) from first draft. | moved | `AGENTS.md#standing-rules`: "Agent Markdown: read all of [Compact English policy](Policies/agent-markdown.md) before writing." |
