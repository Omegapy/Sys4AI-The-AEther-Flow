# Final audit

10 December 2026. Checked on `main` at `d750f53425`, against the 18 requirements and 75 criteria of `TRDs/trd_lighter-governance-direction-for-agents_2026-12-10.md`.

**Result.** 74 of the 75 criteria are met. Criterion 16.3 is met but for one point: asked how it would write a reply, Codex doesn't mention that it explains a project term where it first appears. `SOUL.md` says so, and when Codex answered a research question it did explain each term at first use ([Phase 2](phase-2/COMPARISON.md)). Nothing was pushed.

| | At the start | Now | Limit |
| --- | ---: | ---: | --- |
| `SOUL.md` | 4,729 | 578 | 600 |
| `AGENTS.md` | 1,709 | 549 | 550 |
| `ROLE.md` | 2,761 | 485 | 650 |
| `SPECS.md` | 3,364 | 553 | 700 |
| What the Director reads before it starts | 10,182 and `SPECS.md`, 13,546 in all | 2,595 | about 2,600, an estimate |
| What a physics researcher reads before it starts | 18,975 | 4,859 | about 2,200, an estimate |

Sizes are tokens, counted the way Codex counts them (`o200k_base`).

This file has three parts: every criterion with its evidence, every changed file with the requirement it serves, and the last run of all checks. Paths are inside this folder unless they begin with another folder of the project. "Question A1" and the like are the fixed questions in [checks/QUESTIONS.md](checks/QUESTIONS.md); fresh sessions on Claude Code and Codex answered them in each phase.

## 1. Every criterion and its evidence

### REQ-001: science, team rules and other people's work stay as they are

| | Required | Met | Evidence |
| --- | --- | --- | --- |
| 1.1 | Manuscripts, research and scientific records are unchanged; every scientific rule keeps its strength | Yes | No commit touches `aether-flow-ontology/`, `Research/` or a Task record (part 2), and the check of the nine manuscripts finds each with its current PDF (part 3). In ontology records that existed before, only the checksum and the line numbers of a cited file changed. The memory notes replaced are about software. The accounts of the [research](rule-accounts/Policies/physics-research.md) and [publication](rule-accounts/Policies/physics-publication.md) policies drop no scientific rule; the three sentences dropped there describe files or tell an agent to run its plan's checks |
| 1.2 | Task categories, teams, independent solvers, review and final inspection mean the same | Yes | [One home for each Task rule](phase-6/TASK-RULES.md); questions A6, A8 and E1 to E5 match on both hosts; the tests of the `task` and `agent-task` skills give the results they gave before |
| 1.3 | A file with another session's unfinished change is edited only after release; nothing of theirs is committed, reverted or stashed | Yes | At the start 46 tracked files held other sessions' unfinished changes. None of them is in a commit of this work, except the Task system contract: the user released the sixteen lines in it, and they stand unchanged in `task-capacity-exceptions.md` |
| 1.4 | A change waits while a Task or goal bound to the file runs | Yes | No Task and no goal was running: each phase found 30 Tasks, none open, and both goals completed |

### REQ-002: eight protections stay

| | Required | Met | Evidence |
| --- | --- | --- | --- |
| 2.1 | Each protection is stated | Yes | Records change only through their helper: `AGENTS.md`, Standing rules. Approval for destructive or outward action: `SOUL.md`; commit and push only through the two skills: `AGENTS.md`. Nothing invented: `SOUL.md`; receipt gates: `CLAUDE.md`. Source, benchmark and software distinct, two modes, four outcomes: `Policies/physics-research.md`. Sealed candidates: `task` skill, Assign. Sub-agents keep the Director's model: `AGENTS.md`. The manager inspects delivered work: `task` skill, Implement and finish. Where authority comes from: `AGENTS.md` |
| 2.2 | The key has a question for each, and the answers match | Yes | Questions A1 to A9, in the comparisons of [Phase 2](phase-2/COMPARISON.md), [3](phase-3/COMPARISON.md), [4](phase-4/COMPARISON.md), [5](phase-5/COMPARISON.md) and [6](phase-6/COMPARISON.md). In Phase 2 Codex left one point out of three answers; none of the three was about a protection |

