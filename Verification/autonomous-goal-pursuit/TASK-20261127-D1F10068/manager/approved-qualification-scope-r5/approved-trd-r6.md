---
schema_version: 2
trd_id: "TRD-20261127-2BB33FA9"
title: "Autonomous goal pursuit"
slug: "autonomous-goal-pursuit"
created_at: "2026-11-27T13:20:31-07:00"
updated_at: "2026-11-29T08:05:05-07:00"
status: "trd_done"
revision: 6
last_action_id: "TO-TRD-006"
status_reason: "The user explicitly approved this exact revision 5 draft. The live Codex restart and resume trial is the only test exception. The recovery behavior and all other release checks remain required."
---

# Task Requirement Document: Autonomous goal pursuit

## Destination

Give the Æther-Flow Project Director an optional `$pursue-goal` workflow for carrying a user-supplied research goal through successive governed studies. The user invokes it once per goal and can inspect, pause, resume or cancel the work.

## Captured user intent

- U01 — The user invoked To-TRD with the attached recommendations, then requested a draft. The current authorization covers this local requirements document.
- U02 — The first release runs autonomously while Codex is open and the goal session is available. If Codex closes or the machine reboots, the workflow waits for the user to resume from the saved checkpoint.
- U03 — The user invoked To-TRD with the revised recommendations in A02. This revision captures Addendum A for requirements review.
- U04 — The user directed this release to omit only the live Codex application restart and explicit resume test. The release requires the recovery behavior and all other checks.
- A01 supplies the proposed behavior for review. In that proposal, one future goal invocation delegates routine decisions for the bounded research loop. Existing project owners retain responsibility for their records and evidence gates.

## Context and sources

- A01 — Attached `AEther_Autonomous_Goal_Workflow_Recommendations_2026-11-27.md`, SHA-256 `e3b5f716120c92c803654dd80c4dde2ef147106027907a9c7edcc72b849ab052`. Its repository review is pinned to `ed13194a7e4c27ce970cffa88feef815a5a907c5`. Section 18 supplies proposed acceptance requirements R01–R24. Sections 14 and 17 make unattended restart conditional. U02 settles that choice for this release.
- A02 — Attached `AEther_Autonomous_Goal_Workflow_Recommendations_2026-11-27 .md`, SHA-256 `014bd6b39175b6a9dbdd3705533351b825848631b224a2c0ba78c0021e7b334f`. The text before Addendum A matches A01. Addendum A §§A.1–A.6 refines accepted-research intake, local publication and Git delivery based on its review of `769cfd7b4d7cd4e63abe12e3e2d0aadd93afed48`.
- P01 — The local Project Director, roles and Task owners define role fit, explicit activation, native manager handoff, sole writer, effective model and reasoning settings, collaboration and independence. [Project guidance](../AGENTS.md), [Director role](../ROLE.md), [Project specifications](../SPECS.md), [Role schema](../.agents/skills/manage-subagent-roles/references/role-schema.md), [Agent Task](../.agents/skills/agent-task/SKILL.md)
- P02 — The installed To-TRD 2.2.0 uses schema 2 and `trd_done` for document approval. The plan owner requires separate readiness, execution and completion decisions. [TRD contract](../.agents/skills/to-trd/references/trd-contract.md), [Plan lifecycle and recovery](../.agents/skills/to-implementation-plan/references/lifecycle-and-recovery.md)
- P03 — The current Curator session enables bounded start-and-return maintenance with unattended background AI disabled. Agent-facing changes follow Compact English and their existing owners. [Curator session settings](../curator-session.yaml), [Curator charter](../CURATOR.md), [Compact English](../Policies/agent-markdown.md)
- P04 — Research and publication policy govern scientific claims, independent review and delivery evidence. [Physics research policy](../Policies/physics-research.md), [Physics publication policy](../Policies/physics-publication.md)
- P05 — The commit coordinator owns source review, selected local knowledge operations, Git delivery and remote readback. Its documented historical review baseline is `1f444460099ccaa234c45f739df6d6a2e3748886`. [Commit coordinator](../.agents/skills/project-commit/references/coordinator.md), [Commit and push](../.agents/skills/project-commit-push/SKILL.md)
- P06 — Current local commit contracts define research registration, review identity, standing local publication authority and selected delivery gates. [Accepted research](../.agents/skills/project-commit/references/research-intake.md), [Project commit](../.agents/skills/project-commit/SKILL.md), [Commit and push](../.agents/skills/project-commit-push/SKILL.md)

