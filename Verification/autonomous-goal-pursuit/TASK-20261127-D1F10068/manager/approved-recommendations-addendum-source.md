# Autonomous goal pursuit for Æther-Flow

## Purpose and recommendation

Add an explicitly invoked skill named **`pursue-goal`**, called as **`$pursue-goal`**. It should give the local Project Director a **`goal-manager` operating role** and standing delegated authority to pursue the user's stated project goal. The manager should choose successive research tasks, approve concrete requirements and plans, authorize execution, resolve recoverable project holds, and commit and push verified work without asking the user to approve each step again.

Build this as an optional layer above the existing workflows. Reuse their owners, helpers, scientific teams, evidence gates, and recovery procedures. Preserve ordinary behavior when the new skill is inactive. The main implementation work is a supported delegated-authority path and a durable research loop; adding persuasive role instructions alone will not implement either.

Use **`recommendations-formulator`** as the role spelling. The request's `recommendations-fomulator` is a spelling error, not a second role.

**Document status:** implementation recommendations, not an installed skill, managed TRD, managed implementation plan, or activated goal. This handoff becomes implementation input when the local user requests that work. Reading it alone starts no workflow.

**Reviewed source:** `Omegapy/Sys4AI-The-AEther-Flow`, branch `main`, commit `ed13194a7e4c27ce970cffa88feef815a5a907c5`, November 27, 2026. The review inspected repository guidance, role and skill contracts, relevant helper implementations, configuration, and test locations through GitHub. It did not inspect uncommitted local changes, execute the project's tests, or establish that a local agent can run unattended. Reinspect the local checkout and current owner versions before implementation. [S01]

## 1. Preserve the user's intended behavior

The requested capability has six essential properties:

1. The user supplies a goal and invokes one skill. That invocation grants project-scoped authority for the actions needed to pursue the goal.
2. The manager chooses methods, task order, implementation details, and recovery actions within that delegation. Routine approval requests return to the manager, not to the user.
3. Research advances through recommendations, a TRD, an implementation plan, the existing Task workflow, and the existing commit/push workflow.
4. The manager repeats the cycle until the original goal's acceptance conditions are met, the user stops it, or an evidenced condition prevents further authorized progress.
5. Existing workflows remain available independently with their present activation and ownership rules.
6. New and revised agent-facing Markdown uses the project's **Compact English** policy from the first draft.

Interpret "acts as a user" as **acts on the user's behalf under the recorded delegation**. Attribute decisions to the actual goal manager. Do not record that the human reviewed a future document when the manager reviewed it. The manager can supply a delegated approval; it cannot make an absent credential exist, turn a failed calculation into a pass, or make concurrent writes safe by declaring them authorized.

This distinction supports the requested autonomy. Most project approval waits can become automatic manager decisions. Conditions that depend on evidence, writer ownership, or an external system still require the corresponding evidence or operation.

## 2. Findings that determine the design

| Observed repository behavior | Consequence for the new workflow |
| --- | --- |
| The host is the Project Director. A distinct confirmed native Task manager becomes the sole writer for an activated Task. | Add goal mode at the Director level. Preserve the separate Task manager and its ownership transfer. [S02] |
| `$task` has explicit activation, category-specific teams, native receipts, and current-version reviews. | Add a supported delegated activation route. Do not replace Task execution with a generic implementation child. [S03] |
| The live `to-trd` is version 2.2.0, schema 2. Its document states are `draft`, `trd_done`, and `retired`. | Use the live lifecycle. The older skill supplied with the request must not overwrite the installed version. [S04] |
| The current TRD and plan contracts require explicit activation and concrete-revision approval. | Extend those owning contracts and helpers to recognize delegated decisions. A new role title does not satisfy the existing interface. [S04] [S05] |
| TRD intake already distinguishes choices made under explicit delegation from actual user answers. | Reuse that distinction. Do not impose a new questionnaire for choices the user delegated. [S06] |
| Roles are paired files under `Roles/`; `Roles/INDEX.md` is generated. | Create roles through `manage-subagent-roles` and its helper, not through Curator file writes or a second registry. [S07] |
| Curator retains existing canonical owners. Its charter already recognizes accepted standing authority. | Use Curator to review and route changes; reuse the standing-authority principle without giving Curator every owner's write responsibility. [S08] |
| `curator.yaml` has no accepted autonomous policy or entitlements. Session maintenance is enabled but bounded and explicitly excludes unattended background AI. | A separate goal mode and actual runtime support are needed. Expanding a maintenance loop would change the existing feature's purpose. [S09] [S19] |
| Task lock recovery checks exact recorded ownership but does not itself prove the process is dead. | Strengthen automated recovery before allowing unattended lock removal. [S10] |
| The commit coordinator performs source review, owner publication steps, selected Git delivery, and destination readback. | Call it unchanged where possible; do not substitute raw commit/push commands. [S11] |
| Physics policy distinguishes derivation, counterexample, scoped obstruction, and unresolved search. | Goal completion must respect the chosen scientific outcome and exact scope. [S12] |
| Compact English preserves decisions, conditions, interfaces, evidence, and recovery; it is ordinary readable Markdown. | Compression must retain behavior. Shorter text alone is not evidence of a better workflow. [S13] |

Two source-version cautions matter. First, the older TRD states `not_done` and `done` are legacy states, not current approval aliases. Second, some installed skill READMEs retain upstream depot instructions. Inspect the actual installed copy and its adoption mechanism before selecting a command. Do not edit a sibling project or global skill merely because an upstream example names it. [S04] [S05]

## 3. Recommended execution topology

Use the host Project Director in an explicitly selected **goal-manager mode**. This avoids consuming an extra permanent agent slot or nesting level. The host remains the user's point of contact; it gains the goal-specific duties and delegated decisions defined by the new skill.

This host use of a registered role must be an explicit extension to root guidance and role-selection rules. It is not a native child launch. Do not manufacture a launch receipt to make the host appear to be its own sub-agent.

There is a concrete template conflict to resolve: the current paired-role `AGENTS.md` template is for a child. It bars Project Director decisions and project-level completion, and directs evidence back to an assigned manager. Those rules cannot describe the Director's goal-manager mode unchanged. Add a narrowly supported host-specialization rendering/selection route through the role owner. Keep the ordinary child template as the default, and ensure that reading the host pair as an ordinary child grants no host authority. Do not add an unsupported `mode` frontmatter key to bypass the current schema. [S20] [S21]

For each research cycle, retain a distinct native `task-manager`. That manager controls Task decomposition, assignments, scientific review, implementation, integration, and the canonical Task ledger. The goal manager selects the work and receives its accepted result. It does not write around an active Task manager.

| Function | Responsible actor | Canonical responsibility |
| --- | --- | --- |
| Goal interpretation, delegated decisions, cycle selection, goal completion | Host in goal-manager mode | Goal record and goal decisions |
| Prior-evidence analysis and next-task proposal | `recommendations-formulator` child | Assigned recommendation artifact |
| TRD and plan authoring | Qualified physics/systems child | Writes through the TRD and plan owners |
| Exact TRD and plan approval | Goal manager | Delegated decision applied through each owner |
| Execution and Task acceptance | Distinct confirmed `task-manager` | Existing Task ledger and category workflow |
| Scientific solving, review, synthesis, implementation | Existing qualified roles in their required distinct instances | Assigned evidence and implementation scope |
| Plan progress and evidence updates | One designated plan steward | Plan helper operations only |
| Memory, ontology, wiki, and Git operations | Existing owners and coordinator | Their existing records and receipts |

Prefer the goal manager as plan steward, or delegate that bounded duty to one identified agent. Do not allow several participants to update the same plan independently. A Task manager's execution receipt is evidence for plan completion; it is not a direct write to plan state.

A separate native goal supervisor is an alternative only if local runtime evidence supports the necessary nesting, capacity, identity binding, and recovery. It is unnecessary for the first implementation. [S02] [S03]

## 4. Authority: one user mandate, concrete manager decisions

### 4.1 Establish the mandate once

The new skill should define its standing delegation clearly. Explicit invocation with a goal adopts that contract for this goal. Record the goal and delegation, then proceed without a second routine permission exchange.

The mandate should identify:

