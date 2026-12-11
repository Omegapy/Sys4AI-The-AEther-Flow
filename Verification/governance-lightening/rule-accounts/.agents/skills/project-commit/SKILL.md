# Rule account: `.agents/skills/project-commit/SKILL.md`

Previous version: commit `62fa3c229f9adc995a761ad03c7e267899d30a0d`.
60 rules: 60 kept, 0 moved, 0 enforced by a check, 0 retired.


## (frontmatter)

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 1 | name: project-commit | kept | (frontmatter): "name: project-commit" |
| 2 | description: Commit selected changes locally, review project knowledge, and route accepted research to verified local ontology and wiki publication. | kept | (frontmatter): "description: Commit selected changes locally, review project knowledge, and route accepted research to" |

## (opening)

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 3 | Use selected project root and checked-out branch. | kept | (opening): "Use selected project root and checked-out branch." |
| 4 | Read project guidance, [Compact English policy](../../../Policies/agent-markdown.md) and [coordinator contract](references/coordinator.md). | kept | (opening): "Read project guidance, [Compact English policy](../../../Policies/agent-markdown.md) and [coordinator" |
| 5 | Local invocation authorizes local Git work within user's selection. | kept | (opening): "Local invocation authorizes local Git work within user's selection." |
| 6 | Use project push skill when user also authorizes remote delivery. | kept | (opening): "Use project push skill when user also authorizes remote delivery." |