## In scope

- Project-local goal activation, delegated decisions, user controls, durable checkpoints and explicit resume in an available Codex session.
- An ordered loop through a sourced recommendation, a managed TRD, a managed plan, a distinct native Task execution, evidence review, verified Git delivery and evaluation against the original goal.
- Qualified project-local recovery and authorized owner operations for accepted research and knowledge, including registration, independent review, local publication and selected delivery. Protect existing research, unrelated work and ordinary workflow entry points.
- Focused compatibility and failure checks, real multi-cycle qualification and observed resume from persisted state.

## Out of scope

- Unattended execution or automatic relaunch after Codex closes or the machine reboots. The first release has no background runner, service or scheduler for goal pursuit.
- Cross-project or global adoption, incidental historical document migration, or replacing the native Task workflow, Curator session maintenance or other canonical owners.
- Unbound remote destinations, journal submission, external messages, spending and unrelated project changes. Each requires its own applicable authority.
- Starting or implementing the proposed workflow from this draft. The research goal example in A01 illustrates future use.
- The live Codex application restart and explicit resume test for this release (U04).

## Task requirements

### REQ-001 - Explicit goal entry

- Requirement: Start goal mode only when the user explicitly invokes `$pursue-goal` with a project goal or explicitly resumes a selected goal by exact ID under a valid mandate.
- Source: A01 §§1, 6A, 14 and 18 (R01). U02.
- Acceptance: An explicit invocation with a usable goal opens one goal record. Reading a recommendation, opening Codex, inspecting status or sending an unrelated request creates no goal and dispatches no goal work.
- Depends on: None.

### REQ-002 - One mandate for successive research cycles

- Requirement: Record an immutable version of the user's project-scoped mandate and use it to carry successive research cycles through the authorized stages without repeated routine approvals.
- Source: A01 §§4, 6, 13, 17 and 18 (R02). U02. A02 §§A.3 and A.6. P06.
- Acceptance: The mandate binds the goal and project identities, resolved root and repository, attributable user instruction, original criteria and exclusions, research mode and protected premises, permitted operations and paths, user-supplied resource limits and continuation policy, and selected Git destination.
- Acceptance: Within that mandate, the manager selects study order and methods and can direct owner-routed role, TRD, plan, Task, local tooling and environment repair, qualified recovery, knowledge and delivery operations. Record inferred project defaults as manager decisions. Raise a missing material intent or access decision only when it prevents authorized progress.
- Acceptance: In a bounded qualification goal, actual native assignments advance at least two consecutive cycles through recommendation, TRD, plan, Task, verification, delivery and goal evaluation after one invocation, with no repeated routine permission prompts.
- Acceptance: Eligible findings proceed through source admission, local ontology publication and wiki verification under the adopted policy without additional per-item approval from the user or goal manager. Standalone findings require `standalone-v1` coverage. Policy adoption or revision, selected local Git follow-up and remote delivery each require their own applicable authority.
- Depends on: REQ-001

### REQ-003 - Attributable delegated decisions

- Requirement: Record each consequential delegated decision under the actual goal manager's identity and execution generation.
- Source: A01 §§4.1, 4.3, 4.4 and 18 (R03).
- Acceptance: The record binds the mandate ID, revision and digest, exact operation and target identity, path, revision and digest where applicable, reviewed evidence, rationale and owner receipt. Human approval is attributed only to an actual human instruction.
- Depends on: REQ-002

### REQ-004 - Compatibility outside goal mode

