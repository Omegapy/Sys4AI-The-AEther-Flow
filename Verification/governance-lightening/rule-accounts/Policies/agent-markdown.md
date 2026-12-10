# Rule account: `Policies/agent-markdown.md`

Previous version: commit `a0661edf418d357d050714ba53a85ef93ceecf71`.
42 rules: 42 kept, 0 moved, 0 enforced by a check, 0 retired.


## (opening)

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 1 | Reader: model agent. | kept | Opening lines: "Reader: model agent." |
| 2 | Human reader: file's derived HTML twin; twin rule in [AGENTS.md, Writing and review](../AGENTS.md#writing-and-review). | kept | Opening lines: "Human reader: file's derived HTML twin in `HUMAN/`, built by `tools/human_html.py`." |
| 3 | Scope: root governance, `Policies/`, role pairs, skill entries and references, nested READMEs, prompts, runbooks, assignments, handoffs and sources that render them. | kept | Opening lines: "Scope: root governance, `Policies/`, role pairs, skill entries and references, nested READMEs, prompts, runbooks, assignments, handoffs and sources that render them." |
| 4 | Read this policy before drafting or revising agent Markdown. | kept | Opening lines: "Read this policy before drafting or revising agent Markdown." |
| 5 | Use Compact English from first draft. | kept | Opening lines: "Use Compact English from first draft." |
| 6 | Assignment that asks agent to write agent Markdown: link this policy. | kept | Opening lines: "Assignment that asks agent to write agent Markdown: link this policy." |
| 7 | Exempt: root `README.md`; stays comprehensive for humans. | kept | Opening lines: "Exempt: root `README.md`; stays comprehensive for humans." |
| 8 | Human replies and deliverables: [communication skill](../.agents/skills/communication/SKILL.md). | kept | Opening lines, now through the section of SOUL.md that links the communication skill: "Human replies and deliverables: [SOUL.md, Communication](../SOUL.md#communication)." |
| 9 | Guidance on research or publication jobs: preserve scientific scope, claim strength, audience and evidence requirements of [research](physics-research.md) and [publication](physics-publication.md) policies. | kept | Opening lines: "Guidance on research or publication jobs: preserve scientific scope, claim strength, audience and evidence requirements of" |

## Rules

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 10 | Write for agent; measure tokens with `tools/agent_markdown.py lint`. | kept | Rules, 1: "Write for agent; measure tokens with `tools/agent_markdown.py lint`. Shorter text wins only at same meaning." |
| 11 | Shorter text wins only at same meaning. | kept | Rules, 1: "Write for agent; measure tokens with `tools/agent_markdown.py lint`. Shorter text wins only at same meaning." |
| 12 | Drop articles, linking verbs, filler and courtesy. | kept | Rules, 2: "Drop articles, linking verbs, filler and courtesy. Keep every logic word: must, never, may, only, unless, each, any, all, exactly one, before, after, same, current. Keep quantities, causal order and scope." |
| 13 | Keep every logic word: must, never, may, only, unless, each, any, all, exactly one, before, after, same, current. | kept | Rules, 2: "Drop articles, linking verbs, filler and courtesy. Keep every logic word: must, never, may, only, unless, each, any, all, exactly one, before, after, same, current. Keep quantities, causal order and scope." |
| 14 | Keep quantities, causal order and scope. | kept | Rules, 2: "Drop articles, linking verbs, filler and courtesy. Keep every logic word: must, never, may, only, unless, each, any, all, exactly one, before, after, same, current. Keep quantities, causal order and scope." |
| 15 | One rule per line, in order: condition, action, exception, evidence. | kept | Rules, 3: "One rule per line, in order: condition, action, exception, evidence. Name actor or trigger when section does not. Add stop or recovery condition when source has one." |
| 16 | Name actor or trigger when section does not. | kept | Rules, 3: "One rule per line, in order: condition, action, exception, evidence. Name actor or trigger when section does not. Add stop or recovery condition when source has one." |
| 17 | Add stop or recovery condition when source has one. | kept | Rules, 3: "One rule per line, in order: condition, action, exception, evidence. Name actor or trigger when section does not. Add stop or recovery condition when source has one." |
| 18 | One term per concept. | kept | Rules, 4: "One term per concept. No private abbreviations, code tables or legends. Each file understandable alone: define project term at first use or link its home." |
| 19 | No private abbreviations, code tables or legends. | kept | Rules, 4: "One term per concept. No private abbreviations, code tables or legends. Each file understandable alone: define project term at first use or link its home." |
| 20 | Each file understandable alone: define project term at first use or link its home. | kept | Rules, 4: "One term per concept. No private abbreviations, code tables or legends. Each file understandable alone: define project term at first use or link its home." |
| 21 | Exact paths, commands, flags, IDs, numbers, field names, frontmatter, markers, anchors and tool-bound headings. | kept | Rules, 5: "Exact paths, commands, flags, IDs, numbers, field names, frontmatter, markers, anchors and tool-bound headings. Never paraphrase literal." |
| 22 | Never paraphrase literal. | kept | Rules, 5: "Exact paths, commands, flags, IDs, numbers, field names, frontmatter, markers, anchors and tool-bound headings. Never paraphrase literal." |
| 23 | One home per rule. | kept | Rules, 6: "One home per rule. Elsewhere link home; never restate. Link names trigger and section or full read." |
| 24 | Elsewhere link home; never restate. | kept | Rules, 6: "One home per rule. Elsewhere link home; never restate. Link names trigger and section or full read." |
| 25 | Link names trigger and section or full read. | kept | Rules, 6: "One home per rule. Elsewhere link home; never restate. Link names trigger and section or full read." |
| 26 | No history in startup files: `SOUL.md`, `AGENTS.md`, `ROLE.md`, `SPECS.md`, `GOAL.md`, `CLAUDE.md`. | kept | Rules, 7, which now allows a short reason: "No history in startup files: `SOUL.md`, `AGENTS.md`, `ROLE.md`, `SPECS.md`, `GOAL.md`, `CLAUDE.md`. Edition history, past decisions and rationale: reference file read on demand. Kept rule may carry short reason." |
| 27 | Edition history, past decisions and rationale: reference file read on demand. | kept | Rules, 7, which now allows a short reason: "No history in startup files: `SOUL.md`, `AGENTS.md`, `ROLE.md`, `SPECS.md`, `GOAL.md`, `CLAUDE.md`. Edition history, past decisions and rationale: reference file read on demand. Kept rule may carry short reason." |
| 28 | Tables for branches. | kept | Rules, 8: "Tables for branches. Numbered lists only for required order. Otherwise bullets." |
| 29 | Numbered lists only for required order. | kept | Rules, 8: "Tables for branches. Numbered lists only for required order. Otherwise bullets." |
| 30 | Otherwise bullets. | kept | Rules, 8: "Tables for branches. Numbered lists only for required order. Otherwise bullets." |