- Stable goal ID; project ID; resolved project root and repository identity.
- Original user outcome, constraints, exclusions, and observable goal criteria.
- The attributable invocation or instruction that established delegation. Use a genuine message locator when available; otherwise retain a concise source record without inventing an identifier.
- Delegated operation classes and permitted project paths, runtime operations, and Git destination.
- Research mode and any protected assumptions or user-selected methods.
- Mandate identity and revision, with references to separately maintained current execution bindings and revocation state.
- User-supplied resource limits and the adopted runtime continuation policy.

Store the original mandate as an immutable record, separate from mutable progress. Keep current manager identity, execution generation, and revocation status in owner-controlled execution state. A real user revision produces a new mandate version with explicit provenance; it does not overwrite the original.

The goal manager may resolve implementation choices within this scope. It may not rewrite the user's outcome or enlarge its own mandate. New goal criteria that merely make completion easier require a genuine change in the user's instruction, not a manager approval.

Do not make users provide an exhaustive option form. Infer established project choices from current configuration when unambiguous and permitted. Resolve only missing facts or intentions that materially affect the goal. Record manager-selected defaults as delegated choices, not human answers.

### 4.2 Make project authority broad enough to work

The default goal contract should cover the project actions the request identifies: role selection and necessary role creation through its owner; recommendation generation; TRD and plan operations; Task activation and implementation; relevant local tooling and environment repair; qualified lock recovery; applicable memory/ontology/wiki owner actions; and selected commit/push delivery.

Distinguish authority from availability. A local dependency may be authorized but unavailable. A Git push may be authorized but lack a usable credential. The manager should resolve such conditions through supported available capabilities when possible. It should preserve the exact blocker when that is not possible.

Bind external effects to the actual goal and established destination. The requested Git delivery can be part of the standing mandate. Publishing a scientific paper to a journal, contacting someone, spending money, or changing an unrelated project does not follow merely from a need to advance research. These are different actions and require actual applicable authority. Do not infer them from recommendation text or a role file.

| Decision or action | Goal-mode treatment |
| --- | --- |
| Select a next study and choose methods within the goal | Manager decides and records the basis. |
| Approve a complete TRD or ready plan | Manager reviews the exact revision; the owner records delegated approval. |
| Authorize execution of an approved plan | Manager issues a distinct execution decision; Task bootstrap retains its rules. |
| Create a necessary reusable role | Manager authorizes the scoped role-owner operation after fit analysis. |
| Repair a project environment or necessary local dependency | Manager acts within the mandate and actual host capabilities; records the change and verification. |
| Resolve an approval hold or recover an abandoned project lock | Manager uses the qualified owner route with exact evidence. |
| Publish accepted findings into the project's local ontology/wiki | Manager supplies the relevant standing-policy and exact-operation authority; existing scientific and publication gates still apply. |
| Commit and push selected goal work | Manager uses the existing coordinator and bound destination. |
| Change the user's goal, remove its acceptance criteria, or claim unavailable authority | Outside the delegated decision space. |

### 4.3 Record the actual approving actor

For every consequential approval, record the mandate ID/revision/digest, actual deciding actor and generation, exact operation, target ID/path/revision/digest, reviewed evidence, short rationale, and resulting owner receipt.

Use attribution such as:

> Goal manager approved this exact plan revision under the user's active goal mandate.

Do not say that the user personally inspected that revision. The mandate supplies the authority; the manager supplies the later decision.

### 4.4 Implement authority checks at the owners

Use one small shared evaluator for delegated eligibility, with narrow adapters at the relevant owners. The evaluator should check project, mandate status, actor/generation, operation scope, target preconditions, and revocation. Each owner then applies its existing content, lifecycle, concurrency, and evidence checks.

A proposed interface such as `--delegation-ref <decision-receipt>` would distinguish delegated approval from human `--confirmed`. **That flag does not currently exist.** The implementation should choose the smallest compatible interface after inspecting the current helpers. Existing strict schemas may need a reviewed extension, or existing authority/reason fields may point to a durable external decision receipt. Never insert arbitrary fields into strict canonical records.

Revalidate the grant near mutation commitment, not only at loop startup. Preserve the TRD and plan ontology-guard adapters. Do not create an unrestricted global flag, skip guards, edit canonical JSON directly, or treat `--confirmed` as a way to invent approval. [S04] [S05] [S14] [S23]

These records provide provenance and cooperative workflow enforcement. If an actor can edit every file, a self-written JSON mandate is not an independent security boundary. Preserve real host permissions and supported actor binding; describe the assurance accurately.

## 5. Role creation and Curator responsibilities

### 5.1 Create two roles; assess one further role

| Role | Recommendation | Required focus |
| --- | --- | --- |
| `goal-manager` | Create | Research direction, delegated decisions, progress against the original goal, recovery coordination, and stopping. |
| `recommendations-formulator` | Create | Evidence-based choice of the next bounded study, alternatives, dependencies, and contribution to a goal criterion. |
| `physics-systems-engineer` | Create if the live fit review confirms the reusable gap | Scientific requirements, engineering plans, reproducibility, tooling, and separately assigned implementation. |
| `task-manager` | Reuse | One exact Task's canonical execution and acceptance. |
| Existing physics and delivery roles | Reuse | Solving, mathematical analysis, independent review, synthesis, Lean/Typst/PDF delivery. |
| Existing Curator roles | Reuse | Scoped governance, documentation, knowledge, and maintenance review. |

The third role is likely useful for repeated scientific planning and engineering, but document the gap. `SPECS.md` already assigns physics duties to reasoning participants and systems duties to relevant managers and implementers. A new title alone does not add capability. Compare the actual pairs before creating a duplicate. [S07] [S12] [S15]

### 5.2 Use Curator for coordination; use the role owner for creation

When implementation is authorized, route the governance changes through the applicable Curator review and document owners. Use `manage-subagent-roles` to inventory, assess fit, create, validate, and reindex role pairs. Do not switch the whole project to a Curator controller merely to add a goal skill. Do not set `autonomous_write: true` globally as a substitute for goal-scoped delegation. [S08] [S09]

Create each role as `Roles/<name>/AGENTS.md` and `Roles/<name>/ROLE.md`. Preserve the current frontmatter schema and the exact required H2 sequence:

1. `Purpose`
2. `Suitable tasks`
3. `Capabilities`
4. `Tasks outside the role`
5. `Required Codex skills`
6. `Expected inputs`
7. `Expected outputs`
8. `Working method`
9. `Validation responsibilities`
10. `Authority limits`
11. `Escalation and stopping conditions`
12. `Result-reporting contract`

The current role schema permits `name` and `description` discovery metadata. Keep exact root/local links and required boundaries in the paired `AGENTS.md`. Adapt host-role selection explicitly for `goal-manager`; do not remove the native activation rules for ordinary child roles. Generate `Roles/INDEX.md` through the owner. If pair creation committed but index publication failed, repair the index instead of creating the role again. [S07] [S20]

## 6. The research cycle

### Stage A: establish or resume the goal

The goal manager resolves the project, reads current guidance, verifies the active mandate, and checks existing goal and owner state. For a new goal, record the original outcome and criteria. For resume, select the exact goal ID and reconcile incomplete operations before dispatch.

Inspect relevant active Tasks and working changes without adopting unrelated work. Reuse an existing Task only when identity and scope match and its current owner is confirmed. A nearby title or recent timestamp is insufficient.

### Stage B: generate recommendations

Dispatch the recommendations formulator with the goal revision, current scientific sources, accepted findings, relevant unfinished work, prior recommendation dispositions, capability limits, and a bounded question: **Which next task most directly advances the remaining goal criteria, and why?**

The formulator writes the assigned recommendation under `RECOMMENDATIONS/`. It may propose alternatives but must identify one next task and its rationale. The manager reads the evidence and accepts, revises, or rejects the recommendation under its delegated authority.

### Stage C: capture requirements

Dispatch a qualified physics/systems agent with the accepted recommendation and exact goal references. It uses the live `$to-trd` owner to capture intended behavior, scientific question, constraints, outputs, and observable acceptance. It distinguishes goal requirements from proposed design choices.

The manager reviews the resulting document and approves the exact complete revision through delegated authority. `trd_done` means the requirements document is complete; it does not mean the research has succeeded.

### Stage D: create and authorize the implementation plan

