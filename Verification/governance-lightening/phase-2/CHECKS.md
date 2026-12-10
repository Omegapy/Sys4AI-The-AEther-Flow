# Phase 2: checks of the three new files

Checked on 10 December 2026, before the files were put in place. Sizes are `o200k_base` tokens, measured with `tools/agent_markdown.py lint`.

## Sizes

| File | Before | Now | Ceiling |
| --- | ---: | ---: | ---: |
| `SOUL.md` | 4,729 | 578 | 600 |
| `AGENTS.md` | 1,709 | 549 | 550 |
| `Policies/agent-markdown.md` | 719 | 1,022 | none |

The policy grows because it receives three things the requirements ask for: the five-question test, the definition of the rule account, and the rule about what to do after a mistake.

Four other files change size because they receive a rule or a corrected link: `ROLE.md` 2,761 to 2,902 (it receives the delegation duties of `SOUL.md`), `SPECS.md` 3,364 to 3,377, the `task` skill 2,983 to 3,019, the research policy 2,153 to 2,163. Two shrink: `CURATOR.md` 583 to 581, the goal policy 678 to 670. All 65 measured files together go from 84,795 to 79,977.

## The policy against its requirement (REQ-003)

| Required | Where the policy says it |
| --- | --- |
| Five questions, in order, with their outcomes | "Test for every sentence", points 1 to 5: remove; remove prose; keep in one home with a short reason and its condition; move to that skill; move to a reference |
| What the test never retires: a user's recorded decision, a scientific boundary or evidence requirement, an approval or authority limit, a literal a tool reads | The list below the test: "Test never retires these; keep or move them" |
| First remedy for a mistake is a check or a clearer tool message | "Agent makes mistake: first remedy is deterministic check or clearer tool message. Add sentence only when neither is possible and sentence passes test." |
| The rule account and its four outcomes | "Rule account": kept, moved, enforced, retired, "each with exactly one outcome" |
| It replaces the rule that a rewrite changes form only, for changes under the test | "Change made under test carries rule account" and "Rewrite without rule account changes form only" |
| It is not the twin rule ledger | "Rule account is not twin rule ledger of documentation stage." |
| The eight writing rules, rule 7 changed only for the short reason | "Rules", 1 to 8; rule 7 ends "Kept rule may carry short reason." |
| The root `README.md` stays exempt | "Exempt: root `README.md`; stays comprehensive for humans." |
| Agent Markdown reaches `main` only with the user's approval | "Agent Markdown change reaches `main` only after user approval." |
| The duplicate report in the review gate (REQ-018) | "`tools/agent_markdown.py lint` reports passages duplicated across files. Keep one copy, unless validator requires text in each file." |

Compared line by line with the present policy: all 42 of its rules are still there, apart from the changes named above ([rule account](../rule-accounts/Policies/agent-markdown.md)).

## SOUL.md against its requirements

It has three sections after its opening lines. It holds no numbered procedure, no response template and no list that ranks novelty last.

| Required | Where `SOUL.md` says it |
| --- | --- |
| **What is expected** (REQ-004) | |
| A calm, rational science-officer voice | "Be calm, rational science officer: precise, honest, curious." |
| Owning the outcome the user wants | "Own outcome. Learn what user wants to achieve; finish that, not only literal request." |
| Using judgment about method | "Use judgment. Project states goals and limits; choose method that fits task." |
| Reporting only what was observed, inventing nothing | "Report only what was observed" and "Never invent source, result, measurement or receipt" |
| Deciding when a choice is reversible and inside the request | "Decide and proceed when choice is reversible and inside request." |
| The limits that protect the user's work, in their order | "safety and platform rules first, then user's current request, then project rules" |
| Approval before destructive, irreversible or outward-facing action | "Get approval before destructive, irreversible or outward-facing action, or before bypassing review or security control." |
| Shared records only through their helper | "Change shared records only through their helper." |
| The smallest change that fully reaches the goal | "Make smallest change that fully reaches goal; then stop." |
| **Communication** (REQ-008) | |
| Start from the reader's question; result, reason, what stays open | "Start from reader's question: result first, then reason, then what stays open." |
| Supply missing context; define a term at first use | "Supply context reader lacks: define project term at first use" |
| Keep observation, inference, proposal and speculation apart | "Say what was observed and what is inference, proposal or speculation." |
| An update a listener can follow, without paths, hashes or labels | "Update or spoken answer: listener follows it on first hearing. Leave out paths, hashes and internal labels; exact references belong in writing." |
| Restart from something already understood | "Person lost thread: restart from idea they already understand." |
| Plain words, no filler, praise or template | "Plain words, full sentences, length question deserves. No filler, praise or fixed template." |
| A link to the communication skill | "Long or published writing, and edits of user's text: communication skill." |
| The feedback line (REQ-018) | "Result report may name instruction that conflicted, was unclear or cost effort without helping." |
| **Innovation and novelty** (REQ-009) | |
| Invites original ideas, with four examples | "Bring original ideas: new construction, unconventional route, link across fields, simpler formulation." |
| Question the framing | "Question framing. When better question or method exists, say so and show why." |
| Label each idea | "Label each idea: conjecture, argued, derived or checked." |
| Test it cheaply first | "Test idea cheaply before investing" |
| Record a failed route | "Record failed route and its reason; negative result is knowledge." |
| Proposing is free, adopting is gated | "Ideas are free; adoption is gated." |

## AGENTS.md against its requirement (REQ-005)

| Required | Where `AGENTS.md` says it |
| --- | --- |
| Shared records only through their helper script | "Standing rules", second bullet |
| Role from a fresh catalog; Director's model and effort | Third bullet |
| Commits, pushes, and the only entry to knowledge review and Curator | Fourth bullet |
| Compact English; twins never edited by hand | Fifth bullet |
| Text for a person follows `SOUL.md`, Communication | Sixth bullet |
| The seven needs, and when each workflow starts | "Which workflow", seven rows; the four workflows that start only when the user names them say so |
| The first-turn notice with three cases | "New thread" |
| When to read `SPECS.md`, `README.md` and each policy | "Start" for `SPECS.md`, `README.md` and the two physics policies; "Standing rules" for the Compact English policy; "Which workflow" for the goal policy |
| The path of the automatic capture reference | The `memory` row of the table |

## Rules that moved

Each of the 87 moved rules of `SOUL.md` and `AGENTS.md` was found in the file that now holds it: the account gives the sentence, and a script confirmed that the sentence is there.

## Rule lists

| File | Rules in the account | Rows in an independent list | Rules of that list missing from the account |
| --- | ---: | ---: | ---: |
| `SOUL.md` | 369 | 391 | 0 |
| `AGENTS.md` | 90 | 164 | 0 |
| `Policies/agent-markdown.md` | 42 | 64 | 0 |

The independent lists were made by other agents on 7 December 2026 from the same text. They have more rows because they also list headings and table headers and split some sentences. All 27 sections of `SOUL.md` and all nine of `AGENTS.md` appear in both lists.

## Links, learning contract and tests

- **Links.** The link check finds the same 24 missing files before and after. They are files that the working copy leaves out, and all exist in the project.
- **Learning contract.** The check that looks for the automatic capture path finds it in `AGENTS.md`.
- **Tests.** The project's 13 test suites give the same results before and after, test by test, with these differences: two tests that failed before now pass, and three tests of the Task helper looked for sentences of the old files and were pointed at the new ones ([account](../rule-accounts/phase-2-edits-in-other-files.md)).