## Commit and review

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 7 | Inspect current parent, index and working changes. | kept | Commit and review: "Inspect current parent, index and working changes." |
| 8 | Select exact staged versions, working files or hunks user intends. | kept | Commit and review: "Select exact staged versions, working files or hunks user intends." |
| 9 | After interruption, reuse pending selection. | kept | Commit and review: "After interruption, reuse pending selection." |
| 10 | Keep unrelated staged and working changes. | kept | Commit and review: "Keep unrelated staged and working changes." |
| 11 | For project-wide work, use [Lean source selection](references/coordinator.md#select-project-lean-sources) to include every new or changed project Lean source. | kept | Commit and review: "For project-wide work, use [Lean source selection](references/coordinator.md#select-project-lean-sources) to" |
| 12 | Honor explicit narrower selection and report any Lean work outside it. | kept | Commit and review: "Honor explicit narrower selection and report any Lean work outside it." |
| 13 | Run `tools/project_commit.py --project-root ROOT begin --mode local --baseline BASELINE` with project Python. | kept | Commit and review: "Run `tools/project_commit.py --project-root ROOT begin --mode local --baseline BASELINE` with project Python." |
| 14 | Add exact selection and message when creating source commit. | kept | Commit and review: "Add exact selection and message when creating source commit." |
| 15 | With no new selection, catch up on committed sources. | kept | Commit and review: "With no new selection, catch up on committed sources." |
| 16 | Read `research_intake` for each detected research item and its pending gate. | kept | Commit and review: "Read `research_intake` for each detected research item and its pending gate." |
| 17 | Call `next-review` to run Knowledge Curator workflow for each new ordinary source and registered research review. | kept | Commit and review: "Call `next-review` to run Knowledge Curator workflow for each new ordinary source and registered research" |
| 18 | Reuse exact recorded decision and receipts. | kept | Commit and review: "Reuse exact recorded decision and receipts." |
| 19 | Reconcile each unfinished reservation against native roster. | kept | Commit and review: "Reconcile each unfinished reservation against native roster." |
| 20 | Before dispatch, use [manage-subagent-roles](../manage-subagent-roles/SKILL.md) to refresh catalog, check fit and read exact knowledge-curator pair. | kept | Commit and review: "Before dispatch, use [manage-subagent-roles](../manage-subagent-roles/SKILL.md) to refresh catalog, check fit" |
| 21 | Assign one reviewer per frozen packet through native tool. | kept | Commit and review: "Assign one reviewer per frozen packet through native tool." |
| 22 | Inherit both current model settings. | kept | Commit and review: "Inherit both current model settings." |
| 23 | Give reviewer frozen committed packet and policies. | kept | Commit and review: "Give reviewer frozen committed packet and policies." |
| 24 | Record actual launch, role reads and delivered review. | kept | Commit and review: "Record actual launch, role reads and delivered review." |
| 25 | Run `advance SOURCE` for pending owner steps. | kept | Commit and review: "Run `advance SOURCE` for pending owner steps." |
| 26 | Review memory for each source and verify applicable ontology and wiki work. | kept | Commit and review: "Review memory for each source and verify applicable ontology and wiki work." |
| 27 | Use [memory](../memory/SKILL.md) and [ontology](../ontology/SKILL.md) operations and exact grants in their current scope. | kept | Commit and review: "Use [memory](../memory/SKILL.md) and [ontology](../ontology/SKILL.md) operations and exact grants in their" |
| 28 | Confirmed Task manager owns required Task memory. | kept | Commit and review: "Confirmed Task manager owns required Task memory." |
| 29 | Reuse its completed note or receipt. | kept | Commit and review: "Reuse its completed note or receipt." |
| 30 | Manual memory saves use memory owner and need no Git changes. | kept | Commit and review: "Manual memory saves use memory owner and need no Git changes." |
| 31 | Select research packet by its `review_id`. | kept | Commit and review: "Select research packet by its `review_id`." |
| 32 | Use required current publication owner for ontology and wiki steps. | kept | Commit and review: "Use required current publication owner for ontology and wiki steps." |
| 33 | Reopen source commits, owner results and any linked follow-up. | kept | Commit and review: "Reopen source commits, owner results and any linked follow-up." |
| 34 | Report completed steps, note IDs, ontology change and wiki status. | kept | Commit and review: "Report completed steps, note IDs, ontology change and wiki status." |
| 35 | If evidence or owner is unavailable, report item, finding and exact pending step. | kept | Commit and review: "If evidence or owner is unavailable, report item, finding and exact pending step." |

## Documentation stage

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 36 | Documentation stage is Curator's second stage, with same shape as knowledge review. | kept | Documentation stage: "Documentation stage is Curator's second stage, with same shape as knowledge review." |
| 37 | [Curator charter](../../../CURATOR.md) gives its authority. | kept | Documentation stage: "[Curator charter](../../../CURATOR.md) gives its authority." |
| 38 | After each new source commit, call `next-documentation`. | kept | Documentation stage: "After each new source commit, call `next-documentation`." |
| 39 | It builds work packet from changed paths and `document-ownership.json`, with no model call. | kept | Documentation stage; its words "with no model call" are dropped, because they only tell what the command does not do: "It builds work packet from changed paths and `document-ownership.json`." |
| 40 | It lints changed agent Markdown at that commit and reports each file over its budget; lint changes no file. | kept | Documentation stage; its words "lint changes no file" are dropped, because they only tell what the command does not do: "It lints changed agent Markdown at that commit and reports each file over its budget." |
| 41 | Empty packet ends stage for that source. | kept | Documentation stage: "Empty packet ends stage for that source." |
| 42 | For non-empty packet, refresh catalog with [manage-subagent-roles](../manage-subagent-roles/SKILL.md) and launch exactly one background `documentation-curator` subagent with inherited model settings. | kept | Documentation stage: "For non-empty packet, refresh catalog with [manage-subagent-roles](../manage-subagent-roles/SKILL.md) and" |
| 43 | Record actual launch with `documentation-start`, then return to user's work. | kept | Documentation stage: "Record actual launch with `documentation-start`, then return to user's work." |
| 44 | At each later invocation, collect finished job with `record-documentation`. | kept | Documentation stage: "At each later invocation, collect finished job with `record-documentation`." |
| 45 | Twin of root governance or `Policies/` file first needs rule check by second subagent and accepted rule ledger ([assignments](references/documentation-assignments.md)). | kept | Documentation stage: "Twin of root governance or `Policies/` file first needs rule check by second subagent and accepted rule" |
| 46 | Record verified twins with `documentation-followup`, one follow-up commit per job. | kept | Documentation stage: "Record verified twins with `documentation-followup`, one follow-up commit per job." |
| 47 | Deliver every other change as proposal. | kept | Documentation stage: "Deliver every other change as proposal." |
| 48 | Running job stays pending, and push does not wait for it. | kept | Documentation stage: "Running job stays pending, and push does not wait for it." |
| 49 | If its agent is gone, drop it with `documentation-abandon`; next `next-documentation` reserves it again. | kept | Documentation stage: "If its agent is gone, drop it with `documentation-abandon`; next `next-documentation` reserves it again." |
| 50 | Report stage state, open proposals and twins that are not current, as `status` lists them. | kept | Documentation stage: "Report stage state, open proposals and twins that are not current, as `status` lists them." |
| 51 | Record user's exact decision with `documentation-proposal`; approved change enters through `begin` as source commit. | kept | Documentation stage: "Record user's exact decision with `documentation-proposal`; approved change enters through `begin` as source" |
| 52 | To test skill or tool fix first, open its sparse `curator/<topic>` worktree with `documentation-prepare`. | kept | Documentation stage: "To test skill or tool fix first, open its sparse `curator/<topic>` worktree with `documentation-prepare`." |

## Research-owner intake

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 53 | When research owner records scientific acceptance for standalone finding, register its exact handoff through `register-research`. | kept | Research-owner intake: "When research owner records scientific acceptance for standalone finding, register its exact handoff through" |
| 54 | For article, research owner registers after final delivery acceptance as well. | kept | Research-owner intake: "For article, research owner registers after final delivery acceptance as well." |
| 55 | Start independent Knowledge Curator review in same active workflow. | kept | Research-owner intake: "Start independent Knowledge Curator review in same active workflow." |
| 56 | Research and publication owners record their own decisions under adopted standing policy. | kept | Research-owner intake: "Research and publication owners record their own decisions under adopted standing policy." |
| 57 | [Accepted research contract](references/research-intake.md) gives required evidence and owner steps. | kept | Research-owner intake: "[Accepted research contract](references/research-intake.md) gives required evidence and owner steps." |
| 58 | Drive every registered item through current owners and verify each approved local wiki result before reporting publication complete. | kept | Research-owner intake: "Drive every registered item through current owners and verify each approved local wiki result before" |
| 59 | Both Git entry points also recover eligible missed handoffs from selected committed work. | kept | Research-owner intake: "Both Git entry points also recover eligible missed handoffs from selected committed work." |
| 60 | Resume pending owner operation from its exact receipt when its inputs are current. | kept | Research-owner intake: "Resume pending owner operation from its exact receipt when its inputs are current." |