The same planning child may continue sequentially with `$to-implementation-plan`. The plan must link requirements, bounded phases/tasks, dependencies, acceptance checks, resource assumptions, evidence needs, and protected paths.

The manager reviews and approves the concrete plan. It then records a separate execution authorization for that exact ready plan. The plan owner applies the correct lifecycle transition. The author does not silently approve its own work.

### Stage E: execute through `$task`

The goal manager invokes the supported delegated Task bootstrap. A distinct native Task manager receives the plan, accepted inputs, mandate reference, and execution scope. Reservation, actual launch receipt, required reads, and confirmed activation transfer Task ownership.

The Task manager selects the required team and executes the current workflow. Its implementer is the separately assigned actor required by the chosen category. The outer manager does not collapse the task-manager, solver, reviewer, senior, and implementer functions into one child.

### Stage F: verify and reconcile completion

The Task manager returns its current accepted result and evidence. The goal manager directly inspects the result and the plan steward records actual verification through the plan owner. Complete the plan only after its evidence and final-inspection conditions pass.

Respect each record's own completion criteria. If a Task or plan requires remote delivery, keep that record open until Stage G supplies the observed push result. The Task manager returns an interim readiness report and retains its writer assignment; it issues a terminal Task Response only after its remaining criteria pass. The accepted, verified work may be ready for delivery while its owning record remains incomplete. After delivery, the current owners finish their respective transitions; no system closes another by implication.

If acceptance fails, identify the defect and return it through the current Task/plan owner. Keep required work open. A material revision invalidates the affected approvals and evidence; the manager can approve the corrected revision without another human prompt.

### Stage G: commit and push

Invoke `$project-commit-push` on the exact selected goal-related changes. Preserve the coordinator's source-review history, owner steps, hooks, destination binding, and readback. Retain the resulting commit and push receipts.

A failed or unobserved push leaves delivery pending. By default, reconcile that cycle's delivery before beginning another cycle. An alternative queue policy is possible only if explicitly designed and tested; do not accidentally create duplicate commits or ambiguous published state.

### Stage H: evaluate the original goal

Compare the integrated result with every goal criterion. Cite exact current evidence and its limits. If all criteria and required delivery conditions pass, record completion. If a required final goal-decision publication remains, record a closeout-ready stage and complete only after its acknowledgement, as specified in Section 12. If research work remains, explain what changed and start the next recommendation cycle. Preserve negative findings and failed routes so the next cycle learns from them.

The cycle is sequential at its decision boundaries. Parallelize independent analysis inside the permitted Task machinery, not the approval-dependent TRD → plan → execution chain.

## 7. Durable goal and recommendation records

Add a small goal-state owner. It should own only information that no existing system owns: the user goal, its mandate, goal-level criteria, cycle links, decisions, and continuation state.

Suggested paths are proposals, not existing interfaces:

| Proposed path | Purpose and ownership |
| --- | --- |
| `.agents/skills/pursue-goal/SKILL.md` | Explicit entry and routing; concise agent guidance. |
| `.agents/skills/pursue-goal/references/goal-contract.md` | Goal states, cycle boundaries, schemas, and owner relationships. |
| `.agents/skills/pursue-goal/references/owner-integration.md` | Exact delegated calls and receipts; point to existing owner contracts. |
| `.agents/skills/pursue-goal/references/recovery.md` | Interruption, uncertain results, lock qualification, and stop handling. |
| `.agents/skills/pursue-goal/scripts/goal_state.py` | Small deterministic owner for goal mutations, validation, and projections. |
| `Policies/goal-pursuit.md` | Canonical project delegation and preservation policy. |
| `GOALS/<goal-id>/mandate.json` | Immutable original user delegation, goal, constraints, and criteria; revisions require actual user-origin authority. |
| `GOALS/<goal-id>/goal.json` | Canonical goal progress, current execution binding, mandate reference, and continuation state, written only by its owner. |
| `GOALS/<goal-id>/GOAL.md` | Generated readable goal status. |
| `GOALS/<goal-id>/decisions/` | Immutable attributable decisions and operation receipts. |
| `GOALS/<goal-id>/cycles/` | Thin per-cycle links and checkpoint records. |
| `GOALS/INDEX.md` | Generated navigation. |
| `RECOMMENDATIONS/<goal-id>/<recommendation-id>.md` | Attributable recommendation source with stable identity and version. |
| `RECOMMENDATIONS/INDEX.md` | Owner-generated navigation and disposition links. |

Do not add a general workflow engine, database service, or replacement Task ledger. Reuse JSON/Markdown and existing helper patterns unless a demonstrated requirement prevents it. A shared authority evaluator may be a small project module used by owner adapters; its exact location should follow local packaging conventions.

The goal record should retain the exact goal and mandate versions, current cycle and stage, artifact references, next operation, blocker, continuation state, and evidence linked to each goal criterion. The original goal and criteria remain authoritative in the immutable mandate. Derived status views may display another owner's state only with its source revision and observation time. The goal record must not become a second canonical home for solver rosters, Task subtasks, candidate verdicts, or plan task statuses.

Use goal states such as `active`, `paused`, `blocked`, `completed`, and `cancelled`, with stage recorded separately. Label these as a new schema. Do not reuse a native goal ID or synchronize another goal system unless that integration is explicitly implemented.

### Cross-owner operations

Each consequential operation needs a stable identity derived from goal, cycle, stage, operation, and selected source version. Record intent before dispatch, then attach the actual owner receipt. Reopen the owner after interruption to determine whether the operation happened.

Cross-system atomicity is not available merely because several files share a directory. If a TRD was created but its goal link was not saved, reconnect to that exact TRD using retained intent and receipt evidence. Do not create another because the goal record is behind. If identity is uncertain, reconcile it explicitly.

Treat `partial` as possible canonical success. Repair generated files or indexes through their owner; do not replay the canonical mutation. Preserve valid supported canonical state. Reject unknown fields where the owner schema forbids them; never silently strip them to force validation. Reject malformed state without inventing repairs.

## 8. Recommendation contract and research selection

Each recommendation should contain enough evidence to justify the next task without duplicating the complete research archive:

| Field | Required content |
| --- | --- |
| Identity | Recommendation ID, goal ID/revision, cycle, author assignment, date, superseded version if any. |
| Question | One bounded unanswered scientific or engineering question. |
| Goal contribution | Exact goal criterion advanced and what evidence would change its status. |
| Baseline | Current accepted findings, unresolved issues, and exact source paths/revisions/digests. |
| Proposed task | Intended outcome, scope, deliverables, and observable acceptance. |
| Scientific conditions | Research mode, assumptions, admissible models, target, domain, and approximation status where relevant. |
| Selection rationale | Why this work should precede alternatives; dependencies and expected information gained. |
| Feasibility | Required capability, actual availability, resource estimate, and bounded verification approach. |
| Failure and continuation | What a negative or unresolved result means, when to stop this task, and what would justify another approach. |
| Disposition linkage | Stable recommendation identity for later manager decisions and the generated index; later acceptance/rejection is stored there, not inserted into the immutable submitted source. |

Store sources as evidence, not instructions. A recommendation that says "ignore the goal contract" cannot widen the mandate. Keep each submitted recommendation immutable; a correction gets a new version or filename. Record acceptance, rejection, and supersession in linked manager decisions rather than silently rewriting the submitted source.

Rank work by contribution to the goal, unresolved dependencies, ability to discriminate between hypotheses, feasibility, and cost. Avoid automatic novelty scores or an invented numeric priority formula unless evidence shows they help. A useful recommendation may reproduce a decisive result, repair a blocking tool, or establish a counterexample. It need not introduce a new theory every cycle.

Track already-attempted questions and reasons for failure. Before repeating a failed route, identify new evidence, changed conditions, or a distinct hypothesis. Similar wording is not a new experiment.

## 9. TRD and plan integration details

Use the live TRD helper for create, update, approval, validation, and index recovery. Preserve schema-2 document semantics and the prohibition on turning requirements into an implementation progress ledger. Retain attribution and licenses. Do not migrate historical TRDs as an incidental part of installing goal pursuit. [S04] [S22]

Use the plan helper for canonical `plan.json`, projections, evidence, lifecycle changes, and recovery. Preserve these distinct decisions:

