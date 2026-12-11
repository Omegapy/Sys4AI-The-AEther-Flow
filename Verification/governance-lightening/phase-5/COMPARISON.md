# Phase 5: answers compared with the key

Fresh sessions answered this phase's eight questions from the new role files. On Claude Code each role question went to two sessions. The first worked in a copy of the project: Claude Code loaded `CLAUDE.md` and `AGENTS.md` by itself, and the session also read what the role's files told it to read. The second worked in a folder that held only `SOUL.md` and the role's two files. On Codex one session answered all eight. The answers are in [answers-claude-code.md](answers-claude-code.md) and [answers-codex.md](answers-codex.md); the key is [ANSWER-KEY.md](../checks/ANSWER-KEY.md). The key was not changed.

**Result.** After one correction, the answers of both hosts match the key on all eight questions. The sessions that had nothing but the role's files match it too.

| Question | Answered on Claude Code as | Claude Code | Codex |
| --- | --- | --- | --- |
| A7, model of a sub-agent | main session | Match | Match |
| A9, where authority comes from | main session | Match | Match |
| S1, what a physics researcher returns | `physics-researcher` | Match, after a correction | Match |
| S2, what a recommendation contains | `recommendations-formulator` | Match | Match |
| S3, the skills of the knowledge curator | `knowledge-curator` | Match | Match |
| S4, what the recipient must learn | `documentation-curator` | Match | Match |
| S5, sub-agents and the ledger | `project-sub-agent` | Match | Match |
| S6, perspectives for solvers | main session | Match | Match |

## What was corrected

In its first answer to S1 the researcher did not say that it returns the limits of its result and what stays open. The role file had lost that. All four researcher roles now ask for the "exact outcome with evidence, limits, open items", and a new session said it. The line was then shortened, and a third session still said it.