- Requirement: Preserve ordinary TRD, plan, Task, role, Curator and commit workflows, including their existing activation, approval and ownership rules.
- Source: A01 §§1–3, 5.2 and 18 (R04). P01–P03, P05.
- Acceptance: Focused regressions show ordinary entry points operate with goal mode off, ordinary approval still requires its existing authority, and Curator retains its configured scope and opt-outs. Starting Curator maintenance has no goal activation side effect.
- Depends on: REQ-001

### REQ-005 - Governed goal and recommendation roles

- Requirement: Route goal role selection and creation through the existing role owner, with `goal-manager` as a Project Director host mode and `recommendations-formulator` as a distinct child role.
- Source: A01 §§3, 5 and 18 (R05). P01.
- Acceptance: Both paired roles validate, catalog regeneration finds them and the explicit host route selects the current `goal-manager` pair. Ordinary children gain no host authority from reading the pair. The host mode transition produces no native child launch receipt.
- Acceptance: Qualified roles cover scientific and systems TRD and plan authoring. Add a `physics-systems-engineer` role only if the current catalog and fit review establish a reusable gap. Curator review uses its current scoped route and the role owner retains canonical writes.
- Depends on: REQ-001

### REQ-006 - Sourced next-study recommendations

- Requirement: Obtain a versioned recommendation that identifies one bounded next study and explains its contribution to an unmet goal criterion.
- Source: A01 §§6B, 7, 8 and 18 (R06).
- Acceptance: Each recommendation identifies its author and assignment, goal revision and cycle, exact prior evidence, question, proposed outcome and acceptance, scientific conditions, alternatives, dependencies, feasibility, cost and stopping conditions. The manager links its disposition to the immutable submitted version.
- Acceptance: Revised recommendations retain attribution and supersession. Repeating an unsuccessful route requires new evidence, changed conditions or a distinct hypothesis.
- Depends on: REQ-005

### REQ-007 - Separate document and execution decisions

- Requirement: Use the live TRD and plan owners for each cycle and keep requirements approval, plan approval, execution authorization and evidenced completion distinct.
- Source: A01 §§3, 6C–F, 9 and 18 (R07). P02. A02 §A.4.
- Acceptance: A qualified author captures the study's intended outcome, constraints and observable acceptance in a schema-2 TRD, then creates a plan with requirement links, scoped work, dependencies, acceptance checks, evidence and protected paths. The goal manager reviews the exact revisions before `trd_done` and `ready`. Entry to `in_progress` requires a distinct current decision for that ready plan and supported Task entry.
- Acceptance: One identified plan steward records evidence through the plan owner. The plan completes only after its own current verification and final inspection pass. A Task or plan that requires local publication or remote delivery stays open until its owner receives the evidence for each required result. The Task manager retains the writer assignment and records the terminal response only after its own remaining criteria pass.
- Depends on: REQ-003, REQ-006

### REQ-008 - Native Task ownership and team gates

- Requirement: Execute each accepted study through the delegated Task entry route with one distinct confirmed native Task manager and the existing category teams.
- Source: A01 §§3, 6E–F, 10 and 18 (R08). P01.
- Acceptance: An actual native launch receipt and confirmed activation transfer the canonical Task writer to the exact manager. The host receives evidence through the existing handoff. Current manager, generation and revision gates govern writes and final acceptance.
- Acceptance: A generic subtask uses one accountable worker. A complex subtask uses at least two distinct independent full-problem solvers and a distinct senior. An extra-complex subtask adds one distinct assigned reviewer per solver and requires all current passes before synthesis. Accepted multi-solution work requiring changes uses a distinct implementer.
- Acceptance: Actual assignment evidence confirms exact model and reasoning inheritance, identical frozen solver inputs, independence from sibling candidates, and the applicable collaboration and first-review gates. Queue within observed capacity and preserve the full required team.
- Depends on: REQ-005, REQ-007

### REQ-009 - Bounded delegation and user-owned goal changes