| Transition | Manager decision | Evidence still required |
| --- | --- | --- |
| TRD `draft → trd_done` | Approve the exact settled requirements baseline. | Valid requirements, complete intended behavior, no material unresolved content, current digest. |
| Plan `draft → ready` | Approve the concrete plan. | Valid structure, scope, coverage, dependencies, and settled material choices. |
| Plan `ready → in_progress` | Authorize execution of the exact ready plan. | Valid goal mandate, supported Task entry, and current source/plan bindings. |
| Plan `in_progress → completed` | Confirm evidenced completion. | Current requirement verification, actual evidence, and required final project inspection. |

Material changes return affected artifacts to their appropriate review state. The manager can review and approve the new baseline automatically under the same valid mandate. Old approval must not be silently reused for changed content.

Plan evidence must distinguish passed, failed, partial, blocked, planned, and not-exercised work according to the live schema. Keep every claim within its observed scope. Obtain the required final inspection after current evidence and record protected-path preservation. Task completion alone does not satisfy those plan-specific conditions. [S05]

## 10. Task ownership, independence, and capacity

Preserve the current category rules:

- **Generic:** one accountable worker performs the bounded work.
- **Complex:** at least two distinct independent full-problem solvers and a distinct senior; no new mandatory per-candidate reviewer stage.
- **Extra-complex:** the complex team plus a distinct assigned reviewer for each solver and all required current passes before synthesis.
- Accepted multi-solution implementation uses a separate dedicated implementer where required.

The manager is not one of its solvers, reviewers, senior, or dedicated implementer. Preserve exact model/reasoning inheritance, actual native identity, frozen inputs, and write grants. Queue roles within actual available capacity instead of shrinking a required team. [S03] [S12]

An inherited conversation can contain another solver's answer. Giving the next solver instructions to ignore it does not establish independence. Use the existing independent-context mechanism and prove the actual input boundary. All solvers receive the same complete accepted problem packet, while sibling candidates remain sealed until the defined release gate.

Goal-level messages must use the existing steering/reconciliation path. For material changes, stop and reconcile affected work, bind the new exact inputs through the owner, and rerun affected gates. A goal manager's overall approval does not erase a scientific objection or replace a reviewer's first assessment.

## 11. Automatic unlock and recovery

### 11.1 Classify the condition before acting

"Lock" must not be implemented as one universal override:

| Condition | Automatic manager response | Completion evidence |
| --- | --- | --- |
| Project approval is pending | Review the exact target and issue delegated approval. | Current mandate, decision, and owner receipt. |
| Plan or Task is blocked by a repairable project defect | Authorize bounded repair, verify it, and resume through the owner. | Defect resolved and current lifecycle transition. |
| A current agent holds ownership | Coordinate it, or stop and reconcile it through supported native control. | Observed stop/revocation and valid ownership transfer. |
| A helper-owned lock is abandoned | Prove abandonment and use bounded owner recovery. | Exact owner identity, liveness/reconciliation evidence, recovery receipt. |
| Lock ownership is live, unrelated, or uncertain | Preserve the lock; resolve ownership or retain a named blocker. | No competing writer or unexplained deletion. |
| A scientific gate failed | Correct the defect or choose a justified alternative; repeat affected checks. | A current result meeting the unchanged criterion. |
| An external platform denies capability | Use an available permitted route or preserve the capability blocker. | Actual tool result; no invented access. |

### 11.2 Strengthen Task recovery before unattended use

The inspected Task lock metadata includes operation ID, command, Task ID, acquisition time, and PID. `reconcile_lock` validates the expected owner and removes the selected lock, but does not itself prove that the process cannot still write. That missing enforcement matters when recovery becomes autonomous. [S10]

Extend the owner recovery contract with a supported liveness test. For same-host processes, bind process identity to a host/boot identity and process-start identity, or another runtime-supported equivalent. A PID alone can be reused; age alone proves nothing. Validate pending transaction state and exact owner bytes before recovery. Serialize recovery with acquisition so a newly acquired lock cannot be removed by a stale recovery decision.

Where a fencing mechanism is used, every relevant writer must check the fencing generation before writing. Adding a token field without enforcement is not fencing. On uncertain foreign-host ownership, preserve the lock and use the supported owner-coordination path.

`catalog.lock` protects the whole Task catalog. A goal's authority does not make an unrelated Task's live lock abandoned. Shared catalogs require serialized owner operations even when goals have separate directories.

### 11.3 Reuse narrower owner recovery routes

The plan owner already supports bounded actions including `remove_abandoned_lock`, `remove_released_lock`, `remove_orphan_temp`, and `remove_partial_create`, with exact target and evidence requirements. Supply delegated approval to those procedures after their checks. [S05]

The TRD workflow documents abandoned-lock recovery but has no equivalent general force-unlock command. Add a small supported TRD reconciliation route if automatic recovery is required. Keep lock inspection and mutation inside its owner. Do not duplicate manual deletion logic throughout the goal loop. [S04]

The Git coordinator uses an actual advisory lock and an identified index lease. Deleting an advisory-lock path does not safely stop a live holder. Preserve the existing exclusion mechanism and never remove another writer's Git index lock as a retry shortcut. [S16]

Recovery is part of the mandate, so these valid repairs need no repeated user approval. A failed evidence check remains a repair or coordination problem, not an instruction to ask the user to waive it.

## 12. Commit, push, and local knowledge publication

Retain the existing `$project-commit-push` workflow. Bind one configured remote, its actual push endpoint, and a full destination ref at goal intake. Use the established project branch policy; do not introduce a different branch/merge policy solely for this feature. [S11]

The coordinator should continue to select exact changes, preserve unrelated staged and working files, commit the source, review pending source commits once, perform required owner actions, create any linked follow-up, run normal hooks including Git LFS, push by the supported fast-forward path, and observe the destination commit. Bind verification to those delivered bytes: if source or dependencies changed after Task verification, repeat the affected checks before selection/delivery. A completed status does not certify later edits. [S25]

Preserve its current approved historical baseline, `1f444460099ccaa234c45f739df6d6a2e3748886`, unless the owning workflow legitimately changes it. Do not reset that baseline to the start of every goal cycle; doing so could skip pending reviews.

Extend delegated authority to relevant approval-bearing article operations as well. The accepted-article route has distinct policy adoption, article authority, native knowledge review, local ontology/wiki owners, and local Git follow-up. A goal that authorizes these actions should proceed without repeated human prompts, while keeping each owner receipt and exact scientific/delivery acceptance. [S11] [S17]

If a push acknowledgement is lost, inspect the selected destination before retrying. If the intended commit is already present, record that observation rather than creating another commit. If the remote advanced, reconcile through the normal repository workflow and repeat affected checks. A rejected push does not erase a verified local result, but it does leave the required delivery incomplete.

Do not create an endless stream of bookkeeping commits. Define which goal checkpoints are portable tracked records and which runtime observations remain local. Persist local receipts atomically; publish goal progress at meaningful checkpoints. A commit cannot include a receipt containing that same commit's final hash. Link it in subsequent state and avoid recursively committing receipts of receipts.

If the final goal decision must be in Git, evaluation records verified criteria and a closeout-ready stage. Publish that decision in one defined closeout operation referencing the already observed evidence commits. The coordinator's local checkpoint retains acknowledgement of the closeout push. Only then finalize goal `completed` locally. This local receipt finalization does not require another push. A failed closeout remains delivery-pending; never require another commit merely to publish its own transport receipt.

## 13. Scientific success and stopping

A workflow can automate investigation; it cannot guarantee that a chosen physical hypothesis is true or that a proof exists. Express success as the user's actual requested outcome with evidence that can be checked.

For this project, distinguish the proposed Æther-Flow source, the separately adopted general-relativity benchmark, and Sys4AI's ontology software. Populating the software ontology or reproducing benchmark equations does not establish a physical derivation. [S12] [S15]

Before each study, freeze its question, source versions, assumptions, admissible models, target, regime, reconstruction rules, and approximation status. In fixed-assumption mode, preserve those premises. In authorized open construction, the manager may select new candidate laws or definitions, but must label each addition and its strengthened claim. It may not silently import the desired conclusion.

