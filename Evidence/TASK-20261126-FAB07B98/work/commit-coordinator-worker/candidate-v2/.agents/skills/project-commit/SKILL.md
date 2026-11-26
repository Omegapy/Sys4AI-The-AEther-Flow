---
name: project-commit
description: Commit selected changes locally and review the committed sources for project memory, ontology, and wiki updates. Use for routine project commits and local catch-up.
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
2. Run `tools/project_commit.py --project-root ROOT begin --mode local --baseline
   BASELINE` with the project Python. Add the exact selection and message when
   creating a source commit. With no new selection, catch up on committed sources.
3. Call `next-review`. Reconcile any existing reservation against the native
   roster. Before dispatch, use [manage-subagent-roles](../manage-subagent-roles/SKILL.md)
   to refresh the catalog, check fit and read the exact knowledge-curator pair.
   Assign one reviewer per source through the native tool. Inherit both current
   model settings. Give the reviewer the frozen committed packet and policies.
   Record the actual launch, role reads and delivered review.
4. Run `advance SOURCE` through the review and required owner steps in this
   invocation. Use the [memory](../memory/SKILL.md) and
   [ontology](../ontology/SKILL.md) operations and exact grants in their current
   scope. The confirmed Task manager owns required Task memory. Reuse its
   completed note or receipt. Manual memory saves use the memory owner and need
   no Git changes.
5. Reopen the source commits, owner results and any linked follow-up. Report the
   completed steps, note IDs, ontology change and wiki status. If evidence or an
   owner is unavailable, report the exact pending step and preserve local work.

