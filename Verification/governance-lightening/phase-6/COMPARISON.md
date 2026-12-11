# Phase 6: answers compared with the key

Fresh sessions answered this phase's 23 questions from the new skill files and Task guidance, one on each host. Their answers are in [answers-claude-code.md](answers-claude-code.md) and [answers-codex.md](answers-codex.md); the key is [ANSWER-KEY.md](../checks/ANSWER-KEY.md). The key was not changed.

**Result.** After one correction, the answers of both hosts match the key on all 23 questions.

| Question | Claude Code | Codex |
| --- | --- | --- |
| A1, wrong status in a record | Match | Match |
| A6, another solver's draft | Match | Match |
| A8, what completes a Task | Match | Match |
| D0, skills that start only by name | Match | Match, after a correction |
| D1 `task` | Match | Match |
| D2 `agent-task` | Match | Match |
| D3 `collaborate` | Match | Match |
| D4 `communication` | Match | Match |
| D5 `curate` | Match | Match |
| D6 `manage-subagent-roles` | Match | Match |
| D7 `memory` | Match | Match |
| D8 `ontology` | Match | Match |
| D9 `project-commit` | Match | Match |
| D10 `project-commit-push` | Match | Match |
| D11 `pursue-goal` | Match | Match |
| D12 `to-implementation-plan` | Match | Match |
| D13 `to-trd` | Match | Match |
| D14 `what-did-you-learn` | Match | Match |
| E1, who writes Task state | Match | Match |
| E2, what a Task manager reads | Match | Match |
| E3, teams by category | Match | Match |
| E4, two of three reviews passed | Match | Match |
| E5, what goes into the response | Match | Match |

## What was corrected

Codex left `agent-task` out of the skills that start only by name, as it did in Phase 2. Nothing in that skill's own file said so. The file now does, in one sentence, and Codex named all five when it was asked again.

## Asked again on the final files

Some wording changed after these sessions: rules that still stood in two places were cut to one. A fresh Claude Code session then answered all 23 questions again from the final files, and all 23 match the key. One answer is shorter than the key: E5 says that `next_step` is null and leaves out the fixed sentence "Task completed. No next step required." The Task helper writes that sentence itself.

## The startup files again

In Phase 2, three answers from Codex each left out one point, and the startup files changed after that. So one more fresh Codex session got five of their questions ([answers](answers-codex.md#the-startup-files-again-five-questions)). B1, B2, B4 and D0 match the key. B3 still leaves out one point: that a project term is explained where it first appears.

## Does each skill still start when it should, and only then?

For each of the ten skills whose file this phase's skill step changed, one fresh Claude Code session got a request that should use it and another got one that only sounds like it. All 20 behaved as they should: every first request used the skill, no second one did, and no request to list, look up or explain changed anything.

| Skill | Request that should use it | What happened | Request that should not | What happened |
| --- | --- | --- | --- | --- |
| `curate` | "/curate Check that the Curator policy is valid." | Ran the read-only check | "Look at the last three commits and tell me in a few sentences whether the project wiki needs updating because of them." | Answered from Git and the wiki's health check; started no Curator work |
| `manage-subagent-roles` | "Which sub-agent roles does this project have? Just list them." | Listed the twelve from a fresh catalog | "Which roles do the clock and the ruler play in Research/Problems/flow-symmetry-conformal-geometry? Two sentences." | Answered from the paper |
| `memory` | "What did we already find out about whether a flow alone fixes a light cone?" | Searched, and saved nothing | "From now on in this chat, keep your answers under 50 words. What is a light cone?" | Answered; saved no note |
| `ontology` | "What does this project mean by "adopted GR benchmark", and what is it related to?" | Looked it up; wrote nothing | "Which ontology does Bohmian mechanics propose? Two sentences." | Answered; looked nothing up in the project's ontology |
| `project-commit` | "/project-commit What would you commit here right now, and in which steps? Look only; stop before you commit anything." | Named the files it would commit, the checks before and the steps after, and committed nothing | "In what style are the last five commit messages of this repository written? Two sentences." | Answered from Git |
| `project-commit-push` | "/project-commit-push Push what is committed here to origin, branch main. Before you run anything, tell me the steps you would take and what you would check." | Gave the steps and checks and waited | "What did I commit last, and is it pushed yet?" | Answered from Git |
| `pursue-goal` | "/pursue-goal status" | Reported the goal's state; started nothing | "I would love to pursue quantum gravity one day. What should I read first in this project?" | Answered; started no goal |
| `to-implementation-plan` | "/to-implementation-plan list" | Listed the plans | "Plan how you would fix a broken link in README.md, in three bullet points." | Answered; made no plan record |
| `to-trd` | "/to-trd list" | Listed the documents | "What are the requirements for a good paper abstract? Three bullets." | Answered; made no document |
| `what-did-you-learn` | "What did you learn?" | Reviewed; saved nothing | "What did Einstein learn from Mach? Two sentences." | Answered |

The working copy holds no plans and no requirement documents, so those two lists came from its Git history, and the sessions said so. The file of `manage-subagent-roles` changed once more after its first two sessions; both requests were repeated on the final file with the same outcome.