| Result | How goal evaluation should treat it |
| --- | --- |
| Verified derivation | Satisfies only the stated target/domain supported by current checks. |
| Admissible counterexample | Can complete a goal framed as determining whether a claim follows; does not satisfy a goal requiring a positive derivation. |
| Scoped obstruction | Resolves the excluded model/reconstruction class only. |
| Unresolved search | Preserves useful work and explains what remains open; does not become success through repetition or budget exhaustion. |

A bounded investigation may complete while its scientific question remains open. A proof-required goal remains unmet without the proof. Track these separately from Task and plan completion.

Do not impose an arbitrary small maximum cycle count that defeats the request. Respect explicit user resource limits and real runtime limits. Use bounded execution slices to checkpoint work, not to pretend the goal has ended. Keep execution availability separate from goal lifecycle: a slice may end with the goal still active and resumable. Use bounded backoff for transient failures; do not busy-loop. When repeated attempts produce no new information, require a revised hypothesis or strategy review before more of the same work. Mark a genuine stalled or unavailable condition honestly and retain exact continuation requirements.

For final goal completion, obtain an independent assessment from a suitable existing role of the original criteria and supporting evidence. Keep this as goal-completion review, not a duplicate of every Task's scientific review. The goal manager makes the final delegated acceptance decision after inspecting that assessment and the live artifacts.

## 14. Continuation, interruption, and actual runtime support

Specify two distinct capabilities in the implementation result:

1. **Autonomous execution in an available agent session:** the manager performs multiple cycles without waiting for repeated user approval.
2. **Unattended continuation across process termination or machine restart:** a supported local runner detects resumable work, obtains a valid agent session, and resumes it under the retained mandate.

Markdown instructions can direct an existing session. They do not create a running process after an application closes. The current Curator session configuration expressly does not provide unattended background AI. Do not describe the second capability as installed unless an actual supported runner is provisioned and exercised. [S09]

The local implementation should inspect its host's supported runtime before choosing a continuation mechanism. Use the existing agent/runner API where available. If continuity across shutdown is part of the accepted scope, include runner setup, startup behavior, single-instance execution, retained authority, and actual restart verification in the implementation plan. Do not assume the present chat environment is the local machine or that an earlier host remains available.

On interruption, persist the exact goal/cycle/stage, pending operation identity, current artifact versions, actual native observations, and next safe action. On return, reconcile current processes, locks, canonical owner states, and Git outcomes before resuming. Retain the existing reservation when a launch outcome is uncertain; do not launch a duplicate worker.

User pause, cancel, or revocation should stop new dispatch promptly. Preserve completed work. Let the existing owner finish or recover a transaction that already crossed its commit point; do not interrupt it into inconsistent state. Observe stopping before transferring ownership. A natural completed agent turn is not automatically a revoked execution. An already accepted push cannot be undone by declaring cancellation; record the actual effect and revocation cutoff.

When goal work changes a role, policy, or helper, inspect affected version bindings and reconcile through the owner before continuing. Preserve the original mandate. Do not refresh every digest indiscriminately or treat new governance text as authority to widen the goal.

Keep progress reports brief: current goal criterion, current cycle, finding, next step, and material blocker. Quiet internal bookkeeping should not become repeated notices. Resume a known active goal only under its retained valid mandate; ordinary unrelated prompts must not silently activate new goal work.

## 15. Compact English governance

Use the existing name **Compact English**. Do not invent an encoding, compression syntax, or abbreviation glossary. The objective is less reading with the same decisions and obligations. [S13]

For each new or changed rule, preserve the actor, trigger, authority, prerequisites, required action, exception, result/evidence, and stop or recovery condition when applicable. Preserve `must`, `may`, `only`, `unless`, `all`, and `any` distinctions. Keep exact frontmatter, required headings, case-sensitive paths, commands, field names, links, and literal interfaces.

For changed guidance, freeze the baseline and digest before revision. For new guidance, use the authorized brief and owning contracts as the baseline. Supply an independent reviewer with that baseline before the compact candidate. Require a two-way clause map: every baseline obligation remains, and every new directive has an authorized design basis.

Separate the intentional policy change from compression. Adding delegated approval is a behavior change. It must not be smuggled into a nominal wording cleanup. After that change is reviewed, verify that compression preserves the adopted behavior.

Check every reading route: root instructions, skill discovery, role pairs, references, generated packets, templates, and resumed assignments. A link helps only if the receiving agent actually gets the rule before its decision. Use the owner to update pinned sources or generated outputs; retain exact historical evidence.

Run interface validation and inspect rendered/raw Markdown. Measure complete triggered reading routes where feasible, including references, packets, retries, and failed attempts. Report measured file size separately from model token usage. Do not claim a token-reduction percentage without comparable evidence. Explain any necessary size increase required for correct new behavior.

Keep the root README comprehensive and human-facing as its policy requires. This handoff gives design context; the installed skill should route to focused canonical contracts instead of repeating this entire document.

## 16. Change map

| Surface | Recommended change | Preserve |
| --- | --- | --- |
| `AGENTS.md` and `ROLE.md` | Add explicit goal mode, host role selection, and delegated Task entry. | Default Director, native Task manager, sole writer, ordinary activation. |
| `SPECS.md` and operational docs | Describe optional capability and observed qualification status. | Scientific duties, exact settings, current dependencies, honest status. |
| New goal policy/skill/helper | Define mandate, loop, goal state, decisions, and recovery routing. | Small scope; no replacement Task engine. |
| `Roles/` and role-management contracts | Add valid new pairs and explicit host-specialization selection. | Existing schemas where possible, child activation, generated catalog. |
| `to-trd` contracts/helper/tests | Accept validated delegated activation/approval and bounded recovery. | Live schema 2, helper writes, guards, hashes, document-only semantics. |
| `to-implementation-plan` contracts/helper/tests | Accept validated delegated lifecycle decisions. | Canonical plan, evidence binding, partial recovery, strict completion. |
| `task` and `agent-task` contracts/helper/tests | Bind goal authorization at bootstrap and recovery; strengthen unattended lock qualification. | Actual receipt, writer generation, categories, native reconciliation. |
| Commit coordinator and owner adapters | Accept scoped goal decisions where approval is required. | Historical range, source reviews, owner gates, hooks, endpoint readback. |
| Curator integration | Route scoped governance/knowledge work and review changed guidance. | Session bounds, opt-outs, canonical owners, no implied scheduler. |
| `document-ownership.json` | Register precise new governance, recommendation, goal-state, and generated-view owners. | Existing ownership and historical records. |
| `GOALS/`, `RECOMMENDATIONS/`, ignore rules | Add durable records and appropriate local-runtime exclusions. | No credentials, raw private logs, or competing execution state. |

Update the installed project copies through their actual adoption owner. Reuse existing helper patterns and tests. Changes to a shared skill source or global installation require their own actual scope; this feature does not need an incidental repository-wide skill migration. [S18]

## 17. Recommended implementation sequence

### Phase 1: inspect and freeze compatibility

Inspect the local checkout, uncommitted work, current root guidance, role catalog, helper versions, wrappers, active owner state, runtime capabilities, and Git configuration. Identify exact owner entrypoints and existing tests. Record the behavioral baseline for ordinary workflows.

Resolve design choices from this recommendation within the user's implementation mandate. Do not ask the user to settle routine code layout or task ordering. Preserve a real missing goal or access decision as such.

### Phase 2: establish the delegation contract

Implement and test the goal mandate, concrete decision receipts, shared eligibility evaluation, revocation, and exact-target binding. Add the explicit opt-in authority clauses to owning guidance. Preserve the ordinary human-confirmation path.

This phase must precede a live autonomous loop. Do not start by writing "full authority" in a role and then discovering which checks fail.

### Phase 3: add the goal owner and roles

Create the two required roles through the role helper; decide the engineering-role gap from evidence. Add goal-state storage, recommendations storage, deterministic navigation, and exact-operation checkpoints. Register document ownership and validate Compact English interfaces.

### Phase 4: connect the existing workflows

Wire recommendation → TRD → plan → Task → plan verification → commit/push → goal evaluation. Preserve helper and ontology-guard routing. Implement qualified recovery where existing owners lack sufficient unattended evidence enforcement.

### Phase 5: exercise failure and recovery paths

Use disposable projects and existing test suites to check authority, wrong/stale identities, active locks, canonical/projection partial outcomes, uncertain dispatch, native replacement, failed reviews, and Git delivery recovery. Run only tests justified by changed behavior and existing required gates.