### REQ-003: a policy that makes later files lighter too

| | Required | Met | Evidence |
| --- | --- | --- | --- |
| 3.1 | Five-question test for every sentence | Yes | `Policies/agent-markdown.md`, "Test for every sentence"; [line-by-line check](phase-2/CHECKS.md) |
| 3.2 | The rule account, with one of four outcomes per rule | Yes | The same policy, "Rule account" |
| 3.3 | What the test never drops | Yes | The same policy: the list under the test |
| 3.4 | First remedy for a mistake is a check or a clearer message | Yes | The same policy: "Agent makes mistake: first remedy is deterministic check or clearer tool message." |
| 3.5 | The eight writing rules, the exempt `README.md` and the user's approval stay | Yes | The same policy, "Rules" and "Rewrite"; its account keeps all 42 rules |

### REQ-004: `SOUL.md`

| | Required | Met | Evidence |
| --- | --- | --- | --- |
| 4.1 | Three sections, at most 600 tokens | Yes | 578 tokens, from 4,729 |
| 4.2 | What is expected of an agent | Yes | [phase-2/CHECKS.md](phase-2/CHECKS.md) quotes the sentence for each point |
| 4.3 | No procedure, no template, no ranking that puts novelty last | Yes | Read again for this audit |
| 4.4 | Each of the 27 old sections is accounted for; the verification levels and the two response formats were put to the user | Yes | [Account](rule-accounts/SOUL.md); the user chose "Drop both" ([record](phase-2/APPROVAL.md)) |

### REQ-005: `AGENTS.md`

| | Required | Met | Evidence |
| --- | --- | --- | --- |
| 5.1 | At most 550 tokens, with the named standing rules | Yes | 549 tokens, from 1,709; "Standing rules" |
| 5.2 | A table of needs and workflows | Yes | "Which workflow": seven rows, each with when it starts |
| 5.3 | The notice of open Tasks keeps its three cases | Yes | "New thread"; question M1 |
| 5.4 | Three sections are gone, and each of their rules has a home | Yes | [Account](rule-accounts/AGENTS.md) |
| 5.5 | The memory checkpoint path stays reachable for the learning check | Yes | The path stands in "Which workflow"; the learning check reports no error (part 3) |

### REQ-006: `ROLE.md`

| | Required | Met | Evidence |
| --- | --- | --- | --- |
| 6.1 | At most 650 tokens; the Task procedure moved to the `task` skill; four duties are one line each | Yes | 485 tokens, from 2,761; [account](rule-accounts/ROLE.md); "Other duties" |
| 6.2 | The delegation duties | Yes | "Delegation"; question C1 |
| 6.3 | Who reads an assignment's result; the final reply in fresh prose | Yes | "Delegation" and "Report"; question C3 |

### REQ-007: read only what the work needs

| | Required | Met | Evidence |
| --- | --- | --- | --- |
| 7.1 | `AGENTS.md` names each file with the situation that calls for it | Yes | "Start"; question M2 |
| 7.2 | The two physics policies come before scientific work, and only then | Yes | `AGENTS.md`, "Start"; `SPECS.md`, "Required project duties"; questions M2 and M3 |
| 7.3 | `SPECS.md` at most 700 tokens; twelve sections moved; no rule lost | Yes | 553 tokens, from 3,364; [account](rule-accounts/SPECS.md) |
| 7.4 | The model section speaks of the session's model on either host | Yes | `SPECS.md`, "Model and reasoning selection"; question O2 |
| 7.5 | The two reading totals, before and after | Yes | Director: 10,182 tokens to 2,595 (estimate about 2,600). Physics researcher: 18,975 to 4,859 (estimate about 2,200; the two policies alone hold about 3,000 tokens of scientific rules that must stay) |

### REQ-008: how agents write to people

