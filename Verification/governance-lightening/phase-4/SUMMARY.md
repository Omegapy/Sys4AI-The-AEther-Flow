# Phase 4: the research policy, the workflow guide and the writing skill

10 December 2026. Committed on `main` as `e64894487c`; nothing was pushed.

The research policy now holds the science and leaves the procedure to the skills. It also says, in its own short section, that anyone may propose a new idea at any time, what a proposal has to say, and that a proposal changes nothing until it is adopted.

## Files and sizes

Sizes are tokens, counted the way Codex counts them (`o200k_base`). None of these files has a ceiling. "Before" is the state before this work began.

| File | Before | Now | What changed |
| --- | ---: | ---: | --- |
| `Policies/physics-research.md` | 2,153 | 1,451 | Keeps both science sections whole; gains the lane for new ideas; links to the skills for roles, Tasks, the board and memory |
| `Policies/physics-publication.md` | 1,848 | 1,597 | States the reading order for manuscripts once |
| `docs/physics-workflow.md` | 1,702 | 1,281 | What a research assignment is for, where it stops and what done means |
| `docs/physics-lean-typst-migration.md` | new | 609 | Holds the rules of one migration, which the research policy held before |
| `docs/initialization-history.md` | 429 | 439 | One sentence points to the runtime guide, where Phase 3 moved the text it speaks of |
| `communication` skill | 4,959 | 624 | Keeps its purpose and the rules for editing and conversation |
| its `patterns-and-self-audit.md` | new | 4,084 | Holds the 36 patterns and the 13-point check, word for word, for long and scientific writing |

## Rules

| File | Rules before | Kept | Moved | Dropped |
| --- | ---: | ---: | ---: | ---: |
| `Policies/physics-research.md` | 116 | 63 | 50 | 3 |
| `Policies/physics-publication.md` | 103 | 86 | 17 | 0 |
| `Policies/goal-pursuit.md` | 38 | 38 | 0 | 0 |
| `docs/physics-workflow.md` | 77 | 52 | 24 | 1 |
| `communication` skill | 345 | 53 | 281 | 11 |

No rule about scientific scope, the strength of claims, evidence or publication was dropped. The eleven dropped from the `communication` skill describe how to go about an editing job, which a capable agent does unasked. The other four say nothing an agent could act on, or only that it should run the checks its plan names. Each rule's outcome is in the [rule accounts](../rule-accounts/).

## Checks

- **Understanding.** Fresh sessions on both hosts answered ten questions. After one line of the guide was made clearer, all answers match the key ([details](COMPARISON.md)).
- **New ideas.** On the fixed research prompt, which does not ask for ideas, Claude Code and Codex each offered one of their own and said what kind it is. Codex did so only after the policy's section on new ideas linked to the rule in `SOUL.md`.
- **Longer writing.** Two fresh sessions still read the patterns and the self-check before they wrote.
- **Project records.** The memory, ontology, Task, role and collaboration checks all report ready or valid on the committed state. The links, the learning check and the size limits pass.
- **Tests.** Thirteen test suites ran on the commit. Nothing that passed before fails now.
- **Manuscripts.** The check of the nine papers finds all nine, each with its current PDF, as before.
- **Plain-English pages.** The three pages of the changed files under `HUMAN/` are new. An agent that had not seen the sources listed every rule that the pages of the two policies state, and I compared the lists with the sources rule by rule: no rule is missing and none was added. All 62 pages are current.

## Not verified, or open

- The commit's knowledge review found nothing to change in the project memory or the ontology. It did find a wrong number in my log: 61 ontology records were renewed, not 73. The log now says so.
- A stricter check, one study at a time, can't run on this Mac now. It needs the system version that the papers were built on, and the Mac has been updated since. This was so before this work.