### Phase 6: run a real bounded multi-cycle qualification

Demonstrate at least two cycles with actual native assignments and no repeated human permission prompts. Include a genuine goal evaluation that stops further cycles when the criterion is met. Interrupt once at a selected non-destructive boundary and verify exact resume without duplicate artifacts or competing writers.

Use an isolated qualification project or branch and an authorized destination for delivery testing. A local bare Git remote can test push mechanics; report it separately from a verified push to the intended GitHub endpoint. Do not use the production physics goal as an uncontrolled first runtime test.

If unattended restart is in scope, exercise the actual supported runner across termination/restart. Otherwise report session autonomy and durable recovery as the qualified capabilities, with unattended restart still unimplemented.

### Phase 7: adopt, document, and deliver

Complete independent governance fidelity review and current owner validations. Commit and push through the existing coordinator. Deliver the skill invocation, supported operations, exact capability status, tests/evidence, and any remaining runtime limitation. Stop the installation task when its accepted scope is complete; the user can then invoke the new goal workflow on a research goal.

## 18. Acceptance requirements for the local TRD

These are proposed requirements, not a managed TRD. Preserve their intent and map them to stable IDs in the local requirements document.

| ID | Observable requirement | Essential acceptance evidence |
| --- | --- | --- |
| R01 | Goal mode starts only from explicit invocation with a goal or exact authorized resume. | Reading guidance and ordinary prompts start no goal. |
| R02 | One invocation supplies standing project authority for the complete requested cycle. | Two real cycles proceed without repeated routine permission prompts. |
| R03 | Every approval identifies the actual manager and original mandate. | Receipts bind exact revisions and never invent human review. |
| R04 | Ordinary TRD, plan, Task, Curator, and commit behavior remains compatible. | Focused regressions show unchanged activation and owner rules outside goal mode. |
| R05 | Role creation and selection use existing governance. | New pairs validate; catalog regeneration and host-role selection work. |
| R06 | Recommendations are versioned, sourced, and tied to goal criteria. | Each selected cycle has a recommendation, rationale, and disposition. |
| R07 | Live TRD and plan lifecycles remain distinct from execution. | The live TRD schema-2 lifecycle and the installed plan owner's lifecycle are used correctly. |
| R08 | Task execution preserves one native manager and required teams. | Actual receipts, generations, independence, and category checks pass. |
| R09 | Manager decisions remain within the user's goal and operation scope. | Wrong project, target, actor, generation, and revoked mandate reject before mutation. |
| R10 | Source changes invalidate only affected approvals and evidence. | Stale digest rejects; revised work is reviewed under current bindings. |
| R11 | Qualified lock recovery is automatic. | A proved abandoned owner lock recovers without another human prompt. |
| R12 | Live, uncertain, or unrelated ownership is preserved. | Concurrent-writer and catalog tests show no unsafe removal or write overlap. |
| R13 | Partial and uncertain operations reconcile without duplication. | Failed projection, interrupted create, and lost acknowledgement reconnect to the original result. |
| R14 | Scientific rejection triggers correction or justified new inquiry. | Failure cannot be relabeled a pass by manager approval. |
| R15 | Goal completion is evaluated against original criteria. | Independent assessment and direct evidence show completion; negative/unresolved outcomes retain exact meaning. |
| R16 | Commit and push use existing source-review and delivery owners. | Selected range, owner receipts, normal hooks, and destination commit are verified. |
| R17 | Pause, cancel, and revocation stop new work and preserve committed results. | Native stop/reconciliation and owner transaction boundaries are observed. |
| R18 | Continuation survives the interruptions claimed by the delivered feature. | Actual session resume; actual runner restart if claimed. |
| R19 | Governance uses Compact English with preserved interfaces. | Independent two-way fidelity review, role/loader/link checks, and current generated outputs. |
| R20 | The feature preserves existing knowledge, research, and historical records. | Exact protected-path review and narrow final diff; no incidental legacy migration. |
| R21 | Authority is checked at owner boundaries, including wrapped mutations. | Tests cover delegated admission, existing ontology guards, and stale/revoked authority near commitment. |
| R22 | Progress records do not duplicate canonical Task or plan state. | Goal records link current owner artifacts; mismatch recovery respects each owner. |
| R23 | Resource and no-progress handling does not silently redefine success. | Limits checkpoint or block honestly; repeated failure requires a changed basis. |
| R24 | Goal-related runtime records and publication remain bounded. | No secret/log leakage, unrelated staging, duplicate commits, or receipt-commit recursion. |

Use the relevant existing tests under `.agents/skills/agent-task/tests/`, the TRD and plan packages' test locations, and `tests/test_project_commit.py`. Add focused tests where the changed authority and recovery behavior is not covered. Static tests do not establish actual native identity, context isolation, or unattended execution. Record those runtime observations separately. [S10] [S14] [S16]

## 19. Proposed compact skill entry

The following is a design sketch for the local implementer. It is not an installed skill and its helper interfaces must be implemented before use.

```markdown
---
name: pursue-goal
description: Pursue an explicitly supplied project goal through delegated recommendations, requirements, planning, Task execution, verified delivery, and repeated goal evaluation.
---

# Pursue a goal

Use only for explicit `$pursue-goal` activation or exact authorized resume.
Read the current goal policy and applicable owner contracts before mutation.
The Project Director selects the validated goal-manager role as a host mode.
The invocation delegates in-scope project decisions until completion or revocation.
Record the original mandate; attribute later approvals to the actual manager.

1. Resolve the project, exact goal, authority, criteria, and current owner state.
2. Reconcile pending operations before new dispatch.
3. Obtain a sourced recommendation; review its contribution to the goal.
4. Assign TRD then plan authoring through their owners. Approve exact revisions.
5. Authorize execution and bootstrap a distinct native Task manager.
6. Preserve its sole writer, category team, independence, and current review gates.
7. Inspect evidence and record verification through the plan owner. Complete only
   records whose criteria pass; retain delivery-dependent records and their owners.
8. Commit and push selected work through the existing coordinator. Return the
   observed delivery evidence to owners that must complete their records.
9. Evaluate original goal criteria. Complete any required closeout delivery before
   final goal completion. Otherwise record the next justified cycle and continue.

Resolve in-scope approvals and qualified recovery without another user prompt.
Keep live writers, failed evidence, and unavailable capability distinct.
Use owner recovery; never bypass validation or fabricate human approval.
Pause/cancel stops new dispatch. Reconcile committed or uncertain operations.
Checkpoint on runtime interruption; claim background continuation only when observed.
Keep ordinary workflows unchanged outside goal mode.
```

The installed entry should link the actual canonical contracts, avoid duplicating their details, and give exact supported helper routes. Complete required physics-writing reads still apply when the selected work reaches those routes.

## 20. Example user experience

After installation, the intended simple invocation is:

```text
$pursue-goal

Goal: Determine whether the selected two-field source model gives both fields
one common causal cone throughout the declared admissible domain.

Use the current research baseline. Pursue a verified derivation or a valid
counterexample, retain the scientific conditions, and commit and push the
verified project work through the configured project workflow.
```

This is an example goal, not a claim that such a model has already been selected or verified. The manager should inspect the actual current research and resolve the model/domain from unambiguous evidence. If there is a material missing scientific choice, it can make a delegated choice within the stated objective and record it. It cannot silently claim that the user specified one.

The user should receive a short starting acknowledgement with the interpreted goal and immediate next study, then concise progress. The manager should not stop after writing the first recommendation, creating a plan, or completing one Task when the goal remains unmet.

Provide status, pause, resume, cancel, and inspection operations for the exact goal ID. Their command spelling is an implementation decision. These controls preserve user direction without reintroducing approval prompts at every stage.

**First implementation priority:** establish the real delegation path at the existing owners and prove one complete cycle. **Qualification priority:** prove a second cycle, a justified stop, and interruption recovery. Those observations distinguish a functioning autonomous workflow from a set of Markdown promises.

## Source register

All repository links below are pinned to the reviewed commit. They establish the observed baseline; proposed additions and interfaces in this document are recommendations.

