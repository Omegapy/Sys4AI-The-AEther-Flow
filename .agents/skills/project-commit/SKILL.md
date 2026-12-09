---
name: project-commit
description: Commit selected changes locally, review project knowledge, and route accepted research to verified local ontology and wiki publication.
---

# Project commit

Use the selected project root and checked-out branch. Read the project guidance,
the [Compact English policy](../../../Policies/agent-markdown.md), and the
[coordinator contract](references/coordinator.md). A local invocation authorizes
local Git work within the user's selection. Use the project push skill when the
user also authorizes remote delivery.

## Commit and review

1. Inspect the current parent, index and working changes. Select the exact
   staged versions, working files, or hunks the user intends. Reuse the pending
   selection after interruption. Keep unrelated staged and working changes.
   For project-wide work, use [Lean source selection](references/coordinator.md#select-project-lean-sources)
   to include every new or changed project Lean source. Honor an explicit
   narrower selection and report any Lean work outside it.
2. Run `tools/project_commit.py --project-root ROOT begin --mode local --baseline
   BASELINE` with the project Python. Add the exact selection and message when
   creating a source commit. With no new selection, catch up on committed sources.
   Read `research_intake` for each detected research item and its pending gate.
3. Call `next-review` to run the Knowledge Curator workflow for each new
   ordinary source and registered research review. Reuse the exact recorded
   decision and receipts. Reconcile each unfinished reservation against the native
   roster. Before dispatch, use [manage-subagent-roles](../manage-subagent-roles/SKILL.md)
   to refresh the catalog, check fit and read the exact knowledge-curator pair.
   Assign one reviewer per frozen packet through the native tool. Inherit both current
   model settings. Give the reviewer the frozen committed packet and policies.
   Record the actual launch, role reads and delivered review.
4. Run `advance SOURCE` for pending owner steps. Review memory for each source
   and verify applicable ontology and wiki work. Use the [memory](../memory/SKILL.md) and
   [ontology](../ontology/SKILL.md) operations and exact grants in their current
   scope. The confirmed Task manager owns required Task memory. Reuse its
   completed note or receipt. Manual memory saves use the memory owner and need
   no Git changes. Select a research packet by its `review_id`. Use the
   required current publication owner for the ontology and wiki steps.
5. Reopen the source commits, owner results and any linked follow-up. Report the
   completed steps, note IDs, ontology change and wiki status. If evidence or an
   owner is unavailable, report the item, finding and exact pending step.

## Documentation stage

The documentation stage is the Curator's second stage, with the same shape as the
knowledge review. The [Curator charter](../../../CURATOR.md) gives its authority.

1. After each new source commit, call `next-documentation`. It builds the work
   packet from the changed paths and `document-ownership.json`, with no model call.
   It lints changed agent Markdown at that commit and reports each file over its
   budget; the lint changes no file. An empty packet ends the stage for that source.
2. For a non-empty packet, refresh the catalog with
   [manage-subagent-roles](../manage-subagent-roles/SKILL.md) and launch exactly one
   background `documentation-curator` subagent with inherited model settings.
   Record the actual launch with `documentation-start`, then return to the user's
   work.
3. At each later invocation, collect a finished job with `record-documentation`.
   A twin of a root governance or `Policies/` file first needs a rule check by a
   second subagent and an accepted rule ledger
   ([assignments](references/documentation-assignments.md)). Record the verified
   twins with `documentation-followup`, one follow-up commit per job. Deliver every other change as a proposal. A running job stays
   pending, and a push does not wait for it. If its agent is gone, drop it with
   `documentation-abandon`; the next `next-documentation` reserves it again.
4. Report the stage state, the open proposals and the twins that are not current,
   as `status` lists them. Record
   the user's exact decision with `documentation-proposal`; an approved change
   enters through `begin` as a source commit. To test a skill or tool fix first,
   open its sparse `curator/<topic>` worktree with `documentation-prepare`.

## Research-owner intake

When the research owner records scientific acceptance for a standalone finding,
register its exact handoff through `register-research`. For an article, the research
owner registers after final delivery acceptance as well. Start the independent
Knowledge Curator review in the same active workflow. The research and publication
owners record their own decisions under the adopted standing policy. The
[accepted research contract](references/research-intake.md) gives the required
evidence and owner steps.

Drive every registered item through the current owners and verify each approved
local wiki result before reporting publication complete. Both Git entry points
also recover eligible missed handoffs from selected committed work. Resume a
pending owner operation from its exact receipt when its inputs are current.

