---
name: project-commit-push
description: Run the project commit workflow and push its verified Git range to one user-authorized destination ref.
---

# Project commit and push

Use this skill when the user authorizes remote Git delivery for the selected
project. Follow the [Compact English policy](../../../Policies/agent-markdown.md)
and the full [project commit skill](../project-commit/SKILL.md). Use its shared
source selection, research intake, review and owner workflow.

1. Select one configured remote and exact destination branch. Run the shared
   `begin` command with `--mode push --remote NAME --ref refs/heads/BRANCH`. Keep
   the same project and reachable rollout baseline. For project-wide delivery,
   use [Lean source selection](../project-commit/references/coordinator.md#select-project-lean-sources).
   If local work is already committed, an empty Lean selection verifies
   coverage without creating another commit.
2. Review new sources and finish pending Knowledge Curator or owner work.
   Reuse completed memory, ontology and wiki receipts and their existing
   follow-up commits. Collect a finished documentation job; do not wait
   for a running one. Read `research_intake` for current evidence or owner holds.
   Verify approved local publication and the actual outgoing range.
   Obtain the existing exact Git approval for any selected publication
   follow-up. Run `push` through the shared coordinator for the explicitly
   authorized range. Keep normal Git hooks, including Git LFS, and use a
   fast-forward update.
3. Report the selected destination ref and the commit ID observed at its push
   endpoint. For a rejected or unobserved result, retain the local commits.
   Reopen the selected range and destination on retry. Reuse completed reviews,
   owner receipts and follow-up commits.

Read the [coordinator contract](../project-commit/references/coordinator.md) for
the exact commands and recovery evidence.

Use the [accepted research contract](../project-commit/references/research-intake.md)
for handoffs, finding review and local publication recovery.