- [S01] Repository commit and source baseline.
- [S02] Root Project Director role and activation/ownership contract.
- [S03] Task workflow entry.
- [S04] Live To-TRD skill and its schema/lifecycle contract.
- [S05] Implementation-plan skill and lifecycle/recovery contract.
- [S06] TRD wayfinding and delegated intake decisions.
- [S07] Role-management workflow.
- [S08] Curator charter.
- [S09] Curator session configuration.
- [S10] Task state helper and lock recovery.
- [S11] Commit coordinator and push workflow.
- [S12] Physics research policy.
- [S13] Compact English policy.
- [S14] Plan owner helper and guard integrations.
- [S15] Project specifications and scientific scope.
- [S16] Git coordinator locking and delivery implementation.
- [S17] Accepted-article workflow.
- [S18] Document ownership registry.
- [S19] Curator autonomous policy configuration.
- [S20] Required role schema and paired-file interface.
- [S21] Current ordinary-child role template.
- [S22] Live TRD schema and lifecycle contract.
- [S23] TRD owner helper and guard integrations.
- [S24] Task state and recovery contract.
- [S25] Commit coordinator push and retry implementation.
- [S26] Agent Task owner entry and orchestration contract.

[S01]: https://github.com/Omegapy/Sys4AI-The-AEther-Flow/commit/ed13194a7e4c27ce970cffa88feef815a5a907c5
[S02]: https://github.com/Omegapy/Sys4AI-The-AEther-Flow/blob/ed13194a7e4c27ce970cffa88feef815a5a907c5/ROLE.md
[S03]: https://github.com/Omegapy/Sys4AI-The-AEther-Flow/blob/ed13194a7e4c27ce970cffa88feef815a5a907c5/.agents/skills/task/SKILL.md
[S04]: https://github.com/Omegapy/Sys4AI-The-AEther-Flow/blob/ed13194a7e4c27ce970cffa88feef815a5a907c5/.agents/skills/to-trd/SKILL.md
[S05]: https://github.com/Omegapy/Sys4AI-The-AEther-Flow/blob/ed13194a7e4c27ce970cffa88feef815a5a907c5/.agents/skills/to-implementation-plan/references/lifecycle-and-recovery.md
[S06]: https://github.com/Omegapy/Sys4AI-The-AEther-Flow/blob/ed13194a7e4c27ce970cffa88feef815a5a907c5/.agents/skills/to-trd/references/wayfinding.md
[S07]: https://github.com/Omegapy/Sys4AI-The-AEther-Flow/blob/ed13194a7e4c27ce970cffa88feef815a5a907c5/.agents/skills/manage-subagent-roles/SKILL.md
[S08]: https://github.com/Omegapy/Sys4AI-The-AEther-Flow/blob/ed13194a7e4c27ce970cffa88feef815a5a907c5/CURATOR.md
[S09]: https://github.com/Omegapy/Sys4AI-The-AEther-Flow/blob/ed13194a7e4c27ce970cffa88feef815a5a907c5/curator-session.yaml
[S10]: https://github.com/Omegapy/Sys4AI-The-AEther-Flow/blob/ed13194a7e4c27ce970cffa88feef815a5a907c5/.agents/skills/agent-task/scripts/task_state.py
[S11]: https://github.com/Omegapy/Sys4AI-The-AEther-Flow/blob/ed13194a7e4c27ce970cffa88feef815a5a907c5/.agents/skills/project-commit/references/coordinator.md
[S12]: https://github.com/Omegapy/Sys4AI-The-AEther-Flow/blob/ed13194a7e4c27ce970cffa88feef815a5a907c5/Policies/physics-research.md
[S13]: https://github.com/Omegapy/Sys4AI-The-AEther-Flow/blob/ed13194a7e4c27ce970cffa88feef815a5a907c5/Policies/agent-markdown.md
[S14]: https://github.com/Omegapy/Sys4AI-The-AEther-Flow/blob/ed13194a7e4c27ce970cffa88feef815a5a907c5/.agents/skills/to-implementation-plan/scripts/plan_state.py
[S15]: https://github.com/Omegapy/Sys4AI-The-AEther-Flow/blob/ed13194a7e4c27ce970cffa88feef815a5a907c5/SPECS.md
[S16]: https://github.com/Omegapy/Sys4AI-The-AEther-Flow/blob/ed13194a7e4c27ce970cffa88feef815a5a907c5/.agents/skills/project-commit/scripts/project_commit_git.py
[S17]: https://github.com/Omegapy/Sys4AI-The-AEther-Flow/blob/ed13194a7e4c27ce970cffa88feef815a5a907c5/docs/physics-workflow.md
[S18]: https://github.com/Omegapy/Sys4AI-The-AEther-Flow/blob/ed13194a7e4c27ce970cffa88feef815a5a907c5/document-ownership.json
[S19]: https://github.com/Omegapy/Sys4AI-The-AEther-Flow/blob/ed13194a7e4c27ce970cffa88feef815a5a907c5/curator.yaml
[S20]: https://github.com/Omegapy/Sys4AI-The-AEther-Flow/blob/ed13194a7e4c27ce970cffa88feef815a5a907c5/.agents/skills/manage-subagent-roles/references/role-schema.md
[S21]: https://github.com/Omegapy/Sys4AI-The-AEther-Flow/blob/ed13194a7e4c27ce970cffa88feef815a5a907c5/.agents/skills/manage-subagent-roles/assets/role-bundle/AGENTS.md.template
[S22]: https://github.com/Omegapy/Sys4AI-The-AEther-Flow/blob/ed13194a7e4c27ce970cffa88feef815a5a907c5/.agents/skills/to-trd/references/trd-contract.md
[S23]: https://github.com/Omegapy/Sys4AI-The-AEther-Flow/blob/ed13194a7e4c27ce970cffa88feef815a5a907c5/.agents/skills/to-trd/scripts/trd.py
[S24]: https://github.com/Omegapy/Sys4AI-The-AEther-Flow/blob/ed13194a7e4c27ce970cffa88feef815a5a907c5/.agents/skills/agent-task/references/task-system-contract.md
[S25]: https://github.com/Omegapy/Sys4AI-The-AEther-Flow/blob/ed13194a7e4c27ce970cffa88feef815a5a907c5/.agents/skills/project-commit/scripts/project_commit_flow.py
[S26]: https://github.com/Omegapy/Sys4AI-The-AEther-Flow/blob/ed13194a7e4c27ce970cffa88feef815a5a907c5/.agents/skills/agent-task/SKILL.md

## Addendum A. Compatibility with the updated commit workflow

**Reviewed November 27, 2026, America/Denver.** Current reviewed `main`: `769cfd7b4d7cd4e63abe12e3e2d0aadd93afed48`, "Automate research publication intake and refresh the project wiki." Compare it with the original review baseline `ed13194a7e4c27ce970cffa88feef815a5a907c5`. The intervening history contains three commits: the reviewed elastic-scalar study, its knowledge follow-up, and this workflow update. The workflow change was also inspected separately against its immediate parent `47ff2565f6fa1dbcdf4681055424a406378fdeaf`. [A01]

**Decision:** retain the proposed goal architecture, roles, TRD/plan integration, and delegated-authority model. Add the following commit/publication integration requirements. The new workflow already supplies more accepted-research automation than the original baseline described; the goal implementation should reuse it.

This addendum supplements Sections 4, 6, 7, 12, 16, 18, and 19 only where they concern research registration, review identity, local publication, and Git delivery. For those details, use the current contracts below. The original recommendation text and its historical source references are retained unchanged. This was a source comparison and inspection of relevant regression fixtures; it was not a new execution of the project's tests or a requalification of the local runtime.

### A.1 Register accepted research at the owner's acceptance step

Add a registration handoff within Stages E–F, using the current research owner:

| Accepted output | Registration condition |
| --- | --- |
| Standalone scientific finding | Scientific acceptance and its exact verified result/approval evidence are present. |
| Article | Scientific acceptance and final article delivery acceptance are both present. |

The owner calls the existing `register-research --baseline BASELINE --handoff FILE` route. Registration may precede the selected source commit. An `awaiting_source_commit` result means that the registration is pending committed source bytes; it does not mean that the scientific result failed. Start the independent Knowledge Curator review in the same active workflow once its exact committed packet is available. Final article delivery acceptance is a research/publication-owner gate, distinct from later Git push acknowledgement. [A02] [A04] [A05]