## Rewrite

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 31 | Rewrite changes form only. | kept | Rewrite, for a rewrite without a rule account. For a change made under the test, the rule account replaces it (REQ-003): "Rewrite without rule account changes form only." |
| 32 | Preserve every rule, permission, prohibition, condition and exact literal. | kept | Rewrite: "Preserve every rule, permission, prohibition, condition and exact literal." |
| 33 | Meaning change, factual fix or new rule: separate proposal, never inside rewrite. | kept | Rewrite: "Meaning change, factual fix or new rule: separate proposal, never inside rewrite." |
| 34 | Genuine ambiguity in source: keep; report to owner. | kept | Rewrite: "Genuine ambiguity in source: keep; report to owner." |
| 35 | Agent Markdown change reaches `main` only after user approval. | kept | Rewrite: "Agent Markdown change reaches `main` only after user approval." |
| 36 | Documentation stage of `project-commit` delivers it as proposal. | kept | Rewrite: "Documentation stage of `project-commit` delivers it as proposal." |

## Review gate

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 37 | \| Startup files and `Policies/` \| Independent rule-by-rule comparison with previous version accounts for each rule. Fresh subagent answers fixed decision questions from new text only; answers match answer key. Questions and key written from previous text before rewrite starts. \| | kept | Review gate; the questions may now also come from approved requirements, because a key taken from the old text would forbid every retirement: "Questions and key written from previous text or approved requirements before rewrite starts." |
| 38 | \| Other agent Markdown \| `tools/agent_markdown.py lint` within budget. `tools/agent_markdown.py check`, link checks and owner interface checks pass. \| | kept | Review gate: "`tools/agent_markdown.py lint` within budget. `tools/agent_markdown.py check`, link checks and owner interface checks pass." |
| 39 | Commit changing `SOUL.md`, `AGENTS.md` or `ROLE.md`: same commit updates their SHA-256 bindings in `memory.yaml`, `ontology.yaml` and `ontology-advanced.yaml` through owners. | kept | Review gate: "Commit changing `SOUL.md`, `AGENTS.md` or `ROLE.md`: same commit updates their SHA-256 bindings in `memory.yaml`, `ontology.yaml` and `ontology-advanced.yaml` through owners." |
| 40 | Role pairs, skill frontmatter, loader markers and tool-bound headings: pass owner validation. | kept | Review gate: "Role pairs, skill frontmatter, loader markers and tool-bound headings: pass owner validation." |
| 41 | Apply through file's owner. | kept | Review gate: "Apply through file's owner. Proposal alone grants no write." |
| 42 | Proposal alone grants no write. | kept | Review gate: "Apply through file's owner. Proposal alone grants no write." |
