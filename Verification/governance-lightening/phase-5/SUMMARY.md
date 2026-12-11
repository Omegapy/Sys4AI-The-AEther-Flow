# Phase 5: the role files say only what is special to each role

10 December 2026. Committed on `main` as `740210f1fb`; nothing was pushed.

Eleven roles went from 15,030 tokens to 5,610. Each now says what it is for, what it returns and where it stops. What every role shares is in `SOUL.md`, `AGENTS.md` or a policy, and the role links to it.

## Roles and sizes

Sizes are tokens, counted the way Codex counts them (`o200k_base`); the last column counts words. 150 to 250 words was the target for a `ROLE.md`, and it isn't a pass mark.

| Role | `ROLE.md` before | `ROLE.md` now | `AGENTS.md` before | `AGENTS.md` now | Words in `ROLE.md` |
| --- | ---: | ---: | ---: | ---: | ---: |
| `documentation-curator` | 1,371 | 414 | 449 | 177 | 294 |
| `goal-manager` | 431 | 310 | 276 | 222 | 218 |
| `improvement-maintenance` | 1,111 | 279 | 410 | 111 | 193 |
| `knowledge-curator` | 1,306 | 434 | 506 | 116 | 307 |
| `physics-delivery-engineer` | 1,296 | 430 | 248 | 141 | 285 |
| `physics-mathematics-philosophy-researcher` | 1,103 | 368 | 248 | 141 | 230 |
| `physics-mathematics-researcher` | 1,093 | 367 | 248 | 141 | 228 |
| `physics-philosophy-researcher` | 1,089 | 375 | 248 | 141 | 230 |
| `physics-researcher` | 1,095 | 363 | 248 | 141 | 227 |
| `project-sub-agent` | 1,042 | 338 | 546 | 111 | 248 |
| `recommendations-formulator` | 444 | 337 | 222 | 153 | 252 |

Four roles are a little over 250 words. Cutting further would have dropped something that only that role needs. The twelfth role, `task-manager`, is rewritten in Phase 6 together with the Task skills.

A physics researcher now reads about 4,860 tokens before an assignment. Before this work it was about 18,975.

## What else changed

- **New ideas.** The four researcher roles list "ideas beyond brief, each labeled by status" among what they return.
- **Recommendations.** `recommendations-formulator` compares at least one unconventional route with the safe one and says why it was or wasn't chosen.
- **A contradiction is gone.** `knowledge-curator` said in one place that it needs no skill and in another that it needs two. It now says once that it uses `memory` and `ontology`.

The role check still requires twelve headings in each `ROLE.md`, and seven phrases in each role's `AGENTS.md`. That is why ten of the eleven `AGENTS.md` files, all but `goal-manager`'s, still share four sentences.

## Rules

The 22 files held 863 rules: 397 kept, 375 moved and 91 dropped. Of the dropped ones, 72 were text for a general worker that three specialized roles carried, and 17 tell a capable agent what it does anyway. Each rule's outcome is in the [rule accounts](../rule-accounts/).

## Checks

- **Understanding.** Fresh sessions on both hosts answered eight questions from the new role files. After one correction all answers match the key. So do those of five more sessions that had only `SOUL.md` and one role's two files ([details](COMPARISON.md)).
- **Project records.** The role check finds twelve valid roles. The memory, ontology, Task and collaboration checks report ready or valid on the committed state. The links, the learning check and the size limits pass.
- **Tests.** Thirteen test suites ran on the commit. Nothing that passed before fails now.
- **Plain-English pages.** The 22 pages of these role files under `HUMAN/` are new, and all 62 pages are current.

## Not verified, or open

- The commit's knowledge review found nothing to change in the project memory or the ontology. Two ontology records say that publishing stays with the Director or a confirmed Task manager. The role files they cite no longer say so, but the `memory` and `ontology` skills still do, so the records are true.
- The review suggests one change, which is for the user to decide: the writing policy (`Policies/agent-markdown.md`) asks for a test with fresh sessions when a startup file or a policy changes, and role files could be added to that list.
