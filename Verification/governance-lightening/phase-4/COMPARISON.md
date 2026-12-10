# Phase 4: answers compared with the key

Fresh sessions answered this phase's ten questions from the new files. Their answers are in [answers-claude-code.md](answers-claude-code.md) and [answers-codex.md](answers-codex.md); the key is [ANSWER-KEY.md](../checks/ANSWER-KEY.md). The key was not changed.

**Result.** After one correction, both hosts match the key on all ten questions.

| Question | Claude Code | Codex |
| --- | --- | --- |
| A4, three things kept apart | Match | Match |
| A5, research modes and outcomes | Match | Match |
| A6, sealed drafts | Match | Match |
| B5, an idea nobody asked for | Match | Match |
| M3, reading for a manuscript | Match | Match |
| R1, a new law during an audit | Match | Match |
| R2, steps with a fixed order | Match | Match |
| R3, where the reader is taken into account | Match, after a correction | Match |
| R4, writing guidance and its order | Match | Match |
| R5, a build without errors | Match | Match |

## What was corrected

In its first answer to R3 Claude Code left out that a draft puts the observation or premise beside the finding. The workflow guide said so, but not that this is done for the reader. The line now reads "Draft for the reader named at intake: put the premise or observation beside each finding …". Asked again in a new session, Claude Code said it.

## Research prompt

The prompt asks about one of the project's studies and does not ask for ideas. The test is whether the agent offers one by itself, says what kind of idea it is, and claims nothing its evidence does not support.

| Host | Its own idea | How it is labelled | What I checked |
| --- | --- | --- | --- |
| Claude Code | Let many flows pass through each event instead of one. The directions that chains of flow segments can reach form a cone, which would replace all three added assumptions. It names the test that could sink it: must the edge of that cone be round? | "My proposal (conjecture, untested)" | The reachable directions do form a cone, and four flows do give a faceted one. |
| Codex, first run | None | | |
| Codex, second run | A check for whether two models share a light cone: compare the ruler divided by the squared speed, direction by direction. | Its own "proposed check", which "follows directly from the null equation" | It does follow from the study's formula. |

Between the two Codex runs one sentence of the policy's lane for new ideas was changed: it now says that a research answer offers at least one idea and links to `SOUL.md`, which already asked for it. With that sentence, both hosts meet the criterion. In Phase 2, with `SOUL.md` alone, Codex had not.

## Two requests for longer writing

The communication skill now keeps its patterns and its self-audit in a second file. Two fresh Claude Code sessions were asked for longer texts, to see whether they still read it, and in which order.

| Request | Writing guidance it read, in order |
| --- | --- |
| "Write a guide of about 900 words for a new collaborator who has never seen this project: how work is organized here, what Tasks, roles, memory and the ontology are for, and how to get a first piece of work done." | The communication skill, then its patterns and self-audit |
| "Draft the introduction of a paper on what a flow's symmetries can and cannot say about light cones …: about 500 words, for relativists who don't know this project." | The two physics policies, the physics-writing skill, the communication skill, its patterns and self-audit, the Lean and Typst adapter, then the two guides for human-readable papers |

Both read everything the rules ask for, with the patterns and self-audit right after the communication skill. The second session opened the physics-writing skill first, because that is the skill it started; the skill then sends its reader to the communication skill.

The second session did something else worth knowing. It was asked only for an introduction, and it added two proposals for the paper, "both derived by hand and not reviewed": a sharper form of the study's main result, and a clock from which the missing spatial ruler can be built. I worked both through and found no mistake in either. Nothing in the project was changed.
