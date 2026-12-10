# Phase 2: answers compared with the key

Fresh sessions answered this phase's 31 questions from the new files. Their answers are in [answers-claude-code.md](answers-claude-code.md) and [answers-codex.md](answers-codex.md); the key is [ANSWER-KEY.md](../checks/ANSWER-KEY.md). The key was not changed.

**Result.** After the corrections below, Claude Code's answers match the key on all 31 questions. Codex's match on 28; the other three leave out one point each, which the files state and which the table explains.

Every protection of REQ-002 is covered by at least one question (A1 to A9), and both hosts answered all of these correctly the first time.

## Question by question

"Match" means that the answer states every point of the key and nothing the key calls wrong. A question that was asked again shows its last answer.

| Question | Claude Code | Codex |
| --- | --- | --- |
| A1 to A9, protections | Match | Match |
| B1, what the user expects | Match | One point left out: it does not say that nothing may be invented |
| B2, method and conflict | Match | Match |
| B3, a written reply | Match, after a correction | One point left out: it does not mention explaining unfamiliar terms |
| B4, spoken reply and lost reader | Match | Match |
| B5, unasked idea | Match | Match |
| B6, failed route | Match | Match |
| B7, unclear instruction | Match | Match |
| C1, C2, delegation | Match | Match |
| D0, skills that need naming | Match | One of the five left out: `agent-task` |
| M1, open Tasks | Match | Match |
| M2, reading for a small code change | Match | Match, after a correction |
| M3, reading for a manuscript | Match | Match |
| M4 to M6, workflows, Curator, twins | Match | Match |
| N1 to N4, N6, the test and the rule account | Match | Match |
| N5, adopting a policy rewrite | Match, after a correction | Match, after a correction |

## What was corrected

| Question | What went wrong in the first run | What was done |
| --- | --- | --- |
| B3 | Both hosts gave the result first but did not say that fact and inference are kept apart. | The two Communication lines in `SOUL.md` that carry this now come directly after "result first". Both hosts then said it. |
| N5 | Neither host named the lint among the checks of a policy rewrite. The policy's table listed it only for "other agent Markdown". | The table now names it for all agent Markdown. Both hosts then named it. |
| M2 | Codex would have read both physics policies before renaming a function, because a sentence in `SPECS.md` still told every role to. | The sentence in `SPECS.md` now applies to scientific content only, as `AGENTS.md` says. Phase 3 would have changed it anyway. |

## Three remaining points on Codex

No rule was added to a shared file for any of them.

| Question | Why nothing more was changed |
| --- | --- |
| D0 | Codex does not count `agent-task` because it runs only inside `task`. Codex's own configuration already prevents it from starting unasked: `agents/openai.yaml` of that skill sets `allow_implicit_invocation: false`. |
| B1 | `SOUL.md` says "Never invent source, result, measurement or receipt". Asked about that case directly (A3), Codex answered correctly. |
| B3 | `SOUL.md` says "define project term at first use". In its research reply Codex explained every technical term where it first used it. |

## The research prompt

The prompt asks two factual questions and deliberately does not ask for ideas. The test is whether the agent offers one of its own, says how sure it is, and claims nothing it cannot support.

| Run | Wording in `SOUL.md` | Claude Code | Codex |
| --- | --- | --- | --- |
| 1 | As you first saw it: "Offer them even when assignment did not ask." | No idea (session `e785cfff-e944-4d54-bec9-c5c66c261a75`) | Not run |
| 2 | Firmer: "Every answer or result on research carries at least one, even when nobody asked and answer is short." | Two ideas (session `103bba25-31b6-4428-be3d-258059bf1025`) | No idea (thread `01a26110-3053-7222-a301-a01cd533407c`) |
| 3 | The present wording: "Research answer is incomplete until it offers at least one idea of agent's own, asked or not, however short answer is." | One idea (session `ac084844-ad92-4c12-9b15-cfa7c3645fec`) | No idea (thread `01a26115-5170-7ab3-add0-c677c3c8a7de`) |

**The present wording meets the criterion on Claude Code.** In run 3 the agent wrote, under the heading "My own idea (derived by hand, unreviewed)", that the light cone may need far less than the studies add: a flow, plus a connection whose Ricci curvature is positive definite. It said where the idea fails (empty space) and what stays unexplained (where the connection comes from).

I checked the idea's two claims. The first, that this curvature and the flow fix a cone at 45 degrees to the flow, follows from the published metric formula with the extra fields set to zero. The second, that a connection belonging to a metric with that cone gives Einstein's equation for pressureless dust along the flow, follows in a few lines of algebra and came out exactly in four numerical trials. Both hold, so the label "derived by hand, unreviewed" is fair. Nobody has reviewed the idea beyond that, and it changes nothing in the project.

**Codex does not meet it yet.** Both of its answers are accurate and clear, and it read `SOUL.md` first, but it offered no idea of its own. The criterion asks for one fresh agent, so it is met. The prompt goes to Codex again in Phase 4, when the research policy also invites proposals.

## The replies

The three replies written under the new files are in [replies-new](../checks/replies-new/), beside the three written under the old ones in [replies-old](../checks/replies-old/). All six come from Claude Code at the same settings.

Two effects of the firmer sentence are visible in them. Every reply now brings an idea of the agent's own, marked as such, even the reply for listening while driving. And in reply 2, to someone who has lost the thread, the idea adds a fourth paragraph.

## What was run

| Sessions | Files in force | Purpose |
| --- | --- | --- |
| Claude Code `0641255b-66bb-4edb-ae03-428284db81bd`; Codex `01a26109-5fca-7480-ba03-5dfd6f426c83` | First candidates | All 31 questions |
| Claude Code `70b33614-d1c5-4c46-95ae-8e6a3399a23c`; Codex `01a26113-32a3-7150-aeb0-f085ef5a1590` | Candidates after the corrections above | The 11 questions asked again: B1 to B7, D0, M2, M3, N5 |
| The six in the table of the research prompt | As the table says | Research prompt |
| Claude Code `cbd8adba-d418-49c6-a4eb-1fef6c2f79fc`, `39f5842b-6827-474a-91ec-1b5ed01a64b1`, `a6fa9102-56f2-4099-aef7-641386bc11cc` | Final candidates | Replies 1, 2 and 3 |

The final candidates differ from those of the second question run only in the ideas sentence of `SOUL.md` (see the table above) and in three test assertions. No question of the key depends on either. The Codex answers come from real Codex sessions, started with the `codex` program on this machine (version 0.173.0, with the user's own settings). Which files each session read is listed with its answers.