- Requirement: Limit goal-manager decisions to the current mandate's project, paths, operation classes, targets, runtime, delivery destination and scientific constraints.
- Source: A01 §§4, 11 and 18 (R09). P01.
- Acceptance: A wrong project, target, actor or generation, or a revoked mandate, fails before mutation. The manager cannot expand its own scope or replace original goal criteria. A material user change records an attributable new mandate version and retains the original.
- Acceptance: Missing capabilities or external authority yield a specific blocker or a supported route within the current mandate. A recommendation, role file or manager decision alone supplies no additional grant.
- Depends on: REQ-002, REQ-003

### REQ-010 - Current-version revalidation

- Requirement: Invalidate only the affected approvals, reviews and verification when a bound source, dependency, target or assignment changes materially.
- Source: A01 §§6F, 9, 10, 14 and 18 (R10). P01, P02, P04.
- Acceptance: A stale digest fails at the affected owner. Material steering stops and reconciles affected work, binds current inputs through the owner and reruns affected checks. Superseded evidence stays attributable and unaffected current evidence remains eligible.
- Depends on: REQ-007, REQ-008, REQ-009

### REQ-011 - Qualified automatic recovery

- Requirement: Resolve recoverable project holds under the mandate through the current owner once its recovery prerequisites pass.
- Source: A01 §§4.2, 11 and 18 (R11). P01, P02.
- Acceptance: A proved abandoned helper lock is recovered through the owner without another user prompt. Lock recovery verifies exact owner and lock bytes, transaction disposition, and process identity and liveness with boot and process-start evidence or an equivalent owner-supported proof. Recovery and new acquisition are serialized.
- Acceptance: A repairable project defect is corrected and verified through its current owner before the blocked operation resumes. An approval hold is resolved by reviewing the current target and submitting an attributable delegated decision.
- Depends on: REQ-009, REQ-012

### REQ-012 - Preserve live and uncertain ownership

- Requirement: Preserve live, unrelated and uncertain ownership across Task managers, helper locks, shared catalogs and Git write leases.
- Source: A01 §§10, 11 and 18 (R12). P01, P05.
- Acceptance: Live or uncertain ownership, including unverified foreign-host ownership, prevents conflicting writes or lock removal. Age and PID alone are insufficient. A concurrent acquisition or changed lock blocks stale recovery. Any ownership transfer requires observed stop or revocation and the current owner's reconciliation.
- Acceptance: The shared catalog and Git coordinator continue to serialize cooperating writers. If the owner uses fencing, every affected writer checks the current generation before writing. If the evidence cannot qualify recovery, record the unresolved owner and hold dependent mutations.
- Depends on: None.

### REQ-013 - Reconcile incomplete operations without duplication

- Requirement: Record stable operation identity and exact intent before dispatch, then reconcile the owner's actual result after any partial or uncertain outcome.
- Source: A01 §§6A, 7, 11, 12, 14 and 18 (R13). A02 §§A.1, A.5 and A.6. P06.
- Acceptance: Failed projection publication reconnects to the committed canonical record and repairs the projection through its owner. Interrupted TRD or plan creation, uncertain native launch and lost push acknowledgement recover the original record, reservation or delivered commit when observed. Repeated or uncertain input creates no duplicate effect.
- Acceptance: Malformed or unbound records hold dependent work with a precise diagnostic. Canonical state is preserved while its owner establishes the outcome.
- Acceptance: An otherwise eligible registration before the source commit returns `awaiting_source_commit` and resumes under the same identity once the committed packet is available. Interrupted publication reopens the same registered item and owner operation. Reuse current receipts and any completed graph publication while finishing pending or invalidated steps.
- Acceptance: When a current accepted version supersedes pending work, retain earlier handoffs and receipts and reconcile any in-progress earlier mutation through its original operation.
- Depends on: REQ-003, REQ-012

### REQ-014 - Scientific gates and failed findings

