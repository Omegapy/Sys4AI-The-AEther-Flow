---
name: project-commit-push
description: Run the project commit workflow and push its verified Git range to one user-authorized destination ref.
---

# Project commit and push

Use this skill when user authorizes remote Git delivery for selected project.
Follow [Compact English policy](../../../Policies/agent-markdown.md) and full [project commit skill](../project-commit/SKILL.md).
Use its shared source selection, research intake, review and owner workflow.

1. Select one configured remote and exact destination branch.
   Run shared `begin` command with `--mode push --remote NAME --ref refs/heads/BRANCH`.
   Keep same project and reachable rollout baseline.
   For project-wide delivery, use [Lean source selection](../project-commit/references/coordinator.md#select-project-lean-sources).
   If local work is already committed, empty Lean selection verifies coverage without creating another commit.
2. Review new sources and finish pending Knowledge Curator or owner work.
   Reuse completed memory, ontology and wiki receipts and their existing follow-up commits.
   Collect finished documentation job; do not wait for running one.
   Read `research_intake` for current evidence or owner holds.
   Verify approved local publication and actual outgoing range.
   Obtain existing exact Git approval for any selected publication follow-up.
   Run `push` through shared coordinator for explicitly authorized range.
   Keep normal Git hooks, including Git LFS, and use fast-forward update.
3. Report selected destination ref and commit ID observed at its push endpoint.
   For rejected or unobserved result, retain local commits.
   On retry, reopen selected range and destination.
   Reuse completed reviews, owner receipts and follow-up commits.

Read [coordinator contract](../project-commit/references/coordinator.md) for exact commands and recovery evidence.

Use [accepted research contract](../project-commit/references/research-intake.md) for handoffs, finding review and local publication recovery.
