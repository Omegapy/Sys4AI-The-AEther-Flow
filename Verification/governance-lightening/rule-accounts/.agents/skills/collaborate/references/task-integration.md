# Rule account: `.agents/skills/collaborate/references/task-integration.md`

Previous version: commit `62fa3c229f9adc995a761ad03c7e267899d30a0d`.
48 rules: 17 kept, 18 moved, 11 enforced by a check, 2 retired.


## (opening)

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 1 | Use existing artifact.register, baseline.inputs, assignment.context and assignment.inputs without new Task fields, events, storage schemas, teams or publication owners. | kept | Task integration: "Use existing artifact.register, baseline.inputs, assignment.context and assignment.inputs without new Task fields, events, storage schemas, teams or publication owners." |
| 2 | The manager produces and registers each policy version and binds it exactly in the current baseline and reader context. | moved | `.agents/skills/task/SKILL.md#task-collaboration-ownership`: "registers scoped policy and each new version of it, binds it to participant baselines, inputs" |
| 3 | Register selected snapshots only at meaningful boundaries. | kept | Task integration: "Register selected snapshots only at meaningful boundaries." |
| 4 | Never register each post. | kept | Task integration: "Never register each post." |
| 5 | Snapshots contain versions, hashes and coverage without complete conversations. | moved | `.agents/skills/collaborate/references/commands.md`: "Select exact immutable message references/targets and omitted visible coverage && Copy no conversation." |
| 6 | Prepare grants before policy adoption. | kept | Task integration: "Prepare grants before policy adoption." |
| 7 | Include each participant's namespace in fit.writes and only allowed peer namespaces and linked evidence in fit.reads. | kept | Task integration: "Include each participant's namespace in fit.writes and only allowed peer namespaces and linked evidence in fit.reads." |
| 8 | Policy cannot self-grant. | moved | `.agents/skills/collaborate/references/collaboration-contract.md#binding-and-storage`: "Policy grants no extra access." |
| 9 | Solver/reviewer/senior writes stay in work/ASSIGNMENT_ID/collaboration. | moved | `.agents/skills/task/SKILL.md#task-collaboration-ownership`: "solvers, reviewers and seniors in their fixed Task work namespaces" |
| 10 | Generic workers and implementers use selected baseline grants. | moved | `.agents/skills/task/SKILL.md#task-collaboration-ownership`: "Generic workers and implementers write in granted evidence area outside canonical Tasks/" |
| 11 | The manager requires its explicit namespace. | moved | `.agents/skills/collaborate/references/collaboration-contract.md`: "Manager policy and snapshot namespaces require express grants." |
| 12 | The adapter calls the installed Task shape validator and canonical producer, current_subtask, candidate_set, review_set, synthesis_current and acceptance_current functions. | enforced | .agents/skills/collaborate/scripts/collaboration_task.py: owner_interface requires these Task owner functions, otherwise COLLAB_OWNER_UNSUPPORTED |
| 13 | Message claims cannot stand in for these checks. | moved | `.agents/skills/collaborate/references/collaboration-contract.md#contributions-and-visibility`: "A phase or claimed gate supplies no proof." |
| 14 | Unknown Task/policy versions, forged actor, stale generation, changed policy, missing binding and private-file access return bounded constant errors. | enforced | .agents/skills/collaborate/scripts/collaboration_task.py: COLLAB_OWNER_UNSUPPORTED, COLLAB_VERSION, COLLAB_IDENTITY, COLLAB_STALE, COLLAB_POLICY, COLLAB_INPUT, COLLAB_SCOPE |
| 15 | Selected version 2 also requires protected live native protocol admission. | moved | `.agents/skills/collaborate/references/collaboration-contract.md#binding-and-storage`: "Version 2 retains protected live native-context checks." |
| 16 | Before formal review, synthesis, acceptance or completion, inspect permitted current objections and emit a selected snapshot. | kept | Task integration: "Before formal review, synthesis, acceptance or completion, inspect permitted current objections and emit a selected snapshot." |
| 17 | Senior and manager each provide an attributed assessment with current canonical decision IDs and evidence. | kept | Task integration: "Senior and manager each provide an attributed assessment with current canonical decision IDs and evidence." |
| 18 | Answered/handled receipts confer no assessment. | kept | Task integration: "Answered/handled receipts confer no assessment." |
| 19 | Deferred current material objections block. | kept | Task integration: "Deferred current material objections block." |
| 20 | Recheck exact targets and current gates when versions change, get the owner disposition, and retain unrelated unchanged evidence. | kept | Task integration: "Recheck exact targets and current gates when versions change, get the owner disposition, and retain unrelated unchanged evidence." |
| 21 | For material input changes stop and reconcile, send_message the exact packet, commit assignment.inputs, then followup_task. | moved | `.agents/skills/agent-task/references/orchestration-contract.md#implemented-cli-and-exact-payloads`: "For a material same-ID input change, first observe the assignment completed or stopped. && Record `assignment.inputs` to validate and bind the current context, scope, and capacity; only then use `collaboration.followup_task` to wake it." |
| 22 | Unchanged inputs keep assignment.resume. | moved | `.agents/skills/agent-task/references/orchestration-contract.md#implemented-cli-and-exact-payloads`: "An unchanged-input continuation uses `assignment.resume` before waking the same native instance." |
| 23 | Receipts grant no new write lease. | enforced | .agents/skills/collaborate/scripts/collaboration_task.py: writable stops with COLLAB_LEASE unless assignment and execution are active |
| 24 | The helper writes no canonical Task, Responses or INDEX/TASK projections. | moved | `.agents/skills/collaborate/references/collaboration-contract.md`: "never writes Task projections && The helper does no native launch, invocation, polling or lifecycle write." |
| 25 | The adapter preflights the exact required owner interface before invoking gates. | enforced | .agents/skills/collaborate/scripts/collaboration_task.py: owner_interface stops with COLLAB_OWNER_UNSUPPORTED before any gate runs |
| 26 | The current profile uses its protected versioned/native-input API. | retired | It describes how the adapter works inside; no agent acts on it. |
| 27 | Reviewed exact depot-v1 uses existing version 1 reads and exact context-reference checks. | moved | `.agents/skills/collaborate/references/commands.md#installation-and-recovery`: "Reviewed depot-v1 requires its own exact Task/orchestration/role-helper bytes, supports 1 only and preserves root Task policy." |
| 28 | It cannot admit version 2 or claim its native broker attestation. | moved | `.agents/skills/collaborate/references/commands.md#installation-and-recovery`: "It supplies no version 2 broker or current-input role acknowledgement." |
| 29 | Unknown editions return COLLAB_OWNER_UNSUPPORTED. | moved | `.agents/skills/collaborate/references/commands.md#installation-and-recovery`: "Absent, unknown, customized or changed target owners give COLLAB_OWNER_UNSUPPORTED" |
| 30 | Compatibility changes no owner validators, schemas or helpers. | retired | It says what the adapter does not change; the adapter only reads the Task owner's files, so no wrong action follows. |
| 31 | Open a reviewer's gate only on the exact current assigned candidate and exact current review evidence. | enforced | .agents/skills/collaborate/scripts/collaboration_task.py: first_review stops with COLLAB_GATE unless there is exactly one current assigned candidate, and opens only on this reviewer's own review of it |
| 32 | Preserve superseded reviews. | moved | `.agents/skills/collaborate/references/collaboration-contract.md`: "Preserve original candidates and reviews." |
| 33 | They cannot release a new target or block a later valid assigned re-review from opening the first-assessment gate. | enforced | .agents/skills/collaborate/scripts/collaboration_task.py: first_review counts only this reviewer's review of the current candidate, baseline and round |
| 34 | Corrupt or missing current evidence fails. | enforced | .agents/skills/collaborate/scripts/collaboration_task.py: first_review stops with COLLAB_GATE when findings are changed or missing |
| 35 | The owning project's installed Task/orchestration/native/role-helper provider must match one complete exact OWNER_PROFILES entry before execution. | enforced | .agents/skills/collaborate/scripts/collaboration_task.py: provider_profile compares every Task owner file with OWNER_PROFILES, otherwise COLLAB_OWNER_UNSUPPORTED |
| 36 | Source CLI also checks the target. | moved | `.agents/skills/collaborate/references/commands.md#installation-and-recovery`: "A source neighbor cannot substitute for the selected owner." |
| 37 | A compatible neighbor cannot replace absent, unknown or customized target bytes. | moved | `.agents/skills/collaborate/references/collaboration-contract.md`: "Unknown, older or customized providers fail constant preflight before execution. A compatible neighbor is insufficient." |
| 38 | Execute verified frozen target buffers and only reviewed dynamic imports. | enforced | .agents/skills/collaborate/scripts/collaboration_task.py: task_module runs only checked bytes and stops any other module with COLLAB_OWNER_UNSUPPORTED |
| 39 | Cached Context and provider reuse recheck installed bytes. | enforced | .agents/skills/collaborate/scripts/collaboration_task.py: task_module and Context.current reread installed bytes (COLLAB_OWNER_UNSUPPORTED, COLLAB_STALE) |
| 40 | Source or target edition changes require explicit reviewed compatibility and source adoption. | moved | `.agents/skills/collaborate/references/commands.md#installation-and-recovery`: "Before copying, review digests, preservation and overwrite boundaries. Absent or byte-identical selected targets may be adopted. Stop for a customized one." |
| 41 | The current profile stays byte-pinned and alters no Task owner module. | enforced | .agents/skills/collaborate/scripts/collaboration_task.py: OWNER_PROFILES pins each Task owner file by SHA-256 |
| 42 | Assess every material=True contribution regardless of type, including questions, help requests, notes and proposals. | kept | Task integration: "Assess every material=True contribution regardless of type, including questions, help requests, notes and proposals." |
| 43 | New material posts require an exact target version. | kept | Task integration: "New material posts require an exact target version." |
| 44 | Keep valid targetless v1 history. | kept | Task integration: "Keep valid targetless v1 history." |
| 45 | Assess it explicitly at message level with target:null, current canonical decision, independent evidence and reason. | kept | Task integration: "Assess it explicitly at message level with target:null, current canonical decision, independent evidence and reason." |
| 46 | It cannot count as silently assessed or stay permanently irresolvable. | kept | Task integration: "It cannot count as silently assessed or stay permanently irresolvable." |
| 47 | Material=False speculation creates no mandatory veto. | kept | Task integration: "Material=False speculation creates no mandatory veto." |
| 48 | Informal answered receipts resolve neither case. | kept | Task integration: "Answered/handled receipts confer no assessment." |