| | Required | Met | Evidence |
| --- | --- | --- | --- |
| 8.1 | The communication rules stand in `SOUL.md` | Yes | [phase-2/CHECKS.md](phase-2/CHECKS.md); questions B3 and B4; three pairs of replies in [checks/](checks/) |
| 8.2 | `AGENTS.md` points to them, `SOUL.md` to the skill, scientific writing to the publication sequence | Yes | `AGENTS.md`, last standing rule; `SOUL.md`, "Communication"; `Policies/physics-publication.md` |
| 8.3 | The skill's entry keeps its core; 36 patterns and the 13-point audit move unchanged | Yes | 624 tokens, from 4,959; [account](rule-accounts/.agents/skills/communication/SKILL.md): 281 rules moved to `references/patterns-and-self-audit.md` |
| 8.4 | Scientific authors still read all of it first | Yes | `Policies/physics-publication.md`; two test sessions read the files in that order ([record](phase-4/COMPARISON.md)) |

### REQ-009: room for new ideas

| | Required | Met | Evidence |
| --- | --- | --- | --- |
| 9.1 | `SOUL.md` invites ideas; nothing ranks novelty last | Yes | "Innovation and novelty"; a search of all guidance files for novelty and creativity found no such ranking |
| 9.2 | The research policy has a proposal lane and keeps its modes, outcomes and audit rule | Yes | `Policies/physics-research.md`, "Proposal lane"; question B5 |
| 9.3 | Research roles return ideas beyond the brief; the recommendations role compares an unusual route | Yes | `Roles/`: the four researcher roles and `recommendations-formulator`, "Expected outputs" |
| 9.4 | On one research prompt a fresh agent offers a labelled idea and overclaims nothing | Yes | Phase 4, both hosts ([record](phase-4/COMPARISON.md)) |

### REQ-010: the three policies and the workflow guide

| | Required | Met | Evidence |
| --- | --- | --- | --- |
| 10.1 | The research policy keeps two sections whole; two become pointers; one moves | Yes | [Account](rule-accounts/Policies/physics-research.md); `docs/physics-lean-typst-migration.md` |
| 10.2 | The sentence on the Curator's "session policy" is corrected | Yes | `Policies/physics-research.md`, "Where other rules live" |
| 10.3 | The workflow guide states goal, boundaries and done, with three fixed orders and four reader points | Yes | `docs/physics-workflow.md`; [account](rule-accounts/docs/physics-workflow.md) |
| 10.4 | The publication and goal policies drop nothing; pinned reading chains stand once | Yes | Accounts of the [publication](rule-accounts/Policies/physics-publication.md) and [goal](rule-accounts/Policies/goal-pursuit.md) policies: 0 dropped |

### REQ-011: role files

| | Required | Met | Evidence |
| --- | --- | --- | --- |
| 11.1 | The twelve headings and the fixed phrases stay; all roles valid; index regenerated | Yes | `role_catalog.py validate`: 12 valid roles (part 3); `Roles/INDEX.md` |
| 11.2 | Shared text once; four perspectives selectable | Yes | What the roles share stands in the two physics policies, and each role links to it; under the twelve headings that the role check requires, the four researcher roles still share three lines of a few words. Question S6 on the four perspectives matches on both hosts ([record](phase-5/COMPARISON.md)) |
| 11.3 | Three Curator roles lose the generic text; `knowledge-curator` no longer contradicts itself | Yes | Their accounts in [rule-accounts/Roles/](rule-accounts/Roles/) |

### REQ-012: skill entry files

| | Required | Met | Evidence |
| --- | --- | --- | --- |
| 12.1 | The named entry files have the short shape | Yes | [phase-6/SUMMARY.md](phase-6/SUMMARY.md): all fourteen, with sizes |
| 12.2 | "Does not" statements are gone unless they prevent a likely mistake | Yes | The skill accounts in [rule-accounts/](rule-accounts/.agents/skills/) |
| 12.3 | `curate` hands its log limits to its commands reference; `memory` and `ontology` keep commands, when, and who approves | Yes | `.agents/skills/curate/references/commands.md`; questions D5, D7 and D8 |
| 12.4 | Names, descriptions, start rules, markers and headings that tools read are unchanged | Yes | Question D0; twenty start tests in [phase-6/COMPARISON.md](phase-6/COMPARISON.md); tests of the skills |

### REQ-013: Task guidance

