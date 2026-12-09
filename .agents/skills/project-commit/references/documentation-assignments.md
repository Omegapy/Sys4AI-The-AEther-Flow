# Documentation stage assignments

The host gives one of these assignments to each `documentation-curator`
subagent as its delegation contract, with the reserved description and the paths
the reserving command returns. The commands are in the
[coordinator reference](coordinator.md#documentation-stage). Each subagent keeps
the session's model and reasoning effort.

## Twin scope

Only governance Markdown gets a twin: Markdown a person reads to understand how
the project is governed.

- Root governance files: `AGENTS.md`, `CLAUDE.md`, `CURATOR.md`, `GOAL.md`,
  `ROLE.md`, `SOUL.md` and `SPECS.md`.
- `Policies/*.md`.
- Role files: `Roles/*/AGENTS.md`, `ROLE.md` and `README.md`.
- Skill entry files: `.agents/skills/*/SKILL.md`, `README.md` and `AGENTS.md`.

Markdown written only for agents to run a step gets no twin: skill `ACTIONS.md`
and `references/`, indexes, `docs/`, reference assets, and Task, plan, research
and memory records.

`human-html.json` holds this rule as path patterns. `tools/human_html.py` and
the work packet apply it, so the packet names every twin a job writes. Never add
or drop a twin by judgement. To change the scope, propose a change to
`human-html.json`.

## Translation job

Description: `documentation_<token>`. Read the job's work packet, its export and
its twin packets. Write only in its staging location.

For each twin in the packet:

1. Read the source in the export and its twin packet, which lists the sections
   and literals.
2. Write one plain-English translation for a human reader who does not know the
   project's agent terms. Keep every heading, in order and at its level. Keep
   each code span, path, number and link in the section where the source has it.
3. State every duty, permission, prohibition, condition and exception of each
   section. Add no rule. Keep `must`, `may`, `only`, `unless`, `all` and `any`
   distinctions. Keep each statement's scope: what each qualifier applies to,
   and whether a noun is general (`a model`) or specific (`the model`).
4. Name the translation and its SHA-256 in the result's `twins` list.

Report every other change as a proposal. Return one result file and cite its
SHA-256 in the final message. The stage wraps each translation with
`tools/human_html.py` and checks the page before any commit.

## Rule check

A twin of a root governance file or a `Policies/` file needs a rule check before
it is committed. After `record-documentation`, `documentation-rulecheck SOURCE`
reserves one check for all such twins of the job.

Description: `rulecheck_<token>`. Launch a second subagent, not the translator.

1. Read only the role files in the check's `role/` folder and the files in its
   `input/` folder. Each input file is the plain-English text of one twin:
   headings and translation only. A link's target follows its label in
   parentheses, and a nested list item is indented under the item it belongs
   to. Do not open the soul, the charter, the job's
   export, a Markdown source, a twin page or any other project file.
2. For each input file, list every rule it states: each duty, permission,
   prohibition, condition, exception, definition, example, link target and
   statement of purpose or status. A sentence that introduces a list or table,
   such as "When tools are available, follow these steps.", is a rule of its
   own. A page's title, its first heading, states what the page is: list it as
   a rule that quotes the heading line. A condition, exception or time covers
   its own sentence, the list that sentence introduces and the items indented
   under it: when a sentence such as "Do A, B and C before acting" leaves open
   which of its parts it covers, list that sentence as one rule. Carry no
   condition beyond that reach, and state no link between sentences, such as
   "since" or "because", that the input does not state.
   Give each rule an ID (`R1`, `R2`, ...),
   its section heading line exactly as the input shows it, the rule in one
   sentence, and the exact passage of that section that states it.
3. List only what the input text states. Your startup context can hold project
   guidance, such as the root `AGENTS.md`; list no rule from it. The stage
   refuses a rule whose passage is not in its section of the input.
4. Write one JSON file per input file in `staging/`:
   `{"twin": "HUMAN/<path>.html", "rules": [{"id", "section", "rule", "quote"}]}`.
   Then write the result file `{"source", "actor", "rules": [{"twin", "file",
   "sha256"}]}` and cite its SHA-256 in the final message.

Record the launch with `rulecheck-start` and the result with `record-rulecheck`.
If the checker is gone or its list is refused, drop the check with
`documentation-rulecheck SOURCE --again` and launch a new one.

## Rule ledger

The Director, or the confirmed manager, compares the rule list with the Markdown
source and writes one ledger per twin. A count alone is never accepted.

| Field | Content |
| --- | --- |
| `schema_version`, `kind` | `1`, `documentation-rule-ledger` |
| `source`, `twin` | The source commit and the twin path |
| `reading_sha256`, `rules_sha256` | The input text and the rule list compared, as the reservation and `record-rulecheck` name them |
| `reviewer` | Who compared them |
| `rows` | One row per Markdown rule: `source_rule` with the section's 0-based `section` index and the exact `quote`, then `check_rules`, `verdict` and `note`; a `misread` row adds `reading_quote` |
| `unmatched` | Each checker rule that no row uses, as `restated` (it repeats a matched rule) or `added` (the Markdown does not state it), with a `note` |

The text before the first heading, if any, is section 0; each heading starts the
next section. Inventory the Markdown rules, of the kinds the checker lists,
before you read the checker's list. Judge each checker rule by its quoted
passage: a statement that says more than its passage is not a match. A checker
rule that explains a term the Markdown uses belongs to the rows whose rules use
that term; judge those rows with it. Use verdict `match` when the checker rules
keep the Markdown rule's strength, scope and conditions. Use `altered` when they
change any of them. Use `missing` when no checker rule states it; its
`check_rules` is empty. Use `misread` when the checker rules misstate the rule
but the input text keeps it: quote in `reading_quote` the exact input passage
that states it with the same strength, scope and conditions, and say in `note`
what the checker misread. When the input text itself changes or drops the rule,
use `altered` or `missing`, never `misread`.

Record each ledger with `documentation-ledger SOURCE --ledger FILE`. It is
accepted only when every row is `match` or `misread` and no checker rule is
`added`. The follow-up receipt lists each `misread` row; report them with the
stage state.
`documentation-followup` holds until each governance twin has an accepted ledger
for its exact page. A rejected twin is not committed. To deliver the other twins,
pass `--leave-out TWIN`. The twin then stays missing or stale, and
`tools/human_html.py status` reports it, until a later change to its source
starts a new translation.
