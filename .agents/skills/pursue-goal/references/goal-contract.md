# Goal state

Read the [Compact English policy](../../../../Policies/agent-markdown.md) before editing this guidance. The goal owner keeps portable goal state and exact links to other owners. Native goals, Task execution, TRDs, plans, review queues and Git effects keep their existing owners.

## Open or resume

The trusted interactive host interprets an explicit goal invocation or exact resume. It supplies a `UserInvocation` with `action`, `goal_id`, `event_id`, `message_sha256`, `request_sha256` and `observed_at`. Use the actual event and a digest of its message. Hash the interpreted request with `goal_state.digest`. Keep the full message in its original owner.

- Pass the resolved project root to `GoalStore`. The owner binds `project.json`, Git worktree and common directory, and the current full branch ref. Inspect without activating through `show(goal_id)`.
- Call `create(goal_id, scope, invocation=..., actor=...)` only for the observed start. Hash the scope as the interpreted request. Replaying the same exact start returns its existing identity. The same event cannot open a second goal.
- For `control` or `resume`, hash `control_request(goal_id, action, expected_revision, expected_sha256, reason)`. Supply the current canonical revision and digest. Resume needs the next actor generation and actual ownership evidence. On a fresh host, inspect native ownership and owner results before handing off. Reconcile any pending intent before new work. Cancelled goals and revoked mandates cannot resume.
- After a documented stop and reconciliation, `amend_mandate` uses the exact user change with request `{revision, sha256, scope}`. It writes a new mandate version. Preserve original criteria. A changed scientific scope, objective or exclusion reopens the criteria. A changed destination clears the current delivery link. Earlier evidence remains linked in the archived checkpoint. Use a new goal to replace them.

The host supplies actual `ActorObservation` values. Its `actor`, `generation`, `session`, `observed_at`, and `evidence` bind the observed session. Keep its evidence under `.sys4ai/pursue-goal/`. Portable state stores the session digest and exact evidence locator. Process and authority checks here are cooperative. The supported host and each owner still establish actual runtime permissions and identity. The state owner supplies no unattended continuation.

## Mandate and checkpoint

Specify `objective` as a concise statement. Give stable criterion IDs and their original descriptions in `criteria`. Specify `exclusions`, `scientific_scope` with `mode`, `protected_premises` and `target`, and explicit `grants` with `owner`, `operation` and allowed path prefixes. Specify positive `resource_limits` with units, `continuation: explicit-resume` and a resolved `destination` or null. Set `closeout_required` when the mandate requires a separate final closeout delivery. Preserve separate scientific, publication and delivery checks.

Use `checkpoint` with the current expected revision and SHA-256 after observing the required owner state. Persist the cycle, stage, current criterion ID, next safe action, blocker and criterion evidence. For each owner link retain `owner`, `target_id`, `revision`, `observed_at` and `receipt`. A receipt or evidence locator is an exact project-relative `{path, sha256}` pair. Record purpose and result in the owning artifact. Keep secrets, transcripts and raw runtime output out of tracked records.

Each research link holds `handoff`, `review_id`, immutable Git `source`, `pending_gate` and `receipts`. A pre-commit registration can have null source and review ID. Reopen the coordinator to link its later commitment and review. Distinct review IDs retain separate links even when they share a commit. Keep coordinator queues, dispositions and recovery in their original owner.

A checkpoint can link a `delivery` with `operation_id`, `observed_commit`, `receipt` and `observed_at`. The link must match the current cycle's committed push intent, exact bound head and destination, and the coordinator's actual delivered readback. Advance with the current cycle's required effects reconciled. Before calling `complete`, verify each criterion and obtain an independent assessment of the exact current goal revision and digest. Complete against the checkpoint's exact delivery. Where the mandate requires a final closeout, bind an actual push decision from stage `closeout`. Record its local acknowledgement before completing.

## Recover durable state

| Path | Owner content |
| --- | --- |
| `GOALS/<goal-id>/mandate.json` and `mandates/` | Original and later immutable user mandate versions |
| `GOALS/<goal-id>/goal.json` | Canonical progress, exact bindings, current operation and outcome links |
| `GOALS/<goal-id>/cycles/` and `decisions/` | Immutable checkpoint versions, attributable decisions and owner-result links |
| `GOALS/<goal-id>/GOAL.md`, `GOALS/INDEX.md` | Generated navigation |
| `.sys4ai/pursue-goal/` | Local lock and private runtime evidence |

The owner writes canonical state atomically before generating navigation. A projection error can leave a committed canonical record. Reopen it and call `repair_projections` on the exact revision and digest. Do not repeat an uncertain owner mutation. Follow [delegated owner recovery](owner-integration.md) for a reserved, committing or partial operation. A paused, blocked or cancelled goal may still have an already admitted effect to reconcile.
