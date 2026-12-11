# Compact English for agent Markdown

Reader: model agent.
Human reader: file's derived HTML twin in `HUMAN/`, built by `tools/human_html.py`. Agents read twin only for assigned twin rule check.
Scope: root governance, `Policies/`, role pairs, skill entries and references, nested READMEs, prompts, runbooks, assignments, handoffs and sources that render them.
Read this policy before drafting or revising agent Markdown.
Use Compact English from first draft.
Assignment that asks agent to write agent Markdown: link this policy.
Exempt: root `README.md`; stays comprehensive for humans.
Human replies and deliverables: [SOUL.md, Communication](../SOUL.md#communication).
Guidance on research or publication jobs: preserve scientific scope, claim strength, audience and evidence requirements of [research](physics-research.md) and [publication](physics-publication.md) policies.

## Test for every sentence

Ask of each sentence, existing or new, in order:

1. Would current frontier model do this anyway? Remove it.
2. Does helper script already reject wrong action and say what to do? Remove prose.
3. Is it fact model cannot guess: path, helper script, user's decision, scientific boundary? Keep it in one home; short reason and its condition may stay with it.
4. Does it serve one workflow only? Move it to that skill.
5. Is it history? Move it to reference read on demand.

Test never retires these; keep or move them:

- user's decision recorded in approved requirement document
- scientific boundary or evidence requirement
- approval or authority limit
- literal that tool reads

Agent makes mistake: first remedy is deterministic check or clearer tool message. Add sentence only when neither is possible and sentence passes test.

Test drops something user asked file to say: tell user, or agent that assigned you, what and why.

## Rule account

Change made under test carries rule account: for each changed file, one entry per rule of previous version, each with exactly one outcome.

- Kept: place in new version.
- Moved: home that already states it.
- Enforced: script check that rejects wrong action.
- Retired: reason.

Rule account is not twin rule ledger of documentation stage.

## Rules

1. Write for agent; measure tokens with `tools/agent_markdown.py lint`. Shorter text wins only at same meaning.
2. Drop articles, linking verbs, filler and courtesy. Keep every logic word: must, never, may, only, unless, each, any, all, exactly one, before, after, same, current. Keep quantities, causal order and scope.
3. One rule per line, in order: condition, action, exception, evidence. Name actor or trigger when section does not. Add stop or recovery condition when source has one.
4. One term per concept. No private abbreviations, code tables or legends. Each file understandable alone: define project term at first use or link its home.
5. Exact paths, commands, flags, IDs, numbers, field names, frontmatter, markers, anchors and tool-bound headings. Never paraphrase literal.
6. One home per rule. Elsewhere link home; never restate. Link names trigger and section or full read.
7. No history in startup files: `SOUL.md`, `AGENTS.md`, `ROLE.md`, `SPECS.md`, `GOAL.md`, `CLAUDE.md`. Edition history, past decisions and rationale: reference file read on demand. Kept rule may carry short reason.
8. Tables for branches. Numbered lists only for required order. Otherwise bullets.

## Rewrite

- Rewrite without rule account changes form only. Preserve every rule, permission, prohibition, condition and exact literal.
- Meaning change, factual fix or new rule: separate proposal, never inside rewrite.
- Genuine ambiguity in source: keep; report to owner.
- Agent Markdown change reaches `main` only after user approval. Documentation stage of `project-commit` delivers it as proposal.

## Review gate

| File | Gate before adoption |
| --- | --- |
| All agent Markdown | `tools/agent_markdown.py lint` within budget. `tools/agent_markdown.py check`, link checks and owner interface checks pass. |
| Startup files and `Policies/`, in addition | Independent rule-by-rule comparison with previous version accounts for each rule. Fresh subagent answers fixed decision questions from new text only; answers match answer key. Questions and key written from previous text or approved requirements before rewrite starts. |

- `tools/agent_markdown.py lint` reports passages duplicated across files. Keep one copy, unless validator requires text in each file.
- Commit changing `SOUL.md`, `AGENTS.md` or `ROLE.md`: same commit updates their SHA-256 bindings in `memory.yaml`, `ontology.yaml` and `ontology-advanced.yaml` through owners.
- Role pairs, skill frontmatter, loader markers and tool-bound headings: pass owner validation.
- Apply through file's owner. Proposal alone grants no write.
