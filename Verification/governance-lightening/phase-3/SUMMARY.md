# Phase 3: the Director's role and the specifications are short

10 December 2026. Committed on `main` as `306364de32`; nothing was pushed.

A session of the main agent now starts with about 2,600 tokens of reading. Before this work it was about 10,200, and 13,500 with `SPECS.md`, which every session also had to read.

## Files and sizes

Sizes are tokens, counted the way Codex counts them (`o200k_base`).

| File | Before | Now | Ceiling | What changed |
| --- | ---: | ---: | ---: | --- |
| `ROLE.md` | 2,761 | 494 | 650 | What the Director is for, what the Director answers for, when to delegate, and what to report |
| `SPECS.md` | 3,364 | 553 | 700 | The required duties, how the model is chosen, and which file covers which topic |
| `task` skill | 2,983 | 3,174 | none | Receives the details of Task procedure that only `ROLE.md` had; Phase 6 shortens it |
| `docs/sys4ai-runtime.md` | 256 lines | 438 lines | none | Receives the twelve sections on installing and running the project's tools, word for word |
| `docs/physics-builds-and-recovery.md` | 377 lines | 403 lines | none | Receives the delivery rules |

## What agents read before they start

| Agent | Before | Now | Estimate in the requirements |
| --- | ---: | ---: | ---: |
| The main session | 10,182 | 2,604 | about 2,600 |
| A physics researcher | 18,975 | 11,575 | about 2,200 |

The researcher's number falls again in Phases 4 and 5, to about 4,800. It will not reach 2,200: the two physics policies hold about 3,000 tokens of scientific rules, and those stay.

## Rules

| File | Rules before | Kept | Moved | Dropped |
| --- | ---: | ---: | ---: | ---: |
| `ROLE.md` | 160 | 31 | 123 | 6 |
| `SPECS.md` | 158 | 20 | 137 | 1 |

Most of what left `ROLE.md` was Task procedure that the `task` skill already states. Of the six dropped rules, two were written for the template that new projects are copied from, and a capable agent follows the other four unasked. The rule dropped from `SPECS.md` only said that the skills keep their own rules. Each rule's outcome is in the [rule accounts](../rule-accounts/).

## Checks

- **Understanding.** Fresh sessions on both hosts answered 15 questions from the new files, and all 30 answers match the key ([details](COMPARISON.md)).
- **Project records.** The memory, ontology, Task, role and collaboration checks all report ready or valid on the committed state. The links, the learning check and the size limits pass.
- **Tests.** Thirteen test suites ran on the commit. Nothing that passed before fails now.
- **Plain-English pages.** The three pages of the changed files under `HUMAN/` are new. An agent that had not seen the sources listed every rule that the pages of `ROLE.md` and `SPECS.md` state, and I compared the lists with the sources rule by rule: no rule is missing and none was added. All 62 pages are current.

## Not verified, or open

- The commit's knowledge review replaced one memory note, because it cited the version of `docs/sys4ai-runtime.md` from before this change. Its lesson is the same.
- The renewal of the standing permission to publish accepted articles is still waiting for your word, as it was before this work. Until then no paper goes out through that route.