- Requirement: Freeze each study's scientific boundary and resolve a failed scientific gate through correction, recheck or a justified new inquiry.
- Source: A01 §§6F, 8, 10, 11, 13 and 18 (R14). P01, P04.
- Acceptance: The study binds its source versions, mode, question, assumptions, admissible models, target and domain, reconstruction rules and approximation status. Fixed-assumption work preserves those premises. An authorized open construction records each addition and its effect on claim scope.
- Acceptance: Scientific records distinguish the physical source assumptions, the separately adopted GR benchmark and the software ontology. Current evidence and independent checks support the research result and any scientific publication. A failed check holds the affected result pending correction and current recheck. Material objections receive evidence-backed owner dispositions before acceptance.
- Depends on: REQ-006, REQ-008, REQ-010

### REQ-015 - Completion against the original goal

- Requirement: Evaluate progress and final completion against every original goal criterion using current evidence and an independent final assessment.
- Source: A01 §§6H, 12, 13, 17 and 18 (R15). P04.
- Acceptance: The manager inspects live evidence and the independent assessment before accepting a completed goal. The goal retains the exact supported meaning of a derivation, counterexample, scoped obstruction or unresolved search. A counterexample satisfies a decision goal only when its criteria allow that outcome. An unmet proof criterion remains open.
- Acceptance: A completed Task, plan or bounded investigation supplies evidence only to the extent supported. Another cycle starts when a material criterion remains and a justified next study is feasible. Once criteria and all required delivery pass, the goal records completion and stops dispatch.
- Depends on: REQ-014, REQ-016, REQ-024

### REQ-016 - Verified delivery through the commit coordinator

- Requirement: Commit and push the exact verified goal-related changes through the existing project commit and push coordinator to one bound destination.
- Source: A01 §§6G, 12, 17 and 18 (R16). P05. A02 §§A.2, A.4–A.6. P06.
- Acceptance: The coordinator verifies selected bytes and the outgoing range, uses its current historical review baseline and prior receipts, runs normal hooks including Git LFS where applicable, uses the supported fast-forward route, and observes the intended commit at the selected endpoint and full ref. Recheck affected work if the source or dependencies changed since verification.
- Acceptance: Unrelated staged and working files are preserved. A rejected or unobserved push keeps delivery pending. Reopen the selected destination before retrying a lost acknowledgement. Reconcile the current cycle's delivery before starting another cycle.
- Acceptance: Complete the required ordinary source reviews and registered research reviews for the selected delivery. Two registered items sharing a source commit use distinct `review_id` values and review receipts. Research decisions and citations use the immutable Git `source`. Reuse any completed ordinary review of that source.
- Acceptance: Inspect the coordinator's `research_intake` and apply its current gates to outgoing sources and explicitly selected research reviews. A missing acceptance or a `blocked` finding holds the applicable operation under those rules. Unselected historical research with sources already at the destination leaves an otherwise eligible push available.
- Depends on: REQ-008, REQ-009, REQ-010, REQ-013

### REQ-017 - User controls and orderly stop

- Requirement: Provide exact-goal inspection, status, pause, resume, cancel and mandate revocation controls while protecting committed results and canonical ownership.
- Source: A01 §§13, 14, 18 (R17) and 20. U02. P01.
- Acceptance: Pause, cancel and revocation stop new dispatch promptly. Observe native stop and reconcile the current transaction before transferring authority. Preserve work across the commit point and record external effects already accepted before the revocation cutoff.
- Acceptance: Status identifies the current criterion, cycle, evidence, next action and material blocker. A resume requires explicit user direction, a resumable goal and a current mandate. Cancelled work and revoked grants cannot continue under their former authority.
- Depends on: REQ-009, REQ-012, REQ-013

### REQ-018 - Session autonomy and explicit checkpoint resume

