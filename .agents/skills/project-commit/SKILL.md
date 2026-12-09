---
name: project-commit
description: Commit selected changes locally, review project knowledge, and route accepted research to verified local ontology and wiki publication.
---

# Project commit

Use selected project root and checked-out branch.
Read project guidance, [Compact English policy](../../../Policies/agent-markdown.md) and [coordinator contract](references/coordinator.md).
Local invocation authorizes local Git work within user's selection.
Use project push skill when user also authorizes remote delivery.

## Commit and review

1. Inspect current parent, index and working changes.
   Select exact staged versions, working files or hunks user intends.
   After interruption, reuse pending selection.
   Keep unrelated staged and working changes.
   For project-wide work, use [Lean source selection](references/coordinator.md#select-project-lean-sources) to include every new or changed project Lean source.
   Honor explicit narrower selection and report any Lean work outside it.
2. Run `tools/project_commit.py --project-root ROOT begin --mode local --baseline BASELINE` with project Python.
   Add exact selection and message when creating source commit.
   With no new selection, catch up on committed sources.
   Read `research_intake` for each detected research item and its pending gate.
3. Call `next-review` to run Knowledge Curator workflow for each new ordinary source and registered research review.
   Reuse exact recorded decision and receipts.
   Reconcile each unfinished reservation against native roster.
   Before dispatch, use [manage-subagent-roles](../manage-subagent-roles/SKILL.md) to refresh catalog, check fit and read exact knowledge-curator pair.
   Assign one reviewer per frozen packet through native tool.
   Inherit both current model settings.
   Give reviewer frozen committed packet and policies.
   Record actual launch, role reads and delivered review.
4. Run `advance SOURCE` for pending owner steps.
   Review memory for each source and verify applicable ontology and wiki work.
   Use [memory](../memory/SKILL.md) and [ontology](../ontology/SKILL.md) operations and exact grants in their current scope.
   Confirmed Task manager owns required Task memory.
   Reuse its completed note or receipt.
   Manual memory saves use memory owner and need no Git changes.
   Select research packet by its `review_id`.
   Use required current publication owner for ontology and wiki steps.
5. Reopen source commits, owner results and any linked follow-up.
   Report completed steps, note IDs, ontology change and wiki status.
   If evidence or owner is unavailable, report item, finding and exact pending step.

## Documentation stage

Documentation stage is Curator's second stage, with same shape as knowledge review.
[Curator charter](../../../CURATOR.md) gives its authority.

1. After each new source commit, call `next-documentation`.
   It builds work packet from changed paths and `document-ownership.json`, with no model call.
   It lints changed agent Markdown at that commit and reports each file over its budget; lint changes no file.
   Empty packet ends stage for that source.
2. For non-empty packet, refresh catalog with [manage-subagent-roles](../manage-subagent-roles/SKILL.md) and launch exactly one background `documentation-curator` subagent with inherited model settings.
   Record actual launch with `documentation-start`, then return to user's work.
3. At each later invocation, collect finished job with `record-documentation`.
   Twin of root governance or `Policies/` file first needs rule check by second subagent and accepted rule ledger ([assignments](references/documentation-assignments.md)).
   Record verified twins with `documentation-followup`, one follow-up commit per job.
   Deliver every other change as proposal.
   Running job stays pending, and push does not wait for it.
   If its agent is gone, drop it with `documentation-abandon`; next `next-documentation` reserves it again.
4. Report stage state, open proposals and twins that are not current, as `status` lists them.
   Record user's exact decision with `documentation-proposal`; approved change enters through `begin` as source commit.
   To test skill or tool fix first, open its sparse `curator/<topic>` worktree with `documentation-prepare`.

## Research-owner intake

When research owner records scientific acceptance for standalone finding, register its exact handoff through `register-research`.
For article, research owner registers after final delivery acceptance as well.
Start independent Knowledge Curator review in same active workflow.
Research and publication owners record their own decisions under adopted standing policy.
[Accepted research contract](references/research-intake.md) gives required evidence and owner steps.

Drive every registered item through current owners and verify each approved local wiki result before reporting publication complete.
Both Git entry points also recover eligible missed handoffs from selected committed work.
Resume pending owner operation from its exact receipt when its inputs are current.
