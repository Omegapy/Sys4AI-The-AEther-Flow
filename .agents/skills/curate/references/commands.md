# Command routes

`scripts/curator.py` has five commands. Each reads or writes only what is stated.

| Command | Reads | Writes |
| --- | --- | --- |
| `validate --policy FILE` | one bounded policy file | nothing |
| `log-register --registry FILE --root DIR --path LOG [--actor ID] [--format native-jsonl\|text] [--handle NAME]` | the selected log's identity | registry metadata only |
| `log-list --registry FILE` | the registry | nothing |
| `log-summary --registry FILE --handle NAME [--cursor C] [limits]` | the registered log | nothing |
| `log-query --registry FILE --handle NAME [--literal TEXT \| --mode excerpt --start-line N --lines N] [--projection events\|tool_output] [--cursor C] [limits]` | the registered log | nothing |

## Policy

Command reads one bounded JSON-compatible YAML policy.

## Register and read a log

Host explicitly registers log in private local registry.
Directory containing registry must already exist.
Replace these illustrative paths and actor ID with selected source:

```sh
python scripts/curator.py log-register --registry /abs/private/logs.json --root /abs/logs --path run.jsonl --actor ACTUAL_NATIVE_UUID
python scripts/curator.py log-list --registry /abs/private/logs.json
python scripts/curator.py log-summary --registry /abs/private/logs.json --handle RETURNED_HANDLE
python scripts/curator.py log-query --registry /abs/private/logs.json --handle RETURNED_HANDLE --literal unsafe_file
python scripts/curator.py log-query --registry /abs/private/logs.json --handle RETURNED_HANDLE --mode excerpt --start-line 394 --lines 1
```

Use `--format text` for explicitly selected plain-text log.
Existing handles cannot be rebound.
New registration is new explicit host selection.
Native JSONL registration checks exact source actor in its first record.
Private registry contains local cursor-signing key, not account credential; keep its contents out of model inputs.
CLI selection is host file authority and does not authenticate native reader or grant model access.

## Limits

CLI limits are UTF-8 bytes, except line and result counts:

| Option | Default | Minimum | Maximum |
| --- | ---: | ---: | ---: |
| scan_bytes | 8,388,608 | 1,024 | 64,000,000 |
| scan_lines | 20,000 | 1 | 100,000 |
| record_bytes | 131,072 | 256 | 262,144 |
| response_bytes | 16,000 | 4,096 | 32,000 |
| matches | 12 | 1 | 50 |
| excerpt_bytes | 768 | 64 | 4,000 |

CLI options use hyphens, for example `--response-bytes 4096`.
Search literals are at most 200 UTF-8 bytes; they are never regular expressions.
Excerpts select at most 100 original lines.
Registries hold at most 50 logs, each descriptor at most 32,768 bytes, with handles at most 100 UTF-8 bytes; discovery itself must fit 16,000 bytes.
Registries are at most 1,000,000 bytes.
Native identity reads have separate fixed 131,072-byte first-record bound.

## Responses and cursors

Responses carry original line/byte ranges, record hashes, available event/turn/call references, source stat/header identity, explicit coverage, clipping flags and signed continuation cursor.
Continue same query and projection with returned `cursor` (`--cursor` in CLI).
Cursor is bound to selected log version, reader and query.
Appends invalidate old cursors; request fresh summary/query.
Changes during read fail closed.
Valid record at scan or response boundary remains pending; if next record cannot fit chosen window, response is explicit bound error rather than skipped match.
Oversized, malformed, invalid-UTF-8 and partial final lines are reported without dumping their contents.
Coverage describes scanned bytes, not unobserved content.

## Projections

Default `events` projection omits native user/developer messages, private reasoning, token/config/account/world-state bulk and arbitrary tool inputs.
It retains operational activity, typed tool outcomes, labeled error mentions and bounded assistant final text.
Structured successful exits take precedence over error-related prose.
`--projection tool_output` explicitly enables bounded permitted tool-output/plain-text excerpts; native private message classes and known structured bulk remain omitted.
Supported result wrappers are traversed to eight levels within record byte bound.
Preserve full raw wire/page/cell evidence separately for host verification.