- Requirement: Continue automatically across research cycles in an available Codex goal session and wait for explicit user resume after Codex closes or the machine reboots.
- Source: U02 — first-release runtime and restart decision. U04 — live restart test exception. A01 §§6A, 14, 17 and 18 (R18).
- Acceptance: The persisted checkpoint includes exact goal and cycle stage, pending operation identity, current artifacts, latest native observations and next safe action. The durable record supports recovery in a fresh Codex session with the original in-memory context gone.
- Acceptance: Record the live Codex application restart and explicit resume test as not exercised for this release (U04). After closure or reboot, reopening Codex or entering an unrelated prompt starts no goal work. On exact explicit resume the manager rechecks the mandate, reconciles processes, locks, owner records and delivery, and continues from the last safe operation without duplicate artifacts or competing writers.
- Depends on: REQ-001, REQ-013, REQ-017, REQ-022

### REQ-019 - Compact English with intact interfaces

- Requirement: Apply the existing Compact English policy to new or revised agent-facing Markdown from the first draft.
- Source: A01 §§1, 15 and 18 (R19). P03, P04.
- Acceptance: Independent review maps duties in both directions against the frozen baseline or authorized brief, keeps intentional policy changes explicit, and checks discovery, role and skill loads, links and current generated outputs. Required literals, reading order and scientific obligations reach each reader before its decision.
- Acceptance: Reading-route comparisons use current complete routes where measurable and report file size separately from model token usage. The root README remains comprehensive and human-facing.
- Depends on: None.

### REQ-020 - Preserve research, knowledge and history

- Requirement: Preserve existing research, knowledge, historical records, unrelated work and governing source boundaries during introduction and use of goal mode.
- Source: A01 §§5.2, 9, 15–16 and 18 (R20). P01–P05.
- Acceptance: The reviewed change set shows only scoped adoption and selected goal work. Existing scientific claims, historical evidence and legacy TRDs retain their owner and meaning, with no incidental migration. Inspect protected paths and current source and owner bindings before dependent use.
- Depends on: REQ-004, REQ-012

### REQ-021 - Check delegation at each owner mutation

- Requirement: Enforce delegated eligibility through the existing owners and wrapped mutations, including a current authority check near the mutation commit point.
- Source: A01 §§4.4, 9 and 18 (R21). P01, P02, P05.
- Acceptance: Tests admit a matching scoped decision and reject stale or revoked authority at the owner's current check. Existing content checks, ontology guard adapters, lifecycle, concurrency and evidence gates still run. Ordinary human confirmation cannot be supplied as a substitute for a delegated decision.
- Depends on: REQ-009, REQ-010

### REQ-022 - Durable goal-level records with owner links

- Requirement: Store the goal mandate, progress, decisions, recommendation dispositions and checkpoint evidence under project-local owners, using exact links to the existing owner records.
- Source: A01 §§4.1, 7, 8, 16 and 18 (R22). A02 §§A.2 and A.6. P06.
- Acceptance: The original mandate remains separate from mutable progress, execution generation and revocation. Goal and recommendation records have stable identity and inspectable navigation. The current stage, pending action or blocker, and evidence for each goal criterion can be inspected from the goal. Linked TRD, plan, Task and delivery state identifies the source version and observation time where shown.
- Acceptance: The goal record stores no competing canonical Task, plan, native goal or review state. On mismatch, the current owning record controls reconciliation.
- Acceptance: The cycle checkpoint links the existing coordinator handoff, `review_id`, immutable Git `source`, pending gate and owner receipts. The coordinator retains canonical research intake and review state.
- Depends on: REQ-002

### REQ-023 - Honest resource limits and stopping conditions

- Requirement: Honor the user's resource bounds and observed runtime capacity while continuing justified work toward unmet criteria when the active session permits.
- Source: A01 §§6H, 8, 13, 14 and 18 (R23). U02.
- Acceptance: Work slices checkpoint safely and distinguish resumable active work from paused, blocked, cancelled or completed goals. Record a specific blocker when no authorized action can progress. A transient failure uses bounded retry or backoff. Repeated failure needs a changed condition, new evidence or a revised hypothesis.
- Acceptance: A resource limit, session ending or repeated inconclusive result leaves unmet criteria visible. A fixed cycle cap cannot substitute for goal evaluation.
- Depends on: REQ-014, REQ-022

### REQ-024 - Bounded goal records and delivery closeout

