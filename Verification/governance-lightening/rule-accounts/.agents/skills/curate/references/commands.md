# Rule account: `.agents/skills/curate/references/commands.md`

Previous version: commit `62fa3c229f9adc995a761ad03c7e267899d30a0d`.
9 rules: 7 kept, 0 moved, 0 enforced by a check, 2 retired.


## (opening)

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 1 | `scripts/curator.py` has five commands. | kept | Command routes: "`scripts/curator.py` has five commands." |
| 2 | Each reads or writes only what is stated. | kept | Command routes: "Each reads or writes only what is stated." |
| 3 | \| `validate --policy FILE` \| one bounded policy file \| nothing \| | kept | Command routes: "`validate --policy FILE` \| one bounded policy file \| nothing" |
| 4 | \| `log-register --registry FILE --root DIR --path LOG [--actor ID] [--format native-jsonl\\|text] [--handle NAME]` \| the selected log's identity \| registry metadata only \| | kept | Command routes: "`log-register --registry FILE --root DIR --path LOG [--actor ID] [--format native-jsonl\\|text] [--handle NAME]` \| the selected log's identity \| registry metadata only" |
| 5 | \| `log-list --registry FILE` \| the registry \| nothing \| | kept | Command routes: "`log-list --registry FILE` \| the registry \| nothing" |
| 6 | \| `log-summary --registry FILE --handle NAME [--cursor C] [limits]` \| the registered log \| nothing \| | kept | Command routes: "`log-summary --registry FILE --handle NAME [--cursor C] [limits]` \| the registered log \| nothing" |
| 7 | \| `log-query --registry FILE --handle NAME [--literal TEXT \\| --mode excerpt --start-line N --lines N] [--projection events\\|tool_output] [--cursor C] [limits]` \| the registered log \| nothing \| | kept | Command routes: "`log-query --registry FILE --handle NAME [--literal TEXT \\| --mode excerpt --start-line N --lines N] [--projection events\\|tool_output] [--cursor C] [limits]` \| the registered log \| nothing" |
| 8 | Limits, projections, cursors and the registry rules are in [SKILL.md](../SKILL.md). | retired | Was a pointer to SKILL.md; the limits, projections, cursor and registry rules now stand in this file itself. |
| 9 | None of these commands creates a Task, grant, service, schedule or model call. | retired | Says what the commands do not do, and no likely wrong action follows: "Each reads or writes only what is stated" remains and the script has no code that starts anything. |
