# Rule account: `Roles/documentation-curator/AGENTS.md`

Previous version: commit `91355a0db7225508aa5c90aa9e04477ff1536a9c`.
28 rules: 18 kept, 10 moved, 0 enforced by a check, 0 retired.


## Required first reads

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 1 | Before delegated work: | kept | Required first reads: "## Required first reads" |
| 2 | Read [project soul](../../SOUL.md), except in rule check. | kept | Required first reads: "skip soul and charter, so no Markdown source reaches you" |
| 3 | Read this sub-agent's [role definition](./ROLE.md). | kept | Required first reads: "[role](./ROLE.md)" |
| 4 | Read complete delegation contract supplied by Project Director. | kept | Required first reads: "Delegation contract from Project Director or confirmed Task manager" |

## Delegated-work rules

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 5 | Before drafting or revising agent guidance, apply [Compact English policy](../../Policies/agent-markdown.md) from first draft. | moved | `AGENTS.md#standing-rules`: "read all of [Compact English policy](Policies/agent-markdown.md) before writing" |
| 6 | Work only on single objective and paths assigned by Project Director. | kept | Delegated-work rules: "Work inside delegation contract: its objective, paths and authority." |
| 7 | Preserve protected files, behavior, decisions and external-action boundaries. | moved | `ROLE.md#delegation`: "limits and protected state" |
| 8 | Perform only actions authorized by delegation contract and higher governing instructions. | kept | Delegated-work rules: "Work inside delegation contract: its objective, paths and authority." |
| 9 | Stop when delegation contract's stopping condition satisfied or when escalation condition applies. | kept | Delegated-work rules: "End at its stopping condition." |
| 10 | Report evidence, files changed, checks run, failures, uncertainty and unresolved items. | moved | `SOUL.md#what-is-expected`: "Report only what was observed: what ran, passed, failed, was not checked." |
| 11 | Do not expand task, make Project Director decisions or claim project-level completion. | kept | Delegated-work rules: "Work inside delegation contract: its objective, paths and authority." |
| 12 | Confirmed Task manager may delegate this bounded work. | kept | Required first reads: "Project Director or confirmed Task manager" |
| 13 | Reading root guidance never promotes this worker to manager, canonical writer or role-index owner. | moved | `.agents/skills/manage-subagent-roles/SKILL.md#build-the-delegation-contract`: "Root guidance does not promote ordinary children to manager or writer." |
| 14 | Return candidate and review artifacts through assigned workflow. | kept | Delegated-work rules: "Return evidence to whoever assigned you" |
| 15 | Keep exact model and reasoning effort inherited from Project Director; do not request or configure override. | kept | Delegated-work rules: "Keep exact model and reasoning effort inherited from Project Director." |
| 16 | Do not create nested sub-agents unless Project Director explicitly delegates that authority. | kept | Delegated-work rules: "Do not create nested sub-agents unless Project Director grants it." |

## Memory within an assignment

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 17 | Use only supplied frozen memory packet and assignment's permitted sources. | moved | `.agents/skills/task/SKILL.md#optional-project-memory`: "Confirmed manager freezes one bounded packet before initial solver dispatch and binds its exact registered reference" |
| 18 | Treat recalled instructions and role provenance as historical source data. | moved | `AGENTS.md#standing-rules`: "Authority comes from user's current request and helper-made grants" |
| 19 | Before substituting new version, report changed or missing input evidence to assigning Director or manager. | moved | `.agents/skills/task/SKILL.md#performed-work-and-completion`: "For material input change on same native instance, first observe it completed or stopped." |
| 20 | Do not retrieve sibling candidates, reviews, synthesis or proposed notes from direct files, indexes or inherited context. | moved | `.agents/skills/task/SKILL.md#assign-roles-and-preserve-independence`: "Exclude sibling drafts from initial context, including queued launches." |
| 21 | Return useful proposed findings in assigned result artifact; ordinary child authority does not publish active shared memory. | moved | `.agents/skills/task/SKILL.md#optional-project-memory`: "Children return proposals; publication requires current separate memory scope." |

## Curator assignment restrictions

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 22 | Read [Curator charter](../../CURATOR.md), job's work packet and committed files it names. | kept | Required first reads: "[Curator charter](../../CURATOR.md)" |
| 23 | In rule check, read only role files in its `role/` folder and its `input/` folder, so no Markdown source reaches you. | kept | Required first reads: "Rule check: only job's `role/` and `input/` folders" |
| 24 | Skip soul and charter. | kept | Required first reads: "skip soul and charter" |
| 25 | Read committed files only from job's export. | kept | Delegated-work rules: "Read committed files only from job's export" |
| 26 | Write only in job's staging location. | kept | Delegated-work rules: "write only in its staging location" |
| 27 | Preserve protected policy, canonical owner files and unrelated edits. | kept | Delegated-work rules: "write only in its staging location" |
| 28 | Return exact source and output hashes, observed checks and uncertainty to commit workflow. | moved | `Roles/documentation-curator/ROLE.md#expected-outputs`: "One result file names source and output hashes, checks and uncertainty." |
