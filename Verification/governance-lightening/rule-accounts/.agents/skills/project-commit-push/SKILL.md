# Rule account: `.agents/skills/project-commit-push/SKILL.md`

Previous version: commit `62fa3c229f9adc995a761ad03c7e267899d30a0d`.
24 rules: 22 kept, 2 moved, 0 enforced by a check, 0 retired.


## (frontmatter)

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 1 | name: project-commit-push | kept | (opening): "name: project-commit-push" |
| 2 | description: Run the project commit workflow and push its verified Git range to one user-authorized destination ref. | kept | (opening): "description: Run the project commit workflow and push its verified Git range to one user-authorized destination ref." |

## (opening)

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 3 | Use this skill when user authorizes remote Git delivery for selected project. | kept | Project commit and push: "Use it when user authorizes remote delivery of selected project." |
| 4 | Follow [Compact English policy](../../../Policies/agent-markdown.md) and full [project commit skill](../project-commit/SKILL.md). | kept | Project commit and push (Compact English policy: AGENTS.md, Standing rules): "It is [project commit](../project-commit/SKILL.md) with delivery at end." |
| 5 | Use its shared source selection, research intake, review and owner workflow. | kept | Project commit and push: "It is [project commit](../project-commit/SKILL.md) with delivery at end." |
| 6 | Select one configured remote and exact destination branch. | kept | What you judge: "Authority: user named remote and branch for this range" |
| 7 | Run shared `begin` command with `--mode push --remote NAME --ref refs/heads/BRANCH`. | kept | Command: "`begin --mode push --remote NAME --ref refs/heads/BRANCH`" |
| 8 | Keep same project and reachable rollout baseline. | kept | Command: "same project and baseline" |
| 9 | For project-wide delivery, use [Lean source selection](../project-commit/references/coordinator.md#select-project-lean-sources). | kept | What you judge: "Coverage of project-wide delivery: [Lean source selection](../project-commit/references/coordinator.md#select-project-lean-sources)." |
| 10 | If local work is already committed, empty Lean selection verifies coverage without creating another commit. | kept | What you judge: "Empty selection confirms that all Lean sources are committed." |
| 11 | Review new sources and finish pending Knowledge Curator or owner work. | kept | What you judge: "Open work: finish pending reviews and owner steps" |
| 12 | Reuse completed memory, ontology and wiki receipts and their existing follow-up commits. | kept | What you judge: "reuse completed ones." |
| 13 | Collect finished documentation job; do not wait for running one. | moved | `CURATOR.md`: "Unfinished job stays pending. Next commit invocation collects it; push does not wait." |
| 14 | Read `research_intake` for current evidence or owner holds. | moved | `.agents/skills/project-commit/SKILL.md#commit-and-review`: "Read `research_intake` for each detected research item and its pending gate." |
| 15 | Verify approved local publication and actual outgoing range. | kept | What you judge: "look at those commits first. && approved any publication follow-up in it." |
| 16 | Obtain existing exact Git approval for any selected publication follow-up. | kept | What you judge: "and approved any publication follow-up in it." |
| 17 | Run `push` through shared coordinator for explicitly authorized range. | kept | Command, What you judge: "then `push`. && user named remote and branch for this range" |
| 18 | Keep normal Git hooks, including Git LFS, and use fast-forward update. | kept | What you judge: "Update is fast-forward, with normal Git hooks." |
| 19 | Report selected destination ref and commit ID observed at its push endpoint. | kept | What you judge: "Result: report ref and commit ID seen at destination." |
| 20 | For rejected or unobserved result, retain local commits. | kept | What you judge: "Rejected or unseen: keep local commits" |
| 21 | On retry, reopen selected range and destination. | kept | What you judge: "reopen same range." |
| 22 | Reuse completed reviews, owner receipts and follow-up commits. | kept | What you judge: "reuse completed ones." |
| 23 | Read [coordinator contract](../project-commit/references/coordinator.md) for exact commands and recovery evidence. | kept | Command: "Exact commands and recovery: [coordinator contract](../project-commit/references/coordinator.md)" |
| 24 | Use [accepted research contract](../project-commit/references/research-intake.md) for handoffs, finding review and local publication recovery. | kept | Command: "research handoffs: [accepted research contract](../project-commit/references/research-intake.md)." |
