# Phase 2: the new startup files are in place

10 December 2026. Committed on `main` as `4de36d68b6`; nothing was pushed.

`SOUL.md` and `AGENTS.md` are now the short versions you approved. Together they go from 6,438 tokens to 1,127, so every session starts with about a sixth of the old text.

## Files and sizes

Sizes are tokens, counted the way Codex counts them (`o200k_base`).

| File | Before | Now | Ceiling | What changed |
| --- | ---: | ---: | ---: | --- |
| `SOUL.md` | 4,729 | 578 | 600 | What you expect, how to communicate, and that new ideas are wanted |
| `AGENTS.md` | 1,709 | 549 | 550 | What to read first, six standing rules, which workflow serves which need |
| `Policies/agent-markdown.md` | 719 | 1,022 | none | Gains the five-question test for every sentence and the rule account |
| `ROLE.md` | 2,761 | 2,902 | 650, in Phase 3 | Receives the delegation duties from `SOUL.md` |
| `SPECS.md` | 3,364 | 3,377 | 700, in Phase 3 | One sentence: the physics policies are for scientific work only |
| `task` skill | 2,983 | 3,019 | none | Receives two rules from `AGENTS.md` |
| Research policy, goal policy, `CURATOR.md` | 3,414 | 3,414 | none | Links only |

All 65 measured guidance files together went from 84,795 tokens to 79,977.

## Rules

| File | Rules before | Kept | Moved | Dropped |
| --- | ---: | ---: | ---: | ---: |
| `SOUL.md` | 369 | 108 | 36 | 225 |
| `AGENTS.md` | 90 | 33 | 51 | 6 |
| `Policies/agent-markdown.md` | 42 | 42 | 0 | 0 |

What was dropped is mostly advice that a current model follows anyway, the fixed report formats and the six verification levels. Each dropped rule has its reason in the [rule accounts](../rule-accounts/).

## Checks

- **Approval.** Both files are byte for byte the ones you approved ([record](APPROVAL.md)).
- **Understanding.** Fresh sessions answered 31 questions from the new files. Claude Code matched the key on all 31, Codex on 28; the other three each left out one point that the files do state ([details](COMPARISON.md)).
- **Project records.** The memory, ontology, Task, role and collaboration checks all report ready or valid on the committed state. The links, the learning check and the size limits pass.
- **Tests.** Thirteen test suites ran on the commit. Nothing that passed before fails now, and three tests that failed before pass.
- **Plain-English pages.** The nine pages of the changed files under `HUMAN/` are new. An agent that had not seen the sources listed every rule that the eight policy and guidance pages state, and the lists were compared with the sources rule by rule: no rule is missing and none was added. In four sentences a helper saw a possible shift of meaning; I judged that none changes its rule, and the pages had the same sentences before. All 62 pages are current.

## Not verified, or open

- Codex offered no idea of its own in the research test, although the new `SOUL.md` asks for one. Claude Code did.
- The commit's knowledge review replaced two memory notes that the new files made out of date.
- The renewal of the standing permission to publish accepted articles is still waiting for your word, as it was before this work. Until then no paper goes out through that route.