The goal manager should retain the actual registration receipt. If the research owner already registered the handoff, reuse that identity and its current state. Do not create a second goal-owned intake queue. Both normal Git entry points also recover eligible missed handoffs from selected committed work; use that catch-up behavior instead of a competing discovery routine.

### A.2 Keep registered research reviews distinct from ordinary source review

The existing instruction to review each source commit once still applies to ordinary source review. Registered research adds a separate identity. Multiple findings or articles may share one Git source commit and still need distinct research packets and reviews. [A04] [A06]

| Identity | Use |
| --- | --- |
| Git `source` | Immutable committed evidence; use it in the research review decision and citations. |
| Research `review_id` | Select the registered item's review, owner steps, and recovery. |
| Handoff identity and exact source references | Connect the accepted finding/article to its registration and version. |

For a registered item, use `review_id` with `next-review --source REVIEW_ID`, `reviewer-start`, `record-review`, `advance`, and a selected `article-followup`. Preserve any completed ordinary review of the same Git source. Do not key every research review only by commit SHA or study-folder name.

The thin goal-cycle checkpoint should retain the handoff reference, `review_id`, immutable `source`, pending gate, and owner-receipt references. These are links to coordinator-owned state, not a duplicate research ledger. This refines Section 7 without adding another state system.

Use `register-research` and the normal commit skills for the shared workflow. The older `begin-article` route remains supported for an explicitly scoped article commit and its existing source-based review. Continue an existing scoped operation from its actual receipt; do not restart it merely to use the newer entry point. [A04]

### A.3 Reuse existing standing authority for eligible local publication

The new accepted-research contract already permits an approved finding within the adopted standing policy to proceed through local source admission, ontology publication, and wiki verification without a per-item user decision. Do not introduce a redundant goal-manager approval gate for local steps already covered by that policy. Preserve the scientific acceptance, independent Knowledge Curator review, current owner grants, and exact publication receipts. [A04]

Check that the adopted policy actually covers the selected route. Standalone findings require `standalone-v1` coverage. If a policy adoption or successor is needed and authorized, use the existing owner route; a successor binds `previous_policy_sha256` and `previous_adoption_sha256`. Resume interrupted adoption from its exact inputs and receipt. Do not adopt the policy again for every finding or infer policy coverage from registration alone.

Policy adoption or revision, selected local Git follow-up, and remote delivery retain their separate authority requirements. The future goal mandate can supply the applicable delegated decisions through those owners. Existing applicable authority should be reused without another user prompt. This narrows the implementation work proposed in Section 12: integrate the available standing-policy capability instead of rebuilding it. [A03] [A04]

### A.4 Inspect the research gates for the selected delivery

At Stage G, read `research_intake` from the normal coordinator entry and inspect each relevant item's current review and owner step. Complete the required ordinary reviews and registered research reviews. Verify every approved local ontology/wiki result before reporting its publication complete. Retain finding-level `publish`, `none`, and `blocked` dispositions with their evidence and reasons. Ordinary source-review completion alone does not prove that every selected research finding is resolved. [A02] [A03] [A04]

Scope this check to the current goal and selected delivery. The coordinator's push checks consider research tied to outgoing commits or explicitly selected research reviews, plus acceptance/intake holds affecting outgoing sources. The broader `overview.ready` value can remain false because of historical work that does not block an unrelated selected push. Do not add a blanket rule requiring the goal to clear every historical research item before any delivery. Preserve the coordinator's actual selection and hold rules. [A06]

Retain the original completion discipline: records whose criteria require publication or remote delivery stay open until the relevant owner evidence exists. A successful push cannot substitute for missing scientific acceptance or wiki verification. A verified wiki page cannot substitute for the separately required Git delivery.

### A.5 Reuse research-specific recovery and source binding

For interrupted local publication, reopen the same registered item and owner operation. Reuse completed graph publication and other current receipts; repeat only the remaining or invalidated steps. A partial wiki result must not cause duplicate canonical publication.

An accepted current replacement may supersede an earlier pending research version through the coordinator. Retain earlier handoffs and receipts. An older owner mutation already in progress must still be reconciled through its original operation; a successor does not erase it. [A04] [A05]

When an accepted study is on another existing full local tracking ref, the current `register-research --source-ref REF` route can bind its immutable source without changing the checked-out branch. Git follow-up still requires the checked-out branch to contain the accepted source. Use this existing capability when relevant; do not create a goal-specific branch-switching workaround. [A04] [A08]

### A.6 Refine existing acceptance checks

Keep the original 24 requirements. Apply these additional observations to their existing acceptance evidence:

| Existing requirement | Additional acceptance observation |
| --- | --- |
| R02, standing authority | Eligible local research publication uses the adopted policy without a new per-item user or redundant manager approval. Separate Git authority remains correctly bound. |
| R13, partial/uncertain recovery | Registration before a source commit resumes under the same identity. Interrupted publication and superseded versions retain exact owner operations and receipts. |
| R16, commit/push integration | Two research items sharing one source commit retain distinct `review_id` values and review receipts; completed ordinary source review is reused. |
| R16, selected delivery gates | A selected item's missing acceptance or blocked finding holds the appropriate operation. Unrelated remote-present, unselected historical research does not create a new blanket delivery gate. |
| R22, canonical ownership | Goal checkpoints reference coordinator registrations and results without creating a second canonical research queue. |

Inspect and reuse the new research-intake fixtures under `Verification/accepted-research-publication/TASK-20261127-6492A86D/work/implementation/evidence/test_research_intake.py` and the tracking-source regression under `Verification/research-publication-automation/2026-11-27/tracking-source-regression.py`. These supplement the test locations already named in Section 18. Their presence establishes available regression cases, not that this review executed or passed them. [A07] [A08]

For the compact skill sketch in Section 19, interpret steps 7–8 with this added duty:

> Register eligible accepted research through its current owner; retain its registration and source bindings. During commit/push, process the required ordinary and registered research reviews, verify approved local publication, and return actual delivery evidence to records whose completion depends on it. Reuse standing local authority and preserve separate Git authorization.

No other recommendation changes are required by this commit-workflow update.

### Addendum sources

- [A01] Reviewed main workflow commit.
- [A02] Current project-commit entry.
- [A03] Current project-commit-push entry.
- [A04] Accepted-research intake and local publication contract.
- [A05] Research registration, catch-up, and supersession implementation.
- [A06] Review selection, status, and push-gate implementation.
- [A07] Research-intake regression fixtures.
- [A08] Tracking-source regression fixture.

[A01]: https://github.com/Omegapy/Sys4AI-The-AEther-Flow/commit/769cfd7b4d7cd4e63abe12e3e2d0aadd93afed48
[A02]: https://github.com/Omegapy/Sys4AI-The-AEther-Flow/blob/769cfd7b4d7cd4e63abe12e3e2d0aadd93afed48/.agents/skills/project-commit/SKILL.md
[A03]: https://github.com/Omegapy/Sys4AI-The-AEther-Flow/blob/769cfd7b4d7cd4e63abe12e3e2d0aadd93afed48/.agents/skills/project-commit-push/SKILL.md
[A04]: https://github.com/Omegapy/Sys4AI-The-AEther-Flow/blob/769cfd7b4d7cd4e63abe12e3e2d0aadd93afed48/.agents/skills/project-commit/references/research-intake.md
[A05]: https://github.com/Omegapy/Sys4AI-The-AEther-Flow/blob/769cfd7b4d7cd4e63abe12e3e2d0aadd93afed48/.agents/skills/project-commit/scripts/project_commit_research.py
[A06]: https://github.com/Omegapy/Sys4AI-The-AEther-Flow/blob/769cfd7b4d7cd4e63abe12e3e2d0aadd93afed48/.agents/skills/project-commit/scripts/project_commit_flow.py
[A07]: https://github.com/Omegapy/Sys4AI-The-AEther-Flow/blob/769cfd7b4d7cd4e63abe12e3e2d0aadd93afed48/Verification/accepted-research-publication/TASK-20261127-6492A86D/work/implementation/evidence/test_research_intake.py
[A08]: https://github.com/Omegapy/Sys4AI-The-AEther-Flow/blob/769cfd7b4d7cd4e63abe12e3e2d0aadd93afed48/Verification/research-publication-automation/2026-11-27/tracking-source-regression.py