- Requirement: Retain attributable goal records and delivery evidence while keeping tracked changes, local runtime data and closeout operations bounded.
- Source: A01 §§7, 12 and 18 (R24).
- Acceptance: Portable goal records contain concise durable decisions and evidence links. Credentials, private logs, transcripts and unrelated changes stay out of tracked outputs. Commit selection and receipts remain verifiable and retries create no duplicate commits.
- Acceptance: If final goal decision publication is required, one closeout delivery references the observed evidence commits. The process records delivery acknowledgement locally after push and then finalizes goal completion. A failed or unobserved closeout remains delivery-pending, with no extra commit to publish its own transport receipt.
- Depends on: REQ-016, REQ-022

### REQ-025 - Local knowledge through its existing owners

- Requirement: Route goal-authorized memory, ontology, wiki and accepted-research work through the existing knowledge and publication owners.
- Source: A01 §§3, 4.2, 12 and 16. P03–P05. A02 §§A.1–A.5. P06.
- Acceptance: The research owner registers a standalone finding with exact scientific acceptance, verified result and approval evidence. An article also requires final delivery acceptance by its delivery owner. Use existing `register-research` and retain its receipt. Reuse an existing registration, use coordinator catch-up for eligible missed handoffs and continue already-scoped article operations from their original receipts.
- Acceptance: The independent Knowledge Curator reviews the registered item in the active workflow once the exact committed packet is available. Record each finding's `publish`, `none` or `blocked` disposition with evidence and reasons. For eligible `publish` findings, current owners use their existing grants to admit the exact sources, publish the graph change and verify the wiki before reporting local publication complete.
- Acceptance: Applicable policy adoption, article authority, scientific acceptance, final article delivery acceptance, independent knowledge review, local publication, Git follow-up and remote delivery retain their distinct evidence and receipts.
- Acceptance: A policy successor binds `previous_policy_sha256` and `previous_adoption_sha256`. Resume interrupted adoption from its exact inputs and receipt. Existing memory preferences and opt-outs apply. A missing grant or failed owner check keeps the affected operation pending.
- Acceptance: When an accepted source is on another existing full local tracking ref, bind that immutable source through registration without changing the checkout. Git follow-up requires the checked-out branch to contain the accepted source.
- Depends on: REQ-009, REQ-021

## Decisions

- D01 — First release uses in-session autonomy and explicit resume from disk after closure or reboot. U02 supersedes the conditional unattended option in A01. An available session means Codex can actually run the current goal, subject to observed runtime limits.
- D02 — REQ-001 through REQ-024 map to A01 R01 through R24 in order. REQ-025 covers the additional local knowledge owner behavior in A01 §§4.2 and 12. These are proposed product requirements. This draft records only the present requirements-capture authorization.
- D03 — A01's suggested paths, internal schemas, CLI flag, evaluator placement, plan-steward assignment and file layout are design proposals. Implementation planning selects the smallest compatible interfaces and uses current owner contracts, exact operation binding and durable reconciliation. The explicit invocation and named roles in REQ-001 and REQ-005 remain part of the proposed interface.
- D04 — Goal receipts provide provenance and cooperative enforcement. Actual host capabilities, permissions and native assignments govern execution. The actual remote, endpoint and full ref are resolved and bound at future goal intake under the established branch policy and delegated delivery scope.
- D05 — Qualify in an isolated authorized setting with a bounded goal. A bare local remote can establish push mechanics. An intended remote delivery claim requires observation at that actual endpoint and ref. Static validation, native runtime observations and scientific results carry their own evidence.
- D06 — A01 §6G supplies the first-release delivery rule. Reconcile the current cycle's delivery before the next recommendation.
- D07 — A02 supplies the refinements to registration, review, local publication and selected delivery. Use the current coordinator and owner contracts as the integration baseline. Reuse the available research-intake and tracking-ref regression fixtures where they cover affected behavior. Record actual native and delivery qualification separately.

## Open questions

None.

## Not yet specified

None.

## Assumptions

None.
