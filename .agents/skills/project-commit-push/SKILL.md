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
   the same project and reachable rollout baseline.
2. Complete the ordinary source reviews and every required research review and
   owner step for the selected delivery. Read `research_intake` for current
   evidence or owner holds. Verify approved local ontology and wiki results.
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
