# Compact English for agent Markdown

Reader: model agent.
Human reader: file's derived HTML twin; twin rule in [AGENTS.md, Writing and review](../AGENTS.md#writing-and-review).
Scope: root governance, `Policies/`, role pairs, skill entries and references, nested READMEs, prompts, runbooks, assignments, handoffs and sources that render them.
Read this policy before drafting or revising agent Markdown.
Use Compact English from first draft.
Assignment that asks agent to write agent Markdown: link this policy.
Exempt: root `README.md`; stays comprehensive for humans.
Human replies and deliverables: [communication skill](../.agents/skills/communication/SKILL.md).
Guidance on research or publication jobs: preserve scientific scope, claim strength, audience and evidence requirements of [research](physics-research.md) and [publication](physics-publication.md) policies.

## Rules

1. Write for agent; measure tokens with `tools/agent_markdown.py lint`. Shorter text wins only at same meaning.
2. Drop articles, linking verbs, filler and courtesy. Keep every logic word: must, never, may, only, unless, each, any, all, exactly one, before, after, same, current. Keep quantities, causal order and scope.
3. One rule per line, in order: condition, action, exception, evidence. Name actor or trigger when section does not. Add stop or recovery condition when source has one.
4. One term per concept. No private abbreviations, code tables or legends. Each file understandable alone: define project term at first use or link its home.
5. Exact paths, commands, flags, IDs, numbers, field names, frontmatter, markers, anchors and tool-bound headings. Never paraphrase literal.
6. One home per rule. Elsewhere link home; never restate. Link names trigger and section or full read.
7. No history in startup files: `SOUL.md`, `AGENTS.md`, `ROLE.md`, `SPECS.md`, `GOAL.md`, `CLAUDE.md`. Edition history, past decisions and rationale: reference file read on demand.
8. Tables for branches. Numbered lists only for required order. Otherwise bullets.

## Rewrite

- Rewrite changes form only. Preserve every rule, permission, prohibition, condition and exact literal.
- Meaning change, factual fix or new rule: separate proposal, never inside rewrite.
- Genuine ambiguity in source: keep; report to owner.
- Agent Markdown change reaches `main` only after user approval. Documentation stage of `project-commit` delivers it as proposal.

## Review gate

| File | Gate before adoption |
| --- | --- |
| Startup files and `Policies/` | Independent rule-by-rule comparison with previous version accounts for each rule. Fresh subagent answers fixed decision questions from new text only; answers match answer key. Questions and key written from previous text before rewrite starts. |
| Other agent Markdown | `tools/agent_markdown.py lint` within budget. `tools/agent_markdown.py check`, link checks and owner interface checks pass. |

- Commit changing `SOUL.md`, `AGENTS.md` or `ROLE.md`: same commit updates their SHA-256 bindings in `memory.yaml`, `ontology.yaml` and `ontology-advanced.yaml` through owners.
- Role pairs, skill frontmatter, loader markers and tool-bound headings: pass owner validation.
- Apply through file's owner. Proposal alone grants no write.