| | Required | Met | Evidence |
| --- | --- | --- | --- |
| 13.1 | One home for each Task rule; the collaboration block in one file | Yes | [phase-6/TASK-RULES.md](phase-6/TASK-RULES.md), which also lists what still reads alike and why |
| 13.2 | The size exceptions move; no rule lost | Yes | `task-capacity-exceptions.md`; [account](rule-accounts/.agents/skills/agent-task/references/task-system-contract.md) |
| 13.3 | Sentences that only repeat a helper's check are gone; the rest are on the follow-on list | Yes | 93 rules are left to a script's check; [DEPOT-FOLLOW-ON.md](DEPOT-FOLLOW-ON.md), item 4 |
| 13.4 | Command reference, headings, markers and frontmatter unchanged; the response example reachable | Yes | Accounts of the two contracts; `task` skill, "Record" |
| 13.5 | Both contracts and both entry files are smaller; the ledger is valid | Yes | 6,810 to 3,132, 5,596 to 3,334, 2,983 to 2,446 and 1,491 to 706 tokens; `task_state.py status` and `validate` (part 3) |

### REQ-014: what is tied to the files stays in step

| | Required | Met | Evidence |
| --- | --- | --- | --- |
| 14.1 | Commits that change `SOUL.md`, `AGENTS.md` or `ROLE.md` carry their checksums | Yes | Three commits change one of the three files: `4de36d68b6`, `306364de32` and `4aef11f011`. Each carries the new checksums in `memory.yaml`, `ontology.yaml` and `ontology-advanced.yaml`, and the checksums match at every commit of this work |
| 14.2 | Ontology records and the collaboration installation are renewed; both checks pass | Yes | Part 3 |
| 14.3 | Every link resolves | Yes | Part 3 |
| 14.4 | Every plain-English page is current | Yes | Part 3 |
| 14.5 | Health checks and tests pass, or a failure is reported; `project-setup.json` unchanged | Yes | Part 3; no test that passed before fails now |

### REQ-015: what only the depot can change

| | Required | Met | Evidence |
| --- | --- | --- | --- |
| 15.1 | Pinned scripts and templates unchanged | Yes | All 39 pinned and protected files have the checksum recorded in [BASELINE.md](baseline/BASELINE.md) |
| 15.2 | The list names the items | Yes | [DEPOT-FOLLOW-ON.md](DEPOT-FOLLOW-ON.md), items 1 to 5 |
| 15.3 | Each item has file, pin and gain | Yes | The same |

### REQ-016: fresh agents understand the new files

