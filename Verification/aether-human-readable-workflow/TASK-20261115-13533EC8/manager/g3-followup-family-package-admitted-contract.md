# Current reading package handoff

Use the binding and exact Task digest supplied by the manager. Check the current
assignment and its named inputs against the read fit before opening them. Use
the selection, operator and audit helper recorded in that assignment. The
selection supplies all nine work IDs and their exact order. Write only in the
assignment's bound staging root. Any additional document needed to resolve an
ambiguity should come from the manager's current selection.

## Owner calls

Run the exact bound `operate_g3_followup_family_package.py` with
`.venv/bin/python -B` and `PYTHONPATH=tools/physics`. Give the program three
separate arguments, the complete binding JSON, the selection path and the work
ID. Run the bound `audit_g3_followup_reading_scope.py` after each successful
owner call, with the binding JSON and the decimal position as separate
arguments. Each work has its own output folders. The manager keeps the same
Task revision through all owner and board calls.

Use up to three concurrent work positions when the output folders are
distinct. Stop submitting new work if either exact helper refuses. Preserve
the actual command, exit, stdout and stderr and let already-started calls
settle.

For each position, save `operator-calls/NN.json`. Include `binding`,
`position` as an integer, `work_id`, `task_revision`, `task_sha256`,
`argv` as a list, `elapsed_seconds`, `exit_code`, raw `stdout` and
`stderr`, and parsed `result`. A successful result consists of the work
ID, the exact `package` Ref and the exact `observed` Ref as returned by
the operator. A Ref has only `path` and `sha256`. The operator writes
`package-checks/NN/owner-observations.json` and the auditor writes
`scope-audits/NN.json` in the assigned root. Preserve their actual contents.

## Collaboration checks

The four calls use the installed helper from the project root. Pass
`--project-root` with the exact project root and use the current binding
for `--task-path`, `--assignment`, `--actor`, `--execution` and
`--generation`. Pass the exact current policy Ref as `--policy-path` and
`--policy-sha256`. End the command with `digest --unread --items 20`.
Capture the actual process result for each call.

| File in `board-checkpoints` | Phase |
|---|---|
| `01-before-start.json` | `before-start` |
| `02-before-shared-interface.json` | `before-shared-interface` |
| `03-before-result-assembly.json` | `before-result-assembly` |
| `04-before-final-handoff.json` | `before-final-handoff` |

Each record has `schema_version` 1, `kind`
`collaboration_checkpoint_receipt` and the exact `phase`, `binding`,
`task_revision`, `task_sha256` and `policy`. Use `command` for the
complete argument list, `operation` for the four arguments of the digest
call, `exit_code` for the process exit, `stdout` and `stderr` for the
captured streams, and `result` for parsed JSON stdout. Preserve a refusal
or material board item and notify the manager.

## Ordered output

In `package-index.json` use `schema_version` 1, `kind`
`family_reading_package_index`, the exact `family_map` Ref from the
selection and `rows` in positions 1 through 9. Each row contains exactly
`position`, `work_id`, `package` and `observed`. For positions 1, 2,
4, 5, 6 and 8 use the current operator's `package` and `observed`.
For positions 3, 7 and 9 use `retained_package` and
`retained_observation` from the selection. The new successful owner
observation and scope audit remain separate for each retained work.

In `result.json` include exactly `task`, `assignment`, `generation`,
`baseline`, `round`, `changes`, `checks`, `criteria` and
`limitations`. Use the active subtask criteria in order. Each criterion
row has its exact `criterion` text and a factual `evidence` sentence.
List the index and the six new package Refs in `changes`. Include the nine
current owner observations, nine scope audits, nine operator calls and four
actual Collaboration checkpoints in `checks`. Describe any actual owner
hold and the remaining independent review in `limitations`. Send each
exact successful work Ref once its audit is durable, then report the exact
final result and index Refs.
