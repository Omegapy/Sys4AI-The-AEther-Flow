# Command routes

`scripts/curator.py` has five commands. Each reads or writes only what is stated.

| Command | Reads | Writes |
| --- | --- | --- |
| `validate --policy FILE` | one bounded policy file | nothing |
| `log-register --registry FILE --root DIR --path LOG [--actor ID] [--format native-jsonl\|text] [--handle NAME]` | the selected log's identity | registry metadata only |
| `log-list --registry FILE` | the registry | nothing |
| `log-summary --registry FILE --handle NAME [--cursor C] [limits]` | the registered log | nothing |
| `log-query --registry FILE --handle NAME [--literal TEXT \| --mode excerpt --start-line N --lines N] [--projection events\|tool_output] [--cursor C] [limits]` | the registered log | nothing |

Limits, projections, cursors and the registry rules are in [SKILL.md](../SKILL.md).
None of these commands creates a Task, grant, service, schedule or model call.
