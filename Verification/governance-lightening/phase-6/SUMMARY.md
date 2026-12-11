# Phase 6: short skill files, and each Task rule in one place

10 December 2026. Committed on `main` as `4aef11f011`; nothing was pushed.

The entry file of a skill now says when to use the skill, which command to run, what the script checks, what is left to the agent's judgment, and where to read more. The thirteen files that changed went from 16,474 tokens to 9,491. A rule about Tasks often stood in several files; it now stands in one, and the others link to it.

## Skill files and sizes

Sizes are tokens, counted the way Codex counts them (`o200k_base`); "Before" is the size when this work started. The last column counts words. 400 words was the target for an entry file, and it isn't a pass mark.

| Skill | Before | Now | Words now |
| --- | ---: | ---: | ---: |
| `agent-task` | 1,491 | 706 | 446 |
| `collaborate` | 579 | 441 | 299 |
| `curate` | 1,065 | 300 | 188 |
| `manage-subagent-roles` | 2,065 | 914 | 576 |
| `memory` | 668 | 480 | 275 |
| `ontology` | 802 | 552 | 342 |
| `project-commit` | 1,004 | 994 | 646 |
| `project-commit-push` | 401 | 338 | 214 |
| `pursue-goal` | 496 | 479 | 283 |
| `task` | 2,983 | 2,446 | 1,703 |
| `to-implementation-plan` | 1,470 | 650 | 430 |
| `to-trd` | 2,976 | 882 | 566 |
| `what-did-you-learn` | 474 | 309 | 200 |

Phase 4 already shortened `communication` to 460 words; its target was under 500. `project-commit` loses only two needless phrases, because another session has unfinished work in that skill. The `task` skill stays long on purpose: it is now the only place that says how a Task's team works, reviews and stops. It had grown to 3,174 tokens in Phase 3, when it received rules from `ROLE.md`.

## Other files

| File | Before | Now | What changed |
| --- | ---: | ---: | --- |
| Task system contract | 6,810 | 3,132 | Keeps commands and data fields word for word; loses what the helper does by itself |
| Task orchestration contract | 5,596 | 3,334 | The same |
| `task-capacity-exceptions.md` | new | 2,434 | Holds the larger size limits of five old Tasks, word for word |
| Three short Task references | 1,272 | 642 | Keep only their own steps |
| `task-manager` role, both files | 2,307 | 660 | Links to the Task skill instead of repeating it |
| `curate` commands reference | 229 | 968 | Receives the limits of the log reader from the `curate` skill |
| READMEs of `to-implementation-plan` and `init-new-project` | 6,795 | 6,310 | Lose seven passages that stood in another file too |
| `ROLE.md` | 494 | 485 | Links to two rules it repeated |

## Rules

The 23 files held 2,221 rules: 1,412 kept, 656 moved, 93 left to a script that already checks them, and 60 dropped. Most of the dropped ones describe what the Task helper does by itself. Each rule's outcome is in the [rule accounts](../rule-accounts/).

## Checks

- **Understanding.** Fresh sessions on both hosts answered 23 questions from the new files. After one correction all answers match the key, and so do those of one more session that read the final wording ([details](COMPARISON.md)).
- **Skills start when they should.** Twenty fresh sessions tried the ten skills, each with a request that should use it and one that only sounds like it. All behaved as they should.
- **One place per Task rule.** A script listed every two rules in the Task files that share at least half their words; I read all 84 pairs. What still reads alike is listed with its reason ([record](TASK-RULES.md)).
- **Project records.** The memory, ontology, Task, role and collaboration checks all report ready or valid on the committed state. The links, the learning check and the size limits pass.
- **Tests.** Thirteen test suites ran on the commit. Nothing that passed before fails now.
- **Repeated passages.** The report of sentences that stand in more than one file lists four, all in the role files. Each carries words that the role check looks for.
- **Plain-English pages.** The 18 pages of the changed files under `HUMAN/` are new, and all 62 pages are current. For `ROLE.md`, an agent that had not seen the source listed every rule that the page states, and I compared the list with the source: no rule is missing and none was added.

## Not verified, or open

- The commit's knowledge review replaced one memory note, about renewing the Task board's record when that skill changes. The note cited a file that every such renewal rewrites, so it looked out of date each time. Its lesson is the same.
- The review suggests one change, which is for the user to decide: a sentence in the `memory` skill's reference on evidence, asking authors to cite a source that ordinary work does not change.
- No Task has run under the new files yet. What is tested is that fresh sessions understand them and that the scripts still work.
