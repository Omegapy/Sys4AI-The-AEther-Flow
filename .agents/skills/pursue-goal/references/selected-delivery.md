# Selected research and Git delivery

Read [delegated owner decisions](owner-integration.md), the
[commit coordinator](../../project-commit/references/coordinator.md) and its
[research intake contract](../../project-commit/references/research-intake.md).
Apply [Compact English](../../../../Policies/agent-markdown.md) to changes.

## Select the Git workflow

1. Reuse exact committed sources and completed owner reviews. When an unfinished
   Task needs a committed source for review or local publication, use
   [project commit](../../project-commit/SKILL.md) with `begin --mode local`.
   Verify each selected source and its registration before advancing.
2. Give the Task manager the verified local evidence needed for closure.
   Reopen the manager's canonical `completed` record. When the mandate selects
   remote delivery, run [project commit and push](../../project-commit-push/SKILL.md)
   for that Task. Bind its exact authorized destination and use push mode for
   any remaining commit or review. Omit `--selection` when the sources already
   have exact verified commits.

       begin --mode push --baseline BASELINE --remote NAME --ref refs/heads/BRANCH

3. Verify that the intended head contains the completed Task's exact selected
   sources and that every study in the outgoing range has a completed Task.
   Hold a range that includes unfinished Task work. Reuse eligible reviews and
   keep normal Git hooks, including Git LFS, and fast-forward checks. Reopen the
   selected remote ref and retain its receipt for plan closeout.

Keep an explicitly local scope local. When delivery is requested without a
bound destination or grant, hold that Git effect for the exact user selection.
Follow the [separate editor route](cycle-contract.md#continue-a-goal-triggered-turn)
when applicable. Reuse any matching readback of an already delivered range.

## Protected coordinator calls

1. Use the installed `goal_delivery` module from the active trusted host. Pass
   an exact project root and the normal coordinator argument array after
   `--project-root ROOT`. Select `begin`, `register-research`,
   `article-policy-adopt`, `article-followup` or `push` as separate calls.
   Review and standing publication use their existing independent roles and
   coordinator entry points.
2. Call `prepare(root, argv, paths=(), destination=None)` to derive the exact
   decision call. Owner is `project-commit`. Use the current mandate's resolved
   destination for push mode. Provide exact additional affected paths when the
   command does not derive them, such as a no-new-commit catch-up. Goal selections
   and handoffs must be project-local. For `push`, the call includes the resolved
   destination and intended commit as `target.revision`. Its argument digest
   binds branch, HEAD, destination preimage and outgoing range. The owner
   includes the paths changed by outgoing commits in the grant check.
3. Reserve the decision through the goal owner. Call
   `run(root, argv, store=..., reference=..., observe=..., verify=..., paths=())`
   with the same selection. The coordinator holds its existing checkpoint lock.
   The goal bridge requires an actual current actor through `observe` and
   current prerequisite evidence through `verify`. The owner checks its normal
   inputs, hooks, policy and source prerequisites. During its delegated window,
   it reopens the selected inputs and uses its usual mutation.
4. Inspect the coordinator result and reopen the owner effect before updating
   goal progress. Retain only exact references, the current pending gate and
   attributable observations. Keep native observations, raw Git diagnostics,
   authentication and private transport outside tracked records.

| Call | Required current prerequisite in the host callback |
| --- | --- |
| `begin` with selection | `verified_git_selection`. Reopen current approved source and dependencies for the exact selected Git content. |
| `register-research` | `scientific_acceptance`, `research_owner` and, for articles, `final_article_delivery`. Reopen the actual current responsible owner's exact acceptance and handoff. |
| `article-policy-adopt` | `separate_publication_policy_authority`. Reopen current authority for exact policy and approval. A successor retains both exact predecessor hashes. |
| `article-followup` | `independent_knowledge_review`, `local_publication_readback`, `separate_git_followup_authority`. Reopen the exact review, current wiki result and selected local Git grant. |
| `push` | `verified_git_selection`, `selected_delivery_range`. Reopen the selected Task sources at the intended head, completed Tasks in the outgoing range, current reviews and the authorized endpoint/ref. |
| `recover-transaction` | Original prerequisites and `owner_transaction_disposition`. Confirm the current exact interrupted transaction and original owner decision. |

The callback receives `store, reference, call, checks, details`. It must
authenticate the actual observed owner and assess the applicable independent
verdict and readback. Inspect `details.input_files`, `details.selection`,
`details.handoff`, `details.review` or `details.delivery` when supplied. Match
the current checked operation, actors and exact results. A callback return is
eligible only when its checks actually passed.

## Reopen and reconcile

- `observe_commit(root, call, reference=...)` reopens the original current
  coordinator result and the exact local Git commit. Its `committed` result
  contains `result` with the source, tree, paths and lineage, and `observed_at`.
- `observe_begin(root, call, reference=...)` reopens a source commit or the
  exact coordinator binding when `begin` reused committed work. For reuse,
  `ready` records the bound head, destination and observation time. Use
  `cycle.observe_git` to reconcile this effect before reserving the push.
- `observe_policy(root, call, reference=...)` reopens the adopted policy
  and original receipt. Its `adopted` result contains `policy`, `receipt` and
  `observed_at`.
- `observe_delivery(root, call, reference=...)` reopens the original push
  journal and reads the same configured endpoint and full ref. Its
  `delivered` result contains `destination`, `observed_commit`,
  `observed_at` and the checked `goal_intent`. Use this route after a lost
  acknowledgement before authorizing a repeat. A rejected or unavailable
  readback holds delivery. A confirmed no-effect retry needs its exact prior
  reconciliation.
- For an interrupted Git commit or policy transaction, call `prepare` with
  the original arguments and `original=ORIGINAL_REFERENCE`. Reserve
  `recover-transaction` through the existing goal recovery owner. Call
  `run` with the recovery reference and the same `original`. Reopen and
  reconcile the recovery and original decisions. An owner journal admitted
  under a goal requires its original lineage.
- Retain applicable delivery before starting the next recommendation. For an
  approved final closeout, select one source commit referencing the observed
  evidence commits. Finish its required reviews and delivery. Store the
  acknowledgement locally before finalizing goal completion.

## Research intake

The research owner registers exact accepted findings. Article registration
also needs final article delivery acceptance. Before the source commit the
registration can return `awaiting_source_commit`. Reuse that identity after
committing exact sources and use the coordinator's catch-up for missed
registrations. For a selected local tracking-ref source, use
`register-research --source-ref REF`. Git follow-up still requires accepted
source ancestry on the checked-out branch.

Use `review_id` for the registered item's review and owner steps. Use Git
`source` for immutable evidence and citations. Reuse the ordinary review
already completed for that source. Resolve `publish`, `none` and `blocked`
dispositions through the independent Knowledge Curator and current owners.
Eligible local publication uses the existing adopted standing policy, including
`standalone-v1` coverage for a standalone result. Reopen the same local owner
operation after interruption and preserve completed admission and graph
results. Check current wiki output through coordinator `advance`.

`research_checkpoint(root, handoff, receipts=())` derives the thin owner link
with `handoff`, `review_id`, `source`, `pending_gate` and `receipts`. Pass
exact already verified owner references. Reopen the normal `research_intake`
results and the applicable `advance` result; a derived link records progress.
Push applies its existing exact outgoing and explicit-selection checks.
Unselected historical research already at the destination stays outside those
gates.