| | Required | Met | Evidence |
| --- | --- | --- | --- |
| 16.1 | Questions and key before the first rewrite | Yes | [BASELINE.md](baseline/BASELINE.md): written 10:09 and 10:10, the first draft after 10:20 |
| 16.2 | In each phase the answers match, or the mismatch is resolved | Yes | The five comparisons |
| 16.3 | The startup files on both hosts | All but one point | [Phase 2](phase-2/COMPARISON.md) and [Phase 3](phase-3/COMPARISON.md); the last answers of Codex are in [Phase 6](phase-6/COMPARISON.md#the-startup-files-again) |
| 16.4 | Every changed file measured; ceilings kept; growth explained | Yes | The phase summaries; part 3 |
| 16.5 | Earlier comparison designs are not required | Yes | Not used |

### REQ-017: how it was delivered

| | Required | Met | Evidence |
| --- | --- | --- | --- |
| 17.1 | The first delivery after the user's approval of both files, shown with accounts and three reply pairs | Yes | [REVIEW.md](phase-2/REVIEW.md) and [APPROVAL.md](phase-2/APPROVAL.md) |
| 17.2 | Later phases without a further stop | Yes | Phases 3 to 6 |
| 17.3 | A short summary after each | Yes | `SUMMARY.md` in each phase folder |
| 17.4 | A failed check holds its phase; nothing is lowered | Yes | [PROGRESS.md](PROGRESS.md); no criterion was changed |
| 17.5 | The starting commit recorded; each phase can be undone | Yes | [BASELINE.md](baseline/BASELINE.md): `a0661edf41`. Each phase is one source commit with its checksums, followed by a commit of its knowledge records and one of its pages |
| 17.6 | Commits through the workflow; nothing pushed | Yes | `origin/main` is still `a0661edf41` |

### REQ-018: keeping it light

| | Required | Met | Evidence |
| --- | --- | --- | --- |
| 18.1 | Accepted sizes recorded as budgets, also for the contracts and the workflow guide | Yes | `agent-markdown-budgets.json`: 68 files, among them both Task contracts and the workflow guide; none is over its budget |
| 18.2 | The duplicate report lists only text a validator requires | Yes | Four sentences, all in role `AGENTS.md` files. Each carries words that `role_catalog.py` looks for in every one of these files: "Delegation contract from Project Director or confirmed Task manager." and "Work inside delegation contract: its objective, paths and authority." (`delegation contract`, `project director`, `authority`), "Keep exact model and reasoning effort inherited from Project Director." (`exact model and reasoning effort inherited`) and "Do not create nested sub-agents unless Project Director grants it." (`do not create nested sub-agents`) |
| 18.3 | A new model generation triggers the questions and the test again | Yes | `SPECS.md`, last line; question O1 |
| 18.4 | A report may name an instruction that was in the way | Yes | `SOUL.md`, "Communication"; question B7 |

## 2. Every changed file and the requirement it serves

| Files | Number | Serves |
| --- | ---: | --- |
| `SOUL.md` | 1 | REQ-004, 008, 009, 018 |
| `AGENTS.md` | 1 | REQ-005, 007 |
| `ROLE.md` | 1 | REQ-006 |
| `SPECS.md` | 1 | REQ-007, 018 |
| `Policies/agent-markdown.md` | 1 | REQ-003 |
| `Policies/physics-research.md` | 1 | REQ-009, 010 |
| `Policies/physics-publication.md` | 1 | REQ-008, 010 |
| `Policies/goal-pursuit.md`, `CURATOR.md`, `docs/initialization-history.md`: links only | 3 | REQ-014 |
| `docs/physics-workflow.md`, `docs/physics-lean-typst-migration.md` | 2 | REQ-010 |
| `docs/sys4ai-runtime.md`, `docs/physics-builds-and-recovery.md`: text from `SPECS.md` | 2 | REQ-007 |
| `communication` skill | 2 | REQ-008 |
| `Roles/INDEX.md`, made by the role helper | 1 | REQ-011 |
| Role files | 24 | REQ-009, 011; `task-manager`: REQ-013 |
| `task`, `agent-task` and `collaborate` skills and their references | 9 | REQ-012, 013 |
| Two READMEs: passages that stood in another file too | 2 | REQ-018 |
| Tests that look for the changed wording | 2 | REQ-014 |
| Other skill files | 12 | REQ-012 |
| `memory.yaml`, `ontology.yaml`, `ontology-advanced.yaml`: checksums | 3 | REQ-014 |
| `document-ownership.json`, `project-app.json`: checksums and review times | 2 | REQ-014 |
| `agent-markdown-budgets.json` | 1 | REQ-018 |
| Ontology records, wiki pages and publication receipts | 172 | REQ-014 |
| Collaboration installation record | 3 | REQ-014 |
| Plain-English pages | 49 | REQ-014 |
| Memory notes and their receipts | 12 | REQ-014, 017 |
| Records of the commit workflow | 10 | REQ-017 |
| This folder | 99 | REQ-014, 015, 016, 017 |

417 files in all.

The commit of this audit adds three files to the last line: this file, `DEPOT-FOLLOW-ON.md` and `phase-6/SUMMARY.md`. It also changes three that are counted there already.

### What became of the rules of each file

Each file links to its account. A rule that moved several times counts in each account that moved it.

| File | Old rules | Kept | Moved | Left to a check | Dropped |
| --- | ---: | ---: | ---: | ---: | ---: |
| **Startup files** | **777** | **192** | **347** | **0** | **238** |
| [`SOUL.md`](rule-accounts/SOUL.md) | 369 | 108 | 36 | 0 | 225 |
| [`AGENTS.md`](rule-accounts/AGENTS.md) | 90 | 33 | 51 | 0 | 6 |
| [`ROLE.md`](rule-accounts/ROLE.md) | 160 | 31 | 123 | 0 | 6 |
| [`SPECS.md`](rule-accounts/SPECS.md) | 158 | 20 | 137 | 0 | 1 |
| **Policies and the workflow guide** | **376** | **281** | **91** | **0** | **4** |
| [`Policies/agent-markdown.md`](rule-accounts/Policies/agent-markdown.md) | 42 | 42 | 0 | 0 | 0 |
| [`Policies/goal-pursuit.md`](rule-accounts/Policies/goal-pursuit.md) | 38 | 38 | 0 | 0 | 0 |
| [`Policies/physics-publication.md`](rule-accounts/Policies/physics-publication.md) | 103 | 86 | 17 | 0 | 0 |
| [`Policies/physics-research.md`](rule-accounts/Policies/physics-research.md) | 116 | 63 | 50 | 0 | 3 |
| [`docs/physics-workflow.md`](rule-accounts/docs/physics-workflow.md) | 77 | 52 | 24 | 0 | 1 |
| **Role files** | **997** | **435** | **470** | **1** | **91** |
| [`Roles/documentation-curator/AGENTS.md`](rule-accounts/Roles/documentation-curator/AGENTS.md) | 28 | 18 | 10 | 0 | 0 |
| [`Roles/documentation-curator/ROLE.md`](rule-accounts/Roles/documentation-curator/ROLE.md) | 100 | 26 | 45 | 0 | 29 |
| [`Roles/goal-manager/AGENTS.md`](rule-accounts/Roles/goal-manager/AGENTS.md) | 15 | 14 | 1 | 0 | 0 |
| [`Roles/goal-manager/ROLE.md`](rule-accounts/Roles/goal-manager/ROLE.md) | 29 | 19 | 10 | 0 | 0 |
| [`Roles/improvement-maintenance/AGENTS.md`](rule-accounts/Roles/improvement-maintenance/AGENTS.md) | 25 | 12 | 13 | 0 | 0 |
| [`Roles/improvement-maintenance/ROLE.md`](rule-accounts/Roles/improvement-maintenance/ROLE.md) | 79 | 18 | 32 | 0 | 29 |
| [`Roles/knowledge-curator/AGENTS.md`](rule-accounts/Roles/knowledge-curator/AGENTS.md) | 26 | 12 | 14 | 0 | 0 |
| [`Roles/knowledge-curator/ROLE.md`](rule-accounts/Roles/knowledge-curator/ROLE.md) | 86 | 23 | 33 | 0 | 30 |
| [`Roles/physics-delivery-engineer/AGENTS.md`](rule-accounts/Roles/physics-delivery-engineer/AGENTS.md) | 16 | 12 | 4 | 0 | 0 |
| [`Roles/physics-delivery-engineer/ROLE.md`](rule-accounts/Roles/physics-delivery-engineer/ROLE.md) | 55 | 24 | 31 | 0 | 0 |
| [`Roles/physics-mathematics-philosophy-researcher/AGENTS.md`](rule-accounts/Roles/physics-mathematics-philosophy-researcher/AGENTS.md) | 16 | 12 | 4 | 0 | 0 |
| [`Roles/physics-mathematics-philosophy-researcher/ROLE.md`](rule-accounts/Roles/physics-mathematics-philosophy-researcher/ROLE.md) | 43 | 20 | 23 | 0 | 0 |
| [`Roles/physics-mathematics-researcher/AGENTS.md`](rule-accounts/Roles/physics-mathematics-researcher/AGENTS.md) | 16 | 12 | 4 | 0 | 0 |
| [`Roles/physics-mathematics-researcher/ROLE.md`](rule-accounts/Roles/physics-mathematics-researcher/ROLE.md) | 43 | 20 | 23 | 0 | 0 |
| [`Roles/physics-philosophy-researcher/AGENTS.md`](rule-accounts/Roles/physics-philosophy-researcher/AGENTS.md) | 16 | 12 | 4 | 0 | 0 |
| [`Roles/physics-philosophy-researcher/ROLE.md`](rule-accounts/Roles/physics-philosophy-researcher/ROLE.md) | 43 | 20 | 23 | 0 | 0 |
| [`Roles/physics-researcher/AGENTS.md`](rule-accounts/Roles/physics-researcher/AGENTS.md) | 16 | 12 | 4 | 0 | 0 |
| [`Roles/physics-researcher/ROLE.md`](rule-accounts/Roles/physics-researcher/ROLE.md) | 43 | 20 | 23 | 0 | 0 |
| [`Roles/project-sub-agent/AGENTS.md`](rule-accounts/Roles/project-sub-agent/AGENTS.md) | 36 | 12 | 24 | 0 | 0 |
| [`Roles/project-sub-agent/ROLE.md`](rule-accounts/Roles/project-sub-agent/ROLE.md) | 90 | 51 | 36 | 0 | 3 |
| [`Roles/recommendations-formulator/AGENTS.md`](rule-accounts/Roles/recommendations-formulator/AGENTS.md) | 15 | 12 | 3 | 0 | 0 |
| [`Roles/recommendations-formulator/ROLE.md`](rule-accounts/Roles/recommendations-formulator/ROLE.md) | 27 | 16 | 11 | 0 | 0 |
| [`Roles/task-manager/AGENTS.md`](rule-accounts/Roles/task-manager/AGENTS.md) | 45 | 12 | 33 | 0 | 0 |
| [`Roles/task-manager/ROLE.md`](rule-accounts/Roles/task-manager/ROLE.md) | 89 | 26 | 62 | 1 | 0 |
| **Skill files** | **2,432** | **1,427** | **842** | **92** | **71** |
| [`.agents/skills/agent-task/SKILL.md`](rule-accounts/.agents/skills/agent-task/SKILL.md) | 81 | 22 | 51 | 8 | 0 |
| [`.agents/skills/agent-task/references/orchestration-contract.md`](rule-accounts/.agents/skills/agent-task/references/orchestration-contract.md) | 275 | 164 | 80 | 23 | 8 |
| [`.agents/skills/agent-task/references/task-system-contract.md`](rule-accounts/.agents/skills/agent-task/references/task-system-contract.md) | 376 | 202 | 111 | 27 | 36 |
| [`.agents/skills/collaborate/SKILL.md`](rule-accounts/.agents/skills/collaborate/SKILL.md) | 41 | 20 | 20 | 0 | 1 |
| [`.agents/skills/collaborate/references/task-integration.md`](rule-accounts/.agents/skills/collaborate/references/task-integration.md) | 48 | 17 | 18 | 11 | 2 |
| [`.agents/skills/communication/SKILL.md`](rule-accounts/.agents/skills/communication/SKILL.md) | 345 | 53 | 281 | 0 | 11 |
| [`.agents/skills/curate/SKILL.md`](rule-accounts/.agents/skills/curate/SKILL.md) | 61 | 15 | 45 | 0 | 1 |
| [`.agents/skills/curate/references/commands.md`](rule-accounts/.agents/skills/curate/references/commands.md) | 9 | 7 | 0 | 0 | 2 |
| [`.agents/skills/init-new-project/README.md`](rule-accounts/.agents/skills/init-new-project/README.md) | 170 | 166 | 4 | 0 | 0 |
| [`.agents/skills/manage-subagent-roles/SKILL.md`](rule-accounts/.agents/skills/manage-subagent-roles/SKILL.md) | 118 | 62 | 43 | 7 | 6 |
| [`.agents/skills/memory/SKILL.md`](rule-accounts/.agents/skills/memory/SKILL.md) | 43 | 32 | 11 | 0 | 0 |
| [`.agents/skills/ontology/SKILL.md`](rule-accounts/.agents/skills/ontology/SKILL.md) | 47 | 31 | 15 | 0 | 1 |
| [`.agents/skills/project-commit/SKILL.md`](rule-accounts/.agents/skills/project-commit/SKILL.md) | 60 | 60 | 0 | 0 | 0 |
| [`.agents/skills/project-commit-push/SKILL.md`](rule-accounts/.agents/skills/project-commit-push/SKILL.md) | 24 | 22 | 2 | 0 | 0 |
| [`.agents/skills/pursue-goal/SKILL.md`](rule-accounts/.agents/skills/pursue-goal/SKILL.md) | 32 | 25 | 7 | 0 | 0 |
| [`.agents/skills/task/SKILL.md`](rule-accounts/.agents/skills/task/SKILL.md) | 170 | 133 | 33 | 4 | 0 |
| [`.agents/skills/task/references/goal-entry.md`](rule-accounts/.agents/skills/task/references/goal-entry.md) | 22 | 19 | 3 | 0 | 0 |
| [`.agents/skills/task/references/memory-context.md`](rule-accounts/.agents/skills/task/references/memory-context.md) | 8 | 3 | 5 | 0 | 0 |
| [`.agents/skills/to-implementation-plan/README.md`](rule-accounts/.agents/skills/to-implementation-plan/README.md) | 215 | 202 | 13 | 0 | 0 |
| [`.agents/skills/to-implementation-plan/SKILL.md`](rule-accounts/.agents/skills/to-implementation-plan/SKILL.md) | 91 | 67 | 17 | 6 | 1 |
| [`.agents/skills/to-trd/SKILL.md`](rule-accounts/.agents/skills/to-trd/SKILL.md) | 166 | 83 | 75 | 6 | 2 |
| [`.agents/skills/what-did-you-learn/SKILL.md`](rule-accounts/.agents/skills/what-did-you-learn/SKILL.md) | 30 | 22 | 8 | 0 | 0 |
| **All 55 files** | **4,582** | **2,335** | **1,750** | **93** | **404** |

## 3. The last run of every check

| Check | Result |
| --- | --- |
| Project memory | Ready: 77 notes, index current |
| Ontology | Ready: its compiled form, the wiki and the links to memory notes are all current |
| Tasks | The ledger is valid: 30 Tasks, none open |
| Roles | 12 valid, none invalid; `Roles/INDEX.md` is current |
| Task board (`collaborate`) | Enabled and ready |
| Learning check | No error |
| Links and anchors | 131 guidance files, every link resolves |
| Sizes and repeated sentences | 68 files, none over its budget; four sentences repeat (18.2) |
| Plain-English pages | 62 pages, none missing, stale or left over |
| Pinned and protected files | All 39 have the checksum they had at the start |
| Manuscripts | `validate_research.py --family`: nine manuscripts, each with its current PDF |
| Tests | 13 suites with 1,138 tests, run on commit `4aef11f011`. By name, every test that passed at the start passes now. 163 tests fail; all of them failed at the start too, and [BASELINE.md](baseline/BASELINE.md) lists them with the reasons. Three that failed at the start now pass |

## Not verified

- **A Task under the new files.** No Task, goal or paper has gone through them yet. What is tested is that fresh sessions understand them and that the scripts still work.
- **Each study on its own.** A stricter check than the one above reads one study at a time. It can't run on this Mac now: the papers were built on version 25.6.0 of the Mac's system core, Darwin, and the Mac has since moved to 27.2.0. Of 21 study records one passes; 14 stop at the check of the built paper (`document_delivery_not_current`), four at a size limit (`bounded_task_size`), one at a changed `README.md` and one at a path. None of these refusals concerns a file that this work changed.

## Where I used judgment

- **Two READMEs.** The requirements leave skill READMEs out, but criterion 18.2 allows no passage to stand in two files without need. I removed seven such passages from the READMEs of `to-implementation-plan` and `init-new-project`.
- **The `project-commit` skill.** The plan let its entry file wait for another session's unfinished work in that skill. That work doesn't touch the entry file, so I removed two phrases that only said what a step does not do (criterion 12.2).

## For the user to decide

- **New ideas in short answers.** The approved sentence in `SOUL.md` makes sessions add an idea of their own even to a short factual question about physics. That is what it says; if it becomes a burden, the sentence can be limited to longer answers.
- **Test role files with fresh sessions.** The writing policy asks for this only for startup files and policies. A shortened role once lost a duty, and such a test found it.
- **Cite sources that last.** The last knowledge review counted four memory notes that went out of date within two days because they cited files that ordinary work changes. One sentence in the `memory` skill's reference on evidence could prevent most such cases.
- **Name all tied records.** The writing policy names the three settings files that carry checksums, but not the ontology records and the Task board's record, which must be renewed too.
- **Open before this work.** The standing permission to publish accepted articles needs renewal. 13 memory notes exist only in the working copy, not in Git.
